"""Stage ``extract_joss_catalogue``: the catalogue of published papers of one journal.

Retrieval unit: one walk of the scope ``published__all`` through the pages of
the catalogue named by the selector of a register row, from page 1 onwards.
The catalogue is ordered from the newest paper to the oldest and states no
total, so completeness rests on four checks made after the walk:

* the walk ends on two consecutive pages with an empty list, and no record
  follows an empty page;
* every page before the last non-empty one holds ``page_size`` records;
* no DOI occurs twice;
* page 1, read again after the walk as the scope
  ``published__first_page_recheck``, lists the same DOIs in the same order;
* the catalogue holds no fewer records than Crossref holds journal articles
  of the journal (one request with ``rows=0``, the scope
  ``published__crossref_count``).  The walk rules cannot see an empty
  answer in the place of the last page; this comparison can.  It is
  one-sided because the Crossref record of a paper is made after the paper
  enters the catalogue.

A paper published during the walk moves every later record one position
down; that repeats a record and loses none, and it changes page 1.  When a
check fails the catalogue is walked again (``max_walk_attempts``); no
tolerance applies.  A record whose DOI does not match the selector of the
row stops the stage: no foreign record is silently discarded.

Flattening: one line per record, in catalogue order, with the DOI, the state
and the dates of submission and publication (UTC calendar day).  Complete
and checked walks only.  This module never aggregates, and it requests
nothing when no register row is counted from the catalogue.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping
from urllib.parse import quote

from ..common.config import RunConfig
from ..common.http import PoliteClient, default_transport
from ..common.identifiers import IdentifierError, collapse_repeated_slashes, identifier_flag, normalise_doi
from ..common.interim import JOSS_WORK_COLUMNS, resolve_interim_root, write_csv
from ..common.manifest import (DEFAULT_MANIFEST_ROOT, WalkRecord, list_walks, run_manifest_path,
                               update_run_manifest_scope)
from ..common.raw_store import RawStore
from ..common.walk import CursorWalker, ParsedPage
from .crossref_common import ExtractionIncomplete, http_settings
from .selectors import JOSS_SOURCE, JossScope, joss_scopes

SOURCE = JOSS_SOURCE
COUNT_SCOPE_ID = "published__crossref_count"
DEFAULT_MAX_PAGES = 2000
DEFAULT_WALK_ATTEMPTS = 3


class CatalogueFormatError(ValueError):
    """A page of the catalogue does not have the expected shape."""


class ForeignRecordError(ValueError):
    """A record of the catalogue does not belong to the row that declares it."""


@dataclass
class JossOutcome:
    scope: JossScope
    walk: WalkRecord | None
    recheck: WalkRecord | None = None
    count: WalkRecord | None = None
    check: dict[str, Any] = field(default_factory=dict)
    attempts: int = 0
    rows_written: int = 0
    reason: str = ""

    @property
    def complete(self) -> bool:
        return bool(self.walk is not None and self.walk.is_complete and self.recheck is not None
                    and self.recheck.is_complete and self.count is not None and self.count.is_complete
                    and self.check.get("passed"))


def build_client(run_config: RunConfig, sources_config: Mapping[str, Any], *, transport=None,
                 sleeper=None, logger=None) -> PoliteClient:
    settings = http_settings(run_config, sources_config, SOURCE)
    rate = sources_config["sources"][SOURCE].get("rate_limit") or {}
    per_second = float(rate.get("max_requests_per_second") or 1)
    kwargs: dict[str, Any] = dict(
        user_agent=run_config.user_agent(), timeout_seconds=float(settings["timeout_seconds"]),
        max_attempts_per_page=int(settings["max_attempts_per_page"]),
        backoff_seconds=[float(b) for b in settings["backoff_seconds"]],
        min_interval_seconds=1.0 / per_second if per_second > 0 else 1.0,
        accept=str(settings["accept"]), transport=transport or default_transport, logger=logger)
    if sleeper is not None:
        kwargs["sleeper"] = sleeper
    return PoliteClient(**kwargs)


def page_url(sources_config: Mapping[str, Any], scope: JossScope, page: int) -> str:
    """Address of one page; the selector of the row must name the configured catalogue."""
    source = sources_config["sources"][SOURCE]
    base = source["base_url"].rstrip("/")
    declared = base + source["endpoints"]["published"]
    if scope.catalogue_url.rstrip("/") != declared:
        raise ValueError(f"row {scope.row_id} declares the catalogue {scope.catalogue_url!r}; "
                         f"config/sources.yaml declares {declared!r}")
    return base + source["query_templates"]["published_page"].strip().format(page=int(page))


def count_url(run_config: RunConfig, sources_config: Mapping[str, Any]) -> str:
    """Address of the reference count: journal articles of the journal in Crossref, no records requested."""
    block = sources_config["sources"][SOURCE].get("reference_count")
    if not isinstance(block, Mapping) or not block.get("url_template") or not block.get("issn"):
        raise ValueError(f"config/sources.yaml: sources.{SOURCE}.reference_count needs url_template and issn")
    return str(block["url_template"]).strip().format(
        issn=block["issn"], record_type=block.get("record_type", "journal-article"),
        mailto=quote(run_config.mailto, safe="@"))


def parse_total(payload: object) -> int:
    message = payload.get("message") if isinstance(payload, Mapping) else None
    total = message.get("total-results") if isinstance(message, Mapping) else None
    if isinstance(total, bool) or not isinstance(total, int) or total < 0:
        raise CatalogueFormatError("the reference count carries no total-results")
    return total


def parse_records(payload: object) -> list[Mapping[str, Any]]:
    if not isinstance(payload, list) or not all(isinstance(r, Mapping) for r in payload):
        raise CatalogueFormatError("a catalogue page must be a list of records")
    return payload


def record_doi(record: Mapping[str, Any]) -> str:
    raw = record.get("doi")
    if not isinstance(raw, str) or not raw.strip():
        raise CatalogueFormatError("catalogue record without a DOI")
    try:
        return collapse_repeated_slashes(normalise_doi(raw))
    except IdentifierError as exc:
        raise CatalogueFormatError(f"catalogue record with a malformed DOI {raw!r}") from exc


def record_title(record: Mapping[str, Any]) -> str:
    """Title of a catalogue record on one line; ``""`` when the record carries none.

    The title is kept for the rule on separate notices (D-076) only.
    """
    raw = record.get("title")
    return " ".join(raw.split()) if isinstance(raw, str) else ""


def utc_day(value: object) -> str:
    """UTC calendar day of a catalogue timestamp; ``""`` when absent or not a timestamp."""
    text = str(value or "").strip()
    if not text:
        return ""
    try:
        stamp = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return ""
    if stamp.tzinfo is not None:
        stamp = stamp.astimezone(timezone.utc)
    return stamp.date().isoformat()


def _walk_parser(state: dict, max_pages: int):
    """Page parser of the main walk: next page number as the continuation, two empty pages as the end."""
    import json

    def parse(body: bytes) -> ParsedPage:
        records = parse_records(json.loads(body.decode("utf-8")))
        for record in records:
            record_doi(record)
        if state["page"] > max_pages:
            raise CatalogueFormatError(f"catalogue exceeds {max_pages} pages")
        if not records:
            state["empty_run"] += 1
            if state["empty_run"] >= 2:
                return ParsedPage(0, None, terminal=True)
            return ParsedPage(0, str(state["page"] + 1))
        if state["empty_run"]:
            raise CatalogueFormatError(f"records on page {state['page']} after an empty page")
        return ParsedPage(len(records), str(state["page"] + 1))
    return parse


def _recheck_parser(body: bytes) -> ParsedPage:
    import json
    records = parse_records(json.loads(body.decode("utf-8")))
    for record in records:
        record_doi(record)
    return ParsedPage(len(records), None, terminal=True)


def _count_parser(body: bytes) -> ParsedPage:
    import json
    parse_total(json.loads(body.decode("utf-8")))
    return ParsedPage(0, None, terminal=True)


def reference_check(store: RawStore, count: WalkRecord, check: dict[str, Any]) -> dict[str, Any]:
    """Add the comparison with the reference count to a catalogue check; returns the same mapping."""
    total = parse_total(store.read_response_json(count.pages[0].response_path))
    check.update(crossref_journal_articles=total, crossref_count_walk_id=count.walk_id,
                 crossref_count_sha256=count.pages[0].sha256,
                 crossref_count_accepted_at_utc=count.pages[0].accepted_at_utc,
                 catalogue_minus_crossref=check["records"] - total)
    if check["records"] < total:
        check["failures"].append(f"catalogue holds {check['records']} records, Crossref holds {total} journal articles")
        check["passed"] = False
    return check


def _page_records(store: RawStore, walk: WalkRecord):
    for page in walk.pages:
        yield page, parse_records(store.read_response_json(page.response_path))


def catalogue_check(store: RawStore, walk: WalkRecord, recheck: WalkRecord, scope: JossScope,
                    page_size: int) -> dict[str, Any]:
    """The completeness checks of the module docstring, from the stored responses only."""
    pages = list(_page_records(store, walk))
    dois_by_page = [[record_doi(r) for r in records] for _, records in pages]
    dois = [d for page in dois_by_page for d in page]
    duplicates = sorted(d for d, n in Counter(dois).items() if n > 1)
    non_empty = [(entry.page, page) for (entry, _), page in zip(pages, dois_by_page) if page]
    short_pages = [number for number, page in non_empty[:-1] if len(page) != page_size]
    foreign = [d for d in dois if not scope.doi_matches(d)]
    again = [record_doi(r) for _, records in _page_records(store, recheck) for r in records]
    first = dois_by_page[0] if dois_by_page else []
    states = Counter(str(r.get("state") or "") for _, records in pages for r in records)
    no_date = sum(1 for _, records in pages for r in records if not utc_day(r.get("published_at")))
    no_title = sum(1 for _, records in pages for r in records if not record_title(r))
    failures = []
    if first != again:
        failures.append("first page changed during the walk")
    if duplicates:
        failures.append(f"{len(duplicates)} DOI(s) occur twice")
    if short_pages:
        failures.append(f"page(s) {short_pages} hold fewer than {page_size} records before the last page")
    if foreign:
        failures.append(f"{len(foreign)} record(s) outside the selector of row {scope.row_id}")
    return {
        "passed": not failures, "failures": failures,
        "records": len(dois), "pages_with_records": len(non_empty), "page_size": page_size,
        "first_page_unchanged": first == again,
        "first_page_sha256": walk.pages[0].sha256 if walk.pages else None,
        "recheck_walk_id": recheck.walk_id,
        "recheck_sha256": recheck.pages[0].sha256 if recheck.pages else None,
        "recheck_accepted_at_utc": recheck.pages[0].accepted_at_utc if recheck.pages else None,
        "duplicate_dois": len(duplicates), "duplicate_doi_examples": duplicates[:10],
        "short_pages": short_pages,
        "foreign_records": len(foreign), "foreign_doi_examples": foreign[:10],
        "states": dict(sorted(states.items())),
        "records_not_accepted": sum(n for state, n in states.items() if state != "accepted"),
        "records_without_published_at": no_date,
        "records_without_title": no_title,
    }


def flatten_walk(store: RawStore, walk: WalkRecord, scope: JossScope) -> list[dict[str, Any]]:
    if not walk.is_complete:
        raise ExtractionIncomplete(f"walk {walk.walk_id} of scope {walk.scope} is {walk.state}")
    rows: list[dict[str, Any]] = []
    for page, records in _page_records(store, walk):
        for record in records:
            raw = str(record.get("doi"))
            rows.append({
                "doi": record_doi(record), "doi_original": raw, "doi_flag": identifier_flag(raw),
                "title": record_title(record),
                "state": str(record.get("state") or ""),
                "submitted_at": utc_day(record.get("submitted_at")),
                "published_at": utc_day(record.get("published_at")),
                "retrieved_at_utc": page.accepted_at_utc, "platform_id": scope.row_id,
                "walk_id": walk.walk_id, "page": page.page, "accepted_attempt": page.accepted_attempt,
            })
    return rows


def _entry(walk: WalkRecord | None, status: str, reason: str, **more) -> dict[str, Any]:
    """Scope entry of the run manifest: the walk this stage relies on, not the latest complete one.

    A walk can be complete as a walk and still fail the catalogue checks, so
    the status and the selected walk are set here explicitly.
    """
    chosen = walk if (walk is not None and status == "complete") else None
    return {"extraction_status": status, "selected_walk_id": chosen.walk_id if chosen else None,
            "selection_reason": reason, "completed_at": chosen.ended_at_utc if chosen else None,
            "pages": len(chosen.pages) if chosen else None, "items": chosen.items_total if chosen else None,
            "completion": chosen.completion if chosen else None,
            "anomalies": chosen.anomalies if chosen else [], **more}


def run(run_config: RunConfig, sources_config: Mapping[str, Any], platforms: list[Mapping[str, Any]], logger,
        *, raw_root=None, manifest_root: Path | None = None, interim_root=None, transport=None, sleeper=None,
        force_new_walk: bool = False) -> list[JossOutcome]:
    scopes = joss_scopes(platforms)
    if not scopes:
        if logger is not None:
            logger.event("stage_without_scope", source=SOURCE)
        return []
    store = RawStore(raw_root)
    manifest_root = Path(manifest_root) if manifest_root else DEFAULT_MANIFEST_ROOT
    interim = resolve_interim_root(interim_root)
    pagination = sources_config["sources"][SOURCE].get("pagination") or {}
    page_size = int(pagination["page_size"])
    first_page = str(int(pagination.get("first_page", 1)))
    max_pages = int(pagination.get("max_pages", DEFAULT_MAX_PAGES))
    max_attempts = max(1, int(pagination.get("max_walk_attempts", DEFAULT_WALK_ATTEMPTS)))
    client = build_client(run_config, sources_config, transport=transport, sleeper=sleeper, logger=logger)
    manifest_path = run_manifest_path(manifest_root, run_config.run_id)
    manifest_kwargs = dict(run_id=run_config.run_id, cutoff=run_config.analysis_cutoff_date.isoformat(),
                           policy=run_config.selected_walk_policy, source=SOURCE)

    def walks_of(scope_name: str) -> list[WalkRecord]:
        return list_walks(manifest_root, run_config.run_id, SOURCE, scope_name)

    def walk_scope(scope_name: str, build_url, parse_page, force: bool) -> WalkRecord | None:
        walker = CursorWalker(client=client, store=store, manifest_root=manifest_root, run_id=run_config.run_id,
                              source=SOURCE, scope=scope_name, logger=logger)
        try:
            return walker.run(build_url=build_url, parse_page=parse_page, initial_cursor=first_page,
                              force_new_walk=force)
        except CatalogueFormatError as exc:
            # the walk is already closed as failed in its manifest
            if logger is not None:
                logger.event("catalogue_format_error", source=SOURCE, scope=scope_name, error=str(exc))
            walks = walks_of(scope_name)
            return walks[-1] if walks else None

    outcomes: list[JossOutcome] = []
    foreign_error: ForeignRecordError | None = None
    for scope in scopes:
        page_url(sources_config, scope, 1)   # configuration checks before any request
        reference_url = count_url(run_config, sources_config)
        outcome = JossOutcome(scope=scope, walk=None)
        for attempt in range(1, max_attempts + 1):
            outcome.attempts = attempt
            force = force_new_walk or attempt > 1
            known = {w.walk_id for w in walks_of(scope.scope_id)}
            state = {"page": 1, "empty_run": 0}

            def main_url(cursor: str, sc=scope, st=state) -> str:
                st["page"] = int(cursor)
                if st["page"] == 1:
                    st["empty_run"] = 0
                return page_url(sources_config, sc, st["page"])

            outcome.walk = walk_scope(scope.scope_id, main_url, _walk_parser(state, max_pages), force)
            outcome.recheck, outcome.count, outcome.check = None, None, {}
            if outcome.walk is None or not outcome.walk.is_complete:
                outcome.reason = f"{scope.scope_id}: {outcome.walk.state if outcome.walk else 'no walk'}"
                break
            fresh = outcome.walk.walk_id not in known

            def recheck_url(cursor: str, sc=scope) -> str:
                return page_url(sources_config, sc, 1)

            recheck = walk_scope(scope.recheck_scope_id, recheck_url, _recheck_parser, force or fresh)
            if (recheck is not None and recheck.is_complete and not (force or fresh)
                    and recheck.started_at_utc < outcome.walk.ended_at_utc):
                # a reused recheck must have been made after the reused walk
                recheck = walk_scope(scope.recheck_scope_id, recheck_url, _recheck_parser, True)
            outcome.recheck = recheck
            if recheck is None or not recheck.is_complete:
                outcome.reason = f"{scope.recheck_scope_id}: {recheck.state if recheck else 'no walk'}"
                break
            outcome.check = catalogue_check(store, outcome.walk, recheck, scope, page_size)

            def reference(cursor: str) -> str:
                return reference_url

            count = walk_scope(COUNT_SCOPE_ID, reference, _count_parser, force or fresh)
            if (count is not None and count.is_complete and not (force or fresh)
                    and count.started_at_utc < outcome.walk.ended_at_utc):
                count = walk_scope(COUNT_SCOPE_ID, reference, _count_parser, True)
            outcome.count = count
            if count is None or not count.is_complete:
                outcome.reason = f"{COUNT_SCOPE_ID}: {count.state if count else 'no walk'}"
                break
            reference_check(store, count, outcome.check)
            if logger is not None:
                logger.event("catalogue_check", source=SOURCE, scope=scope.scope_id, attempt=attempt,
                             walk_id=outcome.walk.walk_id, passed=outcome.check["passed"],
                             failures=outcome.check["failures"], records=outcome.check["records"])
            outcome.reason = "; ".join(outcome.check["failures"])
            if outcome.check["passed"] or outcome.check["foreign_records"]:
                break
        status = "complete" if outcome.complete else (
            "failed" if (outcome.walk is not None and outcome.walk.state == "failed") else "incomplete")
        reason = (f"catalogue checks passed on attempt {outcome.attempts}" if outcome.complete
                  else f"not usable: {outcome.reason}")
        update_run_manifest_scope(
            manifest_path, scope=scope.scope_id, walks=walks_of(scope.scope_id), **manifest_kwargs,
            extra=_entry(outcome.walk, status, reason, catalogue_check=outcome.check,
                         walk_attempts=outcome.attempts))
        recheck_ok = outcome.recheck is not None and outcome.recheck.is_complete
        update_run_manifest_scope(
            manifest_path, scope=scope.recheck_scope_id, walks=walks_of(scope.recheck_scope_id), **manifest_kwargs,
            extra=_entry(outcome.recheck, "complete" if recheck_ok else "incomplete",
                         "first page read again after the walk" if recheck_ok else "no complete recheck",
                         role="stability_probe"))
        count_ok = outcome.count is not None and outcome.count.is_complete
        if outcome.count is not None:
            update_run_manifest_scope(
                manifest_path, scope=COUNT_SCOPE_ID, walks=walks_of(COUNT_SCOPE_ID), **manifest_kwargs,
                extra=_entry(outcome.count, "complete" if count_ok else "incomplete",
                             "reference count read after the walk" if count_ok else "no complete reference count",
                             role="reference_count"))
        if outcome.complete:
            rows = flatten_walk(store, outcome.walk, scope)
            outcome.rows_written = write_csv(interim / f"joss_catalogue_works__{scope.row_id}.csv",
                                             JOSS_WORK_COLUMNS, rows)
            if logger is not None:
                logger.event("scope_flattened", source=SOURCE, scope=scope.scope_id, rows=outcome.rows_written,
                             records_not_accepted=outcome.check["records_not_accepted"],
                             records_without_title=outcome.check["records_without_title"])
        else:
            if logger is not None:
                logger.event("scope_blocked", source=SOURCE, scope=scope.scope_id, reason=outcome.reason,
                             blocked_rows=[scope.row_id])
            if outcome.check.get("foreign_records"):
                foreign_error = ForeignRecordError(
                    f"{scope.scope_id}: {outcome.check['foreign_records']} record(s) do not match the selector "
                    f"of row {scope.row_id}, e.g. {outcome.check['foreign_doi_examples'][:3]}")
        outcomes.append(outcome)
    if foreign_error is not None:
        raise foreign_error
    incomplete = [o for o in outcomes if not o.complete]
    if incomplete:
        detail = "; ".join(f"{o.scope.scope_id}: {o.reason} (blocks {o.scope.row_id})" for o in incomplete)
        raise ExtractionIncomplete(f"{len(incomplete)} catalogue scope(s) not complete — {detail}")
    return outcomes
