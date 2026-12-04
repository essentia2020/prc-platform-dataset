"""Stage 4 — build the record-level layer ``data/processed/records_<row_id>.csv``.

Input: the per-row interim files written by the extraction stages
(``crossref_works__<row_id>.csv``, ``crossref_peer_reviews__<row_id>.csv``,
``sciety_evaluations__<group_slug>.csv``) and the run manifest.

Output: one record-level file per register row with at least one complete
primary scope, following docs/data_dictionary.md §5.1.  Each line is one of

* ``work_record``          — a Crossref work (posted-content / journal-article) or a
                             record of a catalogue of published papers
                             (``joss_catalogue_works__<row_id>.csv``);
* ``evaluation_record``    — one evaluation (Crossref peer-review DOI or Sciety
                             DocMap evaluation output);
* ``evaluation_relation``  — one (evaluation, reviewed work) pair.  Every
                             relation line must have its parent evaluation
                             record in the same file (checked, hard failure).

Rules implemented here (and nowhere else):

* identifiers follow the identifier model — ``doi:`` / ``url:`` /
  ``id:<source>:<id>``; the DOI suffix matched by the row's
  ``doi_version_pattern`` is stripped into ``canonical_work_id`` while
  ``work_id`` keeps the DOI as asserted;
* evaluation identity follows the evaluation-identity rule — ``source_evaluation_id``,
  ``evaluation_doi``, ``canonical_evaluation_id`` and the four-valued
  ``evaluation_identity_status``; the Sciety evaluation *URL* is kept in
  ``evaluation_url`` and is never a counting key;
* flagged review targets (placeholder / malformed / self-reference) are kept
  as relation lines with ``record_flag`` and an ``id:`` identifier, so that
  they never join to a work but are not silently dropped;
* Copernicus records keep ``attribution_basis`` and the
  ``no_journal_attribution`` exclusion reason set by the extraction stage;
* no date is imputed: ``event_date_raw`` is the source date at its own precision
  (``YYYY``, ``YYYY-MM`` or ``YYYY-MM-DD``) or empty;
* a DOI deposited with a repeated slash (``10.15694//mep.…``) is kept as
  asserted in ``source_record_id`` / ``work_id`` and collapsed in the canonical
  identifier; ``identifier_flag = repeated_slash`` marks the record or relation
  line (DQ ``malformed_doi``);
* evaluation records deposited under a work type (PCI recommendations,
  ``evaluation_record_types``) arrive through the peer-review interim and are
  evaluation records here; their ``source_record_type`` is the Crossref type.

The stage stops before writing anything when a row with complete extraction
has no interim file for one of its primary sources (wrong interim root).

Rows whose primary scopes are not complete get no records file (an existing
file from an earlier run is removed) and are listed in the stage summary so
that the analysis stage can blank their cells (§9.4, §9.7).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Mapping

from ..common.config import RunConfig
from ..common.correspondence import canonical_work_doi
from ..common.preprint_pairs import PairIndexes, build_pair_index, pair_specs
from ..common.dates import DateError, parse_partial_date
from ..common.eligibility import canonical_evaluation_id, evaluation_identity_status, unresolved_relations
from ..common.identifiers import IdentifierError, bare_doi, canonical_doi, canonicalise_url, normalise_doi
from ..common.interim import read_csv, resolve_interim_root, write_csv
from ..common.manifest import DEFAULT_MANIFEST_ROOT
from ..common.run_state import RowState, load_row_states
from ..extract.selectors import JOSS_SOURCE, WIKIVERSITY_SOURCE, sciety_scopes

WIKIVERSITY_MATCHED = "matched"   # state of a listed work with a dated Crossref record (wikiversity_reviewed)
CROSSREF_REVIEW_TYPE = "peer-review"

DEFAULT_PROCESSED_ROOT = Path("data/processed")

RECORD_COLUMNS = [
    "row_id", "row_entity_type", "source", "source_record_id", "source_container_id", "source_record_type",
    "review_record_id", "relation_type", "reviewed_work_id", "reviewed_canonical_work_id", "reviewed_work_doi",
    "work_id", "canonical_work_id", "work_doi", "correspondence_basis",
    "source_evaluation_id", "evaluation_doi", "evaluation_url", "canonical_evaluation_id",
    "evaluation_identity_status",
    "event_kind", "event_date_raw", "event_date_precision", "event_interval_start", "event_interval_end",
    "created", "deposited", "indexed", "issued", "posted",
    "title", "container_title", "relation_json", "record_flag", "attribution_basis", "exclusion_reason",
    "identifier_flag", "retrieved_at_utc", "walk_id", "page",
]
WORK_TYPES = ("posted-content", "journal-article")
WITHDRAWN_RE = re.compile(r"^\s*(?:WITHDRAWN\s*$|\[Withdrawn\])", re.IGNORECASE)
# D-076: a separate correction, corrigendum, erratum, retraction or
# expression-of-concern notice deposited as journal-article.
NOTICE_RE = re.compile(r"^\s*(?:Correction|Corrigendum|Erratum|Retraction(?:\s+notice)?|Expression\s+of\s+concern)"
                       r"(?::|\s+(?:to|for)\b)", re.IGNORECASE)
NOTICE_RECORD_TYPE = "journal-article"
RECORD_FLAGS = ("", "withdrawn", "placeholder_target", "malformed_target", "self_reference_target",
                "later_version", "missing_target", "correction_notice")


class NormalisationError(RuntimeError):
    """Raised when the record-level layer would violate a hard rule."""


# ------------------------------------------------------------------ helpers
def records_path(processed_root: Path, row_id: str) -> Path:
    return Path(processed_root) / f"records_{row_id}.csv"


EMPTY_DATE = {"event_date_raw": "", "event_date_precision": "", "event_interval_start": "", "event_interval_end": ""}


def _parse(value: str) -> dict[str, str]:
    """Date columns for one asserted value; all empty when absent or unparseable — never imputes."""
    try:
        interval = parse_partial_date(value)
    except DateError:
        return dict(EMPTY_DATE)
    if interval is None:
        return dict(EMPTY_DATE)
    return {"event_date_raw": str(value).strip(), "event_date_precision": interval.precision,
            "event_interval_start": interval.start.isoformat(), "event_interval_end": interval.end.isoformat()}


def _date_field_chain(spec: str | None, default: tuple[str, ...]) -> tuple[str, ...]:
    """Parse ``counting_event_date_field`` ("posted -> issued (note)") into field names."""
    if not spec:
        return default
    chain: list[str] = []
    for token in re.split(r"->|,|/", str(spec)):
        name = re.sub(r"\(.*?\)", "", token).strip().lower().replace(" ", "_")
        if name in ("posted", "issued", "created", "deposited", "indexed", "published_online",
                    "published_print", "evaluation_date"):
            chain.append(name)
    return tuple(chain) or default


def _event_date(interim: Mapping[str, str], chain: tuple[str, ...]) -> dict[str, str]:
    """First asserted date along the configured field chain, at its own precision."""
    for name in chain:
        parsed = _parse(interim.get(name, ""))
        if parsed["event_date_raw"]:
            return parsed
    return dict(EMPTY_DATE)


def _doi_id(doi: str) -> str:
    return f"doi:{doi}" if doi else ""


def _blank_record(row_id: str, entity: str, source: str) -> dict[str, str]:
    rec = {c: "" for c in RECORD_COLUMNS}
    rec.update(row_id=row_id, row_entity_type=entity, source=source)
    return rec


# -------------------------------------------------------------- Crossref works
def _has_journal_output(row: Mapping[str, Any]) -> bool:
    """D-076 applies to rows whose ``output_types`` include ``version_of_record``."""
    value = row.get("output_types") or []
    if isinstance(value, str):
        value = re.split(r"[;,]", value)
    return "version_of_record" in {str(v).strip() for v in value}


def work_records(row: Mapping[str, Any], interim_rows: list[Mapping[str, str]],
                 pairs: PairIndexes | None = None) -> list[dict[str, str]]:
    row_id = str(row["row_id"])
    pattern = row.get("doi_version_pattern") or None
    chain = _date_field_chain(row.get("counting_event_date_field"), ("posted", "issued"))
    journal_output = _has_journal_output(row)
    out: list[dict[str, str]] = []
    for r in interim_rows:
        if r.get("type") not in WORK_TYPES:
            continue
        doi = normalise_doi(r["doi"])
        asserted = normalise_doi(r.get("doi_original") or r["doi"])  # keeps a repeated slash if deposited so
        canonical, basis = canonical_work_doi(row, doi, pairs)
        rec = _blank_record(row_id, "work_record", "crossref")
        # The event kind follows the row's counting event, not the Crossref
        # type: an F1000-style version-1 article and a Copernicus discussion
        # paper are postings even when deposited as journal-article.
        kind = "final_article" if row.get("counting_event") == "final_article" else "posting"
        rec.update(_event_date(r, chain))
        rec.update(
            source_record_id=asserted, source_record_type=r.get("type", ""),
            work_id=_doi_id(asserted), canonical_work_id=_doi_id(canonical), work_doi=canonical,
            correspondence_basis=basis, relation_json=r.get("relation_json", ""),
            identifier_flag=r.get("doi_flag", ""),
            event_kind=kind,
            created=r.get("created", ""), deposited=r.get("deposited", ""), indexed=r.get("indexed", ""),
            issued=r.get("issued", ""), posted=r.get("posted", ""),
            title=r.get("title", ""), container_title=r.get("container_title", ""),
            attribution_basis=r.get("attribution_basis", ""),
            exclusion_reason=r.get("exclusion_reason", "") if str(r.get("included", "")).lower() == "false" else "",
            retrieved_at_utc=r.get("retrieved_at_utc", ""), walk_id=r.get("walk_id", ""), page=r.get("page", ""),
        )
        if WITHDRAWN_RE.match(r.get("title", "") or ""):
            rec["record_flag"] = "withdrawn"
        elif (journal_output and r.get("type") == NOTICE_RECORD_TYPE
              and NOTICE_RE.match(r.get("title", "") or "")):
            rec["record_flag"] = "correction_notice"
        out.append(rec)
    # later_version flag: informational — a work with several version records
    # keeps every record; the earliest-dated one carries the counting event.
    by_work: dict[str, list[dict[str, str]]] = {}
    for rec in out:
        by_work.setdefault(rec["canonical_work_id"], []).append(rec)
    for recs in by_work.values():
        dated = [x for x in recs if x["event_interval_start"]]
        if len(recs) > 1 and dated:
            earliest = min(x["event_interval_start"] for x in dated)
            for x in recs:
                if x["record_flag"] == "" and x["event_interval_start"] and x["event_interval_start"] > earliest:
                    x["record_flag"] = "later_version"
    return out


# -------------------------------------------------------- Crossref peer reviews
def _target_identifier(r: Mapping[str, str], pattern: str | None) -> tuple[str, str, str]:
    """(reviewed_work_id, reviewed_canonical_work_id, record_flag) for one relation line."""
    flag = r.get("target_flag", "")
    raw = r.get("target_id_raw", "")
    id_type = (r.get("target_id_type") or "").lower()
    if flag == "missing":
        return "", "", "missing_target"
    if flag in ("placeholder", "malformed", "self_reference"):
        return f"id:crossref:{raw}", f"id:crossref:{raw}", f"{flag}_target"
    if id_type in ("url", "uri"):
        try:
            wid = f"url:{canonicalise_url(raw)}"
        except IdentifierError:
            return f"id:crossref:{raw}", f"id:crossref:{raw}", "malformed_target"
        return wid, wid, ""
    try:
        doi = normalise_doi(raw)
    except IdentifierError:
        return f"id:crossref:{raw}", f"id:crossref:{raw}", "malformed_target"
    return _doi_id(doi), _doi_id(canonical_doi(doi, pattern)), ""


def review_records(row: Mapping[str, Any], interim_rows: list[Mapping[str, str]], cross_source_dois: set[str],
                   pairs: PairIndexes | None = None) -> list[dict[str, str]]:
    row_id = str(row["row_id"])
    pattern = row.get("doi_version_pattern") or None
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    seen_relations: set[tuple[str, str, str]] = set()
    for r in interim_rows:
        # The peer-review interim holds peer-review records and, for rows with
        # ``evaluation_record_types``, evaluation records deposited under a work type.
        if r.get("type") not in ("peer-review", *WORK_TYPES):
            continue
        doi = normalise_doi(r["doi"])
        if doi not in seen:
            seen.add(doi)
            rec = _blank_record(row_id, "evaluation_record", "crossref")
            # D-073: the event date of a Crossref evaluation record is ``issued``
            # only. ``created`` is a registration timestamp and stays a
            # diagnostic column; a record without ``issued`` has no interval and
            # is excluded downstream with ``missing_event_date``.
            rec.update(_event_date(r, ("issued",)))
            rec.update(
                source_record_id=doi, source_record_type=r.get("type") or "peer-review",
                identifier_flag=r.get("doi_flag", ""),
                review_record_id=doi, source_evaluation_id=doi, evaluation_doi=doi,
                canonical_evaluation_id=canonical_evaluation_id(source="crossref", source_evaluation_id=doi,
                                                                evaluation_doi=doi),
                evaluation_identity_status=evaluation_identity_status(
                    source_evaluation_id=doi, evaluation_doi=doi, cross_source_match=doi in cross_source_dois),
                event_kind="evaluation",
                created=r.get("created", ""), deposited=r.get("deposited", ""), indexed=r.get("indexed", ""),
                issued=r.get("issued", ""), posted=r.get("posted", ""),
                title=r.get("title", ""), container_title=r.get("container_title", ""),
                retrieved_at_utc=r.get("retrieved_at_utc", ""), walk_id=r.get("walk_id", ""), page=r.get("page", ""),
            )
            out.append(rec)
        wid, cwid, flag = _target_identifier(r, pattern)
        # D-074: one relation line per (source, review record, reviewed work).
        # A review met again in another walk or page of the same interim (the
        # same target relation repeated) adds no second line; the analysis
        # already treats relations as a set, so no count depends on this.
        relation_key = ("crossref", doi, wid)
        if relation_key in seen_relations:
            continue
        seen_relations.add(relation_key)
        rel = _blank_record(row_id, "evaluation_relation", "crossref")
        basis = ""
        if not flag and wid.startswith("doi:"):
            canonical, basis = canonical_work_doi(row, bare_doi(wid), pairs)
            cwid = _doi_id(canonical)
        rel.update(
            source_record_id=doi, source_record_type=r.get("type") or "peer-review", review_record_id=doi,
            identifier_flag=r.get("target_doi_flag", ""),
            source_evaluation_id=doi, evaluation_doi=doi,
            canonical_evaluation_id=canonical_evaluation_id(source="crossref", source_evaluation_id=doi,
                                                            evaluation_doi=doi),
            relation_type=r.get("target_relation_type") or "is-review-of",
            reviewed_work_id=wid, reviewed_canonical_work_id=cwid, correspondence_basis=basis,
            reviewed_work_doi=bare_doi(cwid),
            record_flag=flag, retrieved_at_utc=r.get("retrieved_at_utc", ""), walk_id=r.get("walk_id", ""),
            page=r.get("page", ""),
        )
        out.append(rel)
    return out


# ------------------------------------------------------------ Sciety docmaps
def sciety_records(row: Mapping[str, Any], interim_rows: list[Mapping[str, str]],
                   cross_source_dois: set[str]) -> list[dict[str, str]]:
    row_id = str(row["row_id"])
    pattern = row.get("doi_version_pattern") or None
    out: list[dict[str, str]] = []
    seen: set[str] = set()
    for r in interim_rows:
        eval_id = r.get("evaluation_id", "")
        eval_doi = ""
        if r.get("evaluation_doi"):
            try:
                eval_doi = normalise_doi(r["evaluation_doi"])
            except IdentifierError:
                eval_doi = ""
        canonical_eval = canonical_evaluation_id(source="sciety", source_evaluation_id=eval_id, evaluation_doi=eval_doi)
        if eval_id not in seen:
            seen.add(eval_id)
            rec = _blank_record(row_id, "evaluation_record", "sciety")
            rec.update(_parse(r.get("evaluation_date", "")))
            rec.update(
                source_record_id=eval_id, source_container_id=r.get("docmap_id", ""),
                source_record_type=r.get("evaluation_type", "") or "evaluation",
                review_record_id=eval_id, source_evaluation_id=eval_id, evaluation_doi=eval_doi,
                evaluation_url=r.get("evaluation_url", ""), canonical_evaluation_id=canonical_eval,
                evaluation_identity_status=evaluation_identity_status(
                    source_evaluation_id=eval_id, evaluation_doi=eval_doi,
                    cross_source_match=bool(eval_doi) and eval_doi in cross_source_dois),
                event_kind="evaluation",
                retrieved_at_utc=r.get("retrieved_at_utc", ""), walk_id=r.get("walk_id", ""), page=r.get("page", ""),
            )
            out.append(rec)
        rel = _blank_record(row_id, "evaluation_relation", "sciety")
        work_doi_raw = r.get("evaluated_work_doi", "")
        try:
            wdoi = normalise_doi(work_doi_raw) if work_doi_raw else ""
            wid, cwid, flag = (_doi_id(wdoi), _doi_id(canonical_doi(wdoi, pattern)), "") if wdoi \
                else ("", "", "missing_target")
        except IdentifierError:
            wid = cwid = f"id:sciety:{work_doi_raw}"
            flag = "malformed_target"
        rel.update(
            source_record_id=eval_id, source_container_id=r.get("docmap_id", ""),
            source_record_type=r.get("evaluation_type", "") or "evaluation",
            review_record_id=eval_id, source_evaluation_id=eval_id, evaluation_doi=eval_doi,
            evaluation_url=r.get("evaluation_url", ""), canonical_evaluation_id=canonical_eval,
            relation_type="docmap-input", reviewed_work_id=wid, reviewed_canonical_work_id=cwid,
            reviewed_work_doi=bare_doi(cwid), record_flag=flag, retrieved_at_utc=r.get("retrieved_at_utc", ""), walk_id=r.get("walk_id", ""),
            page=r.get("page", ""),
        )
        out.append(rel)
    return out


# ------------------------------------------------------------------- driver
def joss_records(row: Mapping[str, Any], interim_rows: list[Mapping[str, str]],
                 pairs: PairIndexes | None = None) -> list[dict[str, str]]:
    """Work records of a row counted from a catalogue of published papers.

    One line per catalogue record: the event is the publication, dated by
    ``published_at`` (UTC calendar day).  The catalogue lists a paper once,
    so there are no version records.  The ``state`` of a record (for example
    a paper retracted after publication) stays in the interim file and in
    the ``catalogue_check`` of the run manifest: a retracted paper was
    published and remains a work record without a flag.

    D-076 applies as it does to a Crossref row with a journal output: a
    record whose title is that of a separate notice is flagged
    ``correction_notice``.  A catalogue record has no Crossref type, so the
    title alone decides.
    """
    row_id = str(row["row_id"])
    journal_output = _has_journal_output(row)
    out: list[dict[str, str]] = []
    for r in interim_rows:
        doi = normalise_doi(r["doi"])
        asserted = normalise_doi(r.get("doi_original") or r["doi"])
        canonical, basis = canonical_work_doi(row, doi, pairs)
        rec = _blank_record(row_id, "work_record", JOSS_SOURCE)
        rec.update(_parse(r.get("published_at", "")))
        rec.update(
            source_record_id=asserted, source_record_type="catalogue_record",
            work_id=_doi_id(asserted), canonical_work_id=_doi_id(canonical), work_doi=canonical,
            correspondence_basis=basis, identifier_flag=r.get("doi_flag", ""), event_kind="final_article",
            title=r.get("title", "") or "",
            retrieved_at_utc=r.get("retrieved_at_utc", ""), walk_id=r.get("walk_id", ""), page=r.get("page", ""),
        )
        if journal_output and NOTICE_RE.match(r.get("title", "") or ""):
            rec["record_flag"] = "correction_notice"
        out.append(rec)
    return out


def wikiversity_records(row: Mapping[str, Any], interim_rows: list[Mapping[str, str]],
                        pairs: PairIndexes | None = None) -> list[dict[str, str]]:
    """Work records of a row counted from Wikiversity.

    One line per listed work whose state is ``matched``: the event is the
    publication, dated by ``issued`` of the Crossref record of the DOI the
    Wikidata item of the page names, at the precision of that record (a year
    for most works).  A listed work in any other state has no dated record;
    it stays in the interim file and in the ``wikiversity_check`` of the run
    manifest, and no line is written for it.

    D-076 applies as it does to a Crossref row with a journal output: a
    record whose title is that of a separate notice is flagged
    ``correction_notice``.
    """
    row_id = str(row["row_id"])
    journal_output = _has_journal_output(row)
    out: list[dict[str, str]] = []
    for r in interim_rows:
        if r.get("state") != WIKIVERSITY_MATCHED:
            continue
        doi = normalise_doi(r["doi"])
        asserted = normalise_doi(r.get("doi_original") or r["doi"])
        canonical, basis = canonical_work_doi(row, doi, pairs)
        rec = _blank_record(row_id, "work_record", WIKIVERSITY_SOURCE)
        rec.update(_parse(r.get("issued", "")))
        rec.update(
            source_record_id=asserted, source_record_type="listed_work",
            work_id=_doi_id(asserted), canonical_work_id=_doi_id(canonical), work_doi=canonical,
            correspondence_basis=basis, identifier_flag=r.get("doi_flag", ""), event_kind="final_article",
            issued=r.get("issued", "") or "", title=r.get("title", "") or "",
            retrieved_at_utc=r.get("retrieved_at_utc", ""), walk_id=r.get("walk_id", ""), page=r.get("page", ""),
        )
        if journal_output and NOTICE_RE.match(r.get("title", "") or ""):
            rec["record_flag"] = "correction_notice"
        out.append(rec)
    return out


def _sciety_files(row: Mapping[str, Any], interim_root: Path) -> list[Path]:
    return [interim_root / f"sciety_evaluations__{s.group_slug}.csv" for s in sciety_scopes([row])]


def _read_if_exists(path: Path) -> list[Mapping[str, str]]:
    return list(read_csv(path)) if path.exists() else []


def _primary_interim_files(row: Mapping[str, Any], state: RowState, interim_root: Path) -> list[list[Path]]:
    """Interim files read by ``build_row_records``, one group per primary source of the row."""
    row_id = str(row["row_id"])
    selector = row.get("extraction_selector") or {}
    selector = selector if isinstance(selector, Mapping) else {}
    groups: list[list[Path]] = []
    crossref = selector.get("crossref") or {}
    if crossref.get("role", "primary") != "cross_check" \
            and any(k.startswith("crossref/") for k in state.primary_scopes):
        works = interim_root / f"crossref_works__{row_id}.csv"
        reviews = interim_root / f"crossref_peer_reviews__{row_id}.csv"
        record_types = [str(t) for t in crossref.get("record_types") or []]
        if not record_types:
            groups.append([works, reviews])     # the selector does not say which stage writes a file
        else:
            # each Crossref stage writes a file for every row it serves, with or without records
            if any(t != CROSSREF_REVIEW_TYPE for t in record_types):
                groups.append([works])
            if CROSSREF_REVIEW_TYPE in record_types or crossref.get("evaluation_record_types"):
                groups.append([reviews])
    if (selector.get("sciety") or {}).get("role", "primary") != "cross_check" \
            and any(k.startswith("sciety/") for k in state.primary_scopes):
        groups.append(_sciety_files(row, interim_root))
    if any(k.startswith(f"{JOSS_SOURCE}/") for k in state.primary_scopes):
        groups.append([interim_root / f"joss_catalogue_works__{row_id}.csv"])
    if any(k.startswith(f"{WIKIVERSITY_SOURCE}/") for k in state.primary_scopes):
        groups.append([interim_root / f"wikiversity_works__{row_id}.csv"])
    return groups


def missing_interim_sources(platforms: list[Mapping[str, Any]], states: Mapping[str, RowState],
                            interim_root: Path) -> dict[str, list[str]]:
    """Rows with complete extraction for which an interim file of a primary source is absent.

    The manifest says such a row was collected, yet a file that the collection
    writes for it is not under ``interim_root``. Reading on would write a
    records file without the works or without the reviews of the row, so the
    stage stops instead. For Crossref the works file and the peer-review file
    are required separately, each when ``record_types`` of the selector calls
    for it; the Sciety groups of a row are reported only when the file of
    every group is absent.
    """
    missing: dict[str, list[str]] = {}
    for row in platforms:
        row_id = str(row["row_id"])
        state = states.get(row_id)
        if state is None or not state.primary_scopes or state.extraction_status != "complete":
            continue
        names = [p.name for group in _primary_interim_files(row, state, interim_root)
                 if group and not any(p.exists() for p in group) for p in group]
        if names:
            missing[row_id] = names
    return missing


def _cross_source_dois(row: Mapping[str, Any], state: RowState, interim_root: Path) -> tuple[set[str], set[str]]:
    """(crossref review DOIs, sciety evaluation DOIs) available for identity confirmation.

    A source contributes only when its scopes are complete — primary or
    cross-check alike; an incomplete cross-check scope confirms nothing.
    """
    crossref: set[str] = set()
    sciety: set[str] = set()
    complete = {k for k, v in {**state.primary_scopes, **state.cross_check_scopes}.items() if v == "complete"}
    if any(k.startswith("crossref/") and k.endswith("__peer-review") for k in complete):
        for r in _read_if_exists(interim_root / f"crossref_peer_reviews__{row['row_id']}.csv"):
            try:
                crossref.add(normalise_doi(r["doi"]))
            except IdentifierError:
                continue
    if any(k.startswith("sciety/") for k in complete):
        for path in _sciety_files(row, interim_root):
            for r in _read_if_exists(path):
                if r.get("evaluation_doi"):
                    try:
                        sciety.add(normalise_doi(r["evaluation_doi"]))
                    except IdentifierError:
                        continue
    return crossref, sciety


def build_row_records(row: Mapping[str, Any], state: RowState, interim_root: Path,
                      pairs: PairIndexes | None = None) -> list[dict[str, str]]:
    """All record lines of one row from its complete scopes (primary sources only)."""
    row_id = str(row["row_id"])
    crossref_dois, sciety_dois = _cross_source_dois(row, state, interim_root)
    records: list[dict[str, str]] = []
    selector = row.get("extraction_selector") or {}
    crossref_role = (selector.get("crossref") or {}).get("role", "primary") if isinstance(selector, Mapping) else "primary"
    sciety_role = (selector.get("sciety") or {}).get("role", "primary") if isinstance(selector, Mapping) else "primary"
    if crossref_role != "cross_check" and any(k.startswith("crossref/") for k in state.primary_scopes):
        works = _read_if_exists(interim_root / f"crossref_works__{row_id}.csv")
        records.extend(work_records(row, works, pairs))
        reviews = _read_if_exists(interim_root / f"crossref_peer_reviews__{row_id}.csv")
        records.extend(review_records(row, reviews, sciety_dois, pairs))
    if sciety_role != "cross_check" and any(k.startswith("sciety/") for k in state.primary_scopes):
        for path in _sciety_files(row, interim_root):
            records.extend(sciety_records(row, _read_if_exists(path), crossref_dois))
    if any(k.startswith(f"{JOSS_SOURCE}/") for k in state.primary_scopes):
        catalogue = _read_if_exists(interim_root / f"joss_catalogue_works__{row_id}.csv")
        records.extend(joss_records(row, catalogue, pairs))
    if any(k.startswith(f"{WIKIVERSITY_SOURCE}/") for k in state.primary_scopes):
        listed = _read_if_exists(interim_root / f"wikiversity_works__{row_id}.csv")
        records.extend(wikiversity_records(row, listed, pairs))
    for rec in records:
        if rec["record_flag"] not in RECORD_FLAGS:
            raise NormalisationError(f"{row_id}: unknown record_flag {rec['record_flag']!r}")
    dangling = unresolved_relations(records)
    if dangling:
        raise NormalisationError(f"{row_id}: {len(dangling)} relation line(s) without a parent evaluation "
                                 f"record, e.g. {dangling[:3]}")
    return records


def build_pair_indexes(platforms: list[Mapping[str, Any]], states: Mapping[str, RowState],
                       interim_root: Path) -> PairIndexes:
    """D-041 pair indexes from the interim work records of both rows of each declared pair.

    A row contributes edges only when its extraction is complete; a pair
    asserted by the complete side alone still counts (either side suffices).
    """
    indexes = []
    for spec in pair_specs(platforms):
        def works(row_id: str) -> list[Mapping[str, str]]:
            state = states.get(row_id)
            if state is None or state.extraction_status != "complete":
                return []
            return _read_if_exists(interim_root / f"crossref_works__{row_id}.csv")
        indexes.append(build_pair_index(spec, works(spec.preprint_row), works(spec.article_row)))
    return PairIndexes(indexes)


def run(run_config: RunConfig, sources_config: Mapping[str, Any], platforms: list[Mapping[str, Any]], logger, *,
        interim_root=None, manifest_root: Path | None = None, processed_root: Path | None = None,
        **_ignored) -> dict[str, Any]:
    interim_root = resolve_interim_root(interim_root)
    manifest_root = Path(manifest_root or DEFAULT_MANIFEST_ROOT)
    processed_root = Path(processed_root or DEFAULT_PROCESSED_ROOT)
    processed_root.mkdir(parents=True, exist_ok=True)
    _, states = load_row_states(manifest_root, run_config.run_id, platforms)
    missing = missing_interim_sources(platforms, states, Path(interim_root))
    if missing:
        logger.event("normalise_interim_missing", interim_root=str(interim_root), rows=missing)
        shown = "; ".join(f"{row_id}: {', '.join(names)}" for row_id, names in sorted(missing.items())[:5])
        raise NormalisationError(
            f"{len(missing)} row(s) with complete extraction lack an interim file under {interim_root} "
            f"({shown}). Nothing was written. Check PRC_INTERIM_ROOT.")
    pairs = build_pair_indexes(platforms, states, interim_root)
    summary: dict[str, Any] = {"run_id": run_config.run_id, "rows": {}, "preprint_pairs": pairs.summary()}
    for index in pairs.indexes:
        logger.event("normalise_preprint_pairs", **{k: v for k, v in index.summary().items() if k != "conflicts"})
        for conflict in index.conflicts:
            logger.event("normalise_preprint_pair_conflict", **conflict)
    for row in platforms:
        row_id = str(row["row_id"])
        state = states[row_id]
        path = records_path(processed_root, row_id)
        if not state.primary_scopes:
            summary["rows"][row_id] = {"status": "no_source", "n_records": 0}
            continue
        if state.extraction_status != "complete":
            if path.exists():
                path.unlink()
            summary["rows"][row_id] = {"status": state.extraction_status, "blocking_scopes": state.blocking_scopes,
                                       "n_records": 0}
            logger.event("normalise_row_blocked", row_id=row_id, extraction_status=state.extraction_status,
                         blocking_scopes=state.blocking_scopes)
            continue
        records = build_row_records(row, state, interim_root, pairs)
        n = write_csv(path, RECORD_COLUMNS, records)
        counts = {k: sum(1 for r in records if r["row_entity_type"] == k)
                  for k in ("work_record", "evaluation_record", "evaluation_relation")}
        flagged = sum(1 for r in records if r["record_flag"])
        summary["rows"][row_id] = {"status": "complete", "n_records": n, **counts, "n_flagged": flagged,
                                   "cross_check_complete": state.cross_check_complete}
        logger.event("normalise_row_written", row_id=row_id, path=str(path), n_records=n, **counts)
    (processed_root / "normalisation_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return summary
