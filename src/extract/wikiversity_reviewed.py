"""Stage ``extract_wikiversity_reviewed``: the reviewed works of the journals of one register row.

Retrieval unit: one collection for a register row counted from Wikiversity,
made of five scopes of the source ``wikiversity``:

* ``review_pages__all`` - the discussion pages that use the review template
  named by the selector, read until an answer carries no continuation;
* ``review_pages__first_page_recheck`` - the first page of that list, read
  again after the walk;
* ``item_ids__by_page`` - the Wikidata item of every article page, in
  batches of page titles;
* ``statements__by_item`` - the statements of those items, by item id only
  (no search and no selection is made in Wikidata);
* ``crossref__journal_articles`` - the journal articles Crossref holds under
  the DOI prefix of the journals.

A work is the article page of a listed discussion page under one of the
journals of the selector.  Its DOI is read from the Wikidata item named by
the page, its date from the Crossref record of that DOI.  When the item
names several DOIs of the journals, the record with the more precise date
is taken, then the earlier one.

Completeness rests on checks made from the stored responses only:

* the first page of the list, read again after the walk, names the same
  pages in the same order, and no page occurs twice;
* an item id was read for every work and the statements for every item;
* the number of Crossref records read equals the total stated by Crossref,
  and no DOI occurs twice among them.

When a check fails the whole collection is made again
(``max_walk_attempts``); no tolerance applies.  A listed page that lies
under a prefix the selector does not name stops the stage: no foreign page
is silently discarded.  A work without an item, without a DOI of the
journals or without a Crossref record does not stop the stage: it is
written with its state and is not counted.

Flattening: one line per work, in list order, with its state.  Complete and
checked collections only.  This module never aggregates, and it requests
nothing when no register row is counted from Wikiversity.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping
from urllib.parse import quote

from ..common.config import RunConfig
from ..common.http import PoliteClient, default_transport
from ..common.identifiers import IdentifierError, collapse_repeated_slashes, identifier_flag, normalise_doi
from ..common.interim import WIKIVERSITY_WORK_COLUMNS, resolve_interim_root, write_csv
from ..common.manifest import (DEFAULT_MANIFEST_ROOT, WalkRecord, list_walks, run_manifest_path,
                               update_run_manifest_scope)
from ..common.raw_store import RawStore
from ..common.walk import CursorWalker, ParsedPage
from .crossref_common import ExtractionIncomplete, http_settings
from .selectors import (WIKIVERSITY_CROSSREF_SCOPE_ID, WIKIVERSITY_ITEMS_SCOPE_ID, WIKIVERSITY_SOURCE,
                        WIKIVERSITY_STATEMENTS_SCOPE_ID, SelectorError, WikiversityScope, wikiversity_scopes)

SOURCE = WIKIVERSITY_SOURCE
DEFAULT_WALK_ATTEMPTS = 3
MAX_LIST_PAGES = 200
MAX_CROSSREF_PAGES = 50

MATCHED = "matched"
PAGE_MISSING = "page_missing"
NO_ITEM = "no_item"
ITEM_MISSING = "item_missing"
NO_DOI = "no_doi"
NO_RECORD = "no_record"
NO_DATE = "no_date"
DOI_SHARED = "doi_shared"


class ResponseFormatError(ValueError):
    """An answer of one of the three services does not have the expected shape."""


class ForeignPageError(ValueError):
    """A listed page does not belong to the row that declares the source."""


@dataclass
class WikiversityOutcome:
    scope: WikiversityScope
    walk: WalkRecord | None
    recheck: WalkRecord | None = None
    items: WalkRecord | None = None
    statements: WalkRecord | None = None
    crossref: WalkRecord | None = None
    check: dict[str, Any] = field(default_factory=dict)
    attempts: int = 0
    rows_written: int = 0
    reason: str = ""

    @property
    def complete(self) -> bool:
        return bool(self.check.get("complete"))


# ------------------------------------------------------------ configuration
@dataclass(frozen=True)
class Settings:
    list_template: str
    items_template: str
    statements_template: str
    crossref_template: str
    page_limit: int
    titles_per_request: int
    ids_per_request: int
    doi_property: str
    record_type: str
    rows: int
    max_attempts: int
    mailto: str


def settings_for(run_config: RunConfig, sources_config: Mapping[str, Any], scope: WikiversityScope) -> Settings:
    """Addresses and limits of the source; the selector of the row must name the configured API."""
    source = sources_config["sources"][SOURCE]
    base = source["base_url"].rstrip("/")
    declared = base + source["endpoints"]["api"]
    if scope.api_url.rstrip("/") != declared:
        raise ValueError(f"row {scope.row_id} declares the API {scope.api_url!r}; "
                         f"config/sources.yaml declares {declared!r}")
    templates = source["query_templates"]
    pagination = source.get("pagination") or {}
    wikidata, crossref = source.get("wikidata"), source.get("crossref")
    if not isinstance(wikidata, Mapping) or not wikidata.get("url_template") or not wikidata.get("doi_property"):
        raise ValueError(f"config/sources.yaml: sources.{SOURCE}.wikidata needs url_template and doi_property")
    if not isinstance(crossref, Mapping) or not crossref.get("url_template"):
        raise ValueError(f"config/sources.yaml: sources.{SOURCE}.crossref needs url_template")
    return Settings(
        list_template=base + templates["review_pages"].strip(),
        items_template=base + templates["item_ids"].strip(),
        statements_template=str(wikidata["url_template"]).strip(),
        crossref_template=str(crossref["url_template"]).strip(),
        page_limit=int(pagination["page_limit"]),
        titles_per_request=max(1, int(pagination["titles_per_request"])),
        ids_per_request=max(1, int(wikidata.get("ids_per_request", 50))),
        doi_property=str(wikidata["doi_property"]),
        record_type=str(crossref.get("record_type", "journal-article")),
        rows=int(crossref.get("rows", 1000)),
        max_attempts=max(1, int(pagination.get("max_walk_attempts", DEFAULT_WALK_ATTEMPTS))),
        mailto=run_config.mailto)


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


def list_url(settings: Settings, scope: WikiversityScope, cursor: str) -> str:
    """Address of one page of the list; ``cursor`` is the continuation of the previous answer as JSON."""
    url = settings.list_template.format(template=quote(scope.review_template, safe=""), limit=settings.page_limit)
    if cursor:
        continuation = json.loads(cursor)
        url += "".join(f"&{quote(str(k), safe='')}={quote(str(v), safe='')}" for k, v in sorted(continuation.items()))
    return url


def items_url(settings: Settings, titles: list[str]) -> str:
    return settings.items_template.format(titles=quote("|".join(titles), safe=""))


def statements_url(settings: Settings, ids: list[str]) -> str:
    return settings.statements_template.format(ids=quote("|".join(ids), safe=""))


def crossref_url(settings: Settings, scope: WikiversityScope, cursor: str) -> str:
    return settings.crossref_template.format(doi_prefix=scope.doi_prefix, record_type=settings.record_type,
                                             rows=settings.rows, cursor=quote(cursor, safe="*"),
                                             mailto=quote(settings.mailto, safe="@"))


def batches(values: list[str], size: int) -> list[list[str]]:
    return [values[i:i + size] for i in range(0, len(values), size)]


# ------------------------------------------------------------------ parsing
def _mapping(payload: object, what: str) -> Mapping[str, Any]:
    if not isinstance(payload, Mapping):
        raise ResponseFormatError(f"{what}: the answer is not an object")
    if "error" in payload:
        error = payload["error"]
        code = error.get("code") if isinstance(error, Mapping) else error
        raise ResponseFormatError(f"{what}: the service answered with the error {code!r}")
    return payload


def parse_list(payload: object) -> tuple[list[str], str]:
    """Titles of one page of the list and the continuation as JSON (``""`` when there is none)."""
    data = _mapping(payload, "list of review pages")
    query = data.get("query")
    entries = query.get("embeddedin") if isinstance(query, Mapping) else None
    if not isinstance(entries, list):
        raise ResponseFormatError("list of review pages: no list of pages in the answer")
    titles = []
    for entry in entries:
        title = entry.get("title") if isinstance(entry, Mapping) else None
        if not isinstance(title, str) or not title.strip():
            raise ResponseFormatError("list of review pages: an entry without a title")
        titles.append(title)
    continuation = data.get("continue")
    if continuation is None:
        return titles, ""
    if not isinstance(continuation, Mapping) or not continuation:
        raise ResponseFormatError("list of review pages: malformed continuation")
    return titles, json.dumps(dict(continuation), ensure_ascii=False, sort_keys=True)


def parse_items(payload: object) -> dict[str, tuple[str, str]]:
    """Requested title -> ``(state, item id)`` of one answer; the state is ``""`` when an item is named.

    Titles are followed through the normalisation and the redirects stated
    by the answer, so the key is the title as it was requested.
    """
    data = _mapping(payload, "item ids")
    if "continue" in data:
        raise ResponseFormatError("item ids: the answer is continued; the batch is too large")
    query = data.get("query")
    pages = query.get("pages") if isinstance(query, Mapping) else None
    if not isinstance(pages, list):
        raise ResponseFormatError("item ids: no list of pages in the answer")
    origin: dict[str, list[str]] = {}
    for kind in ("normalized", "redirects"):
        for pair in query.get(kind) or []:
            if not isinstance(pair, Mapping) or not isinstance(pair.get("from"), str) or not isinstance(pair.get("to"), str):
                raise ResponseFormatError(f"item ids: malformed {kind} entry")
            sources = origin.pop(pair["from"], [pair["from"]])
            origin.setdefault(pair["to"], []).extend(sources)
    out: dict[str, tuple[str, str]] = {}
    for page in pages:
        title = page.get("title") if isinstance(page, Mapping) else None
        if not isinstance(title, str):
            raise ResponseFormatError("item ids: a page without a title")
        props = page.get("pageprops")
        item = props.get("wikibase_item") if isinstance(props, Mapping) else None
        if page.get("missing") or page.get("invalid"):
            value = (PAGE_MISSING, "")
        elif isinstance(item, str) and item.strip():
            value = ("", item.strip())
        else:
            value = (NO_ITEM, "")
        for requested in origin.get(title, [title]):
            out[requested] = value
    return out


def parse_statements(payload: object) -> Mapping[str, Any]:
    data = _mapping(payload, "statements")
    entities = data.get("entities")
    if not isinstance(entities, Mapping):
        raise ResponseFormatError("statements: no entities in the answer")
    return entities


def clean_doi(raw: object) -> str:
    """Normalised lower-case DOI; ``""`` when the value is not a DOI."""
    if not isinstance(raw, str) or not raw.strip():
        return ""
    try:
        return collapse_repeated_slashes(normalise_doi(raw)).lower()
    except IdentifierError:
        return ""


def entity_dois(entity: object, doi_property: str) -> list[tuple[str, str]]:
    """``(normalised DOI, value as stated)`` of the statements of one item that are not deprecated."""
    claims = entity.get("claims") if isinstance(entity, Mapping) else None
    statements = claims.get(doi_property) if isinstance(claims, Mapping) else None
    out: list[tuple[str, str]] = []
    for statement in statements or []:
        if not isinstance(statement, Mapping) or statement.get("rank") == "deprecated":
            continue
        snak = statement.get("mainsnak")
        if not isinstance(snak, Mapping) or snak.get("snaktype") != "value":
            continue
        value = (snak.get("datavalue") or {}).get("value")
        if isinstance(value, str) and value.strip():
            out.append((clean_doi(value) or value.strip().lower(), value))
    return sorted(set(out))


def parse_crossref(payload: object) -> tuple[list[Mapping[str, Any]], int, str]:
    data = _mapping(payload, "Crossref records")
    message = data.get("message")
    items = message.get("items") if isinstance(message, Mapping) else None
    total = message.get("total-results") if isinstance(message, Mapping) else None
    if not isinstance(items, list) or not all(isinstance(i, Mapping) for i in items):
        raise ResponseFormatError("Crossref records: no list of records in the answer")
    if isinstance(total, bool) or not isinstance(total, int) or total < 0:
        raise ResponseFormatError("Crossref records: the answer carries no total-results")
    for item in items:
        if not clean_doi(item.get("DOI")):
            raise ResponseFormatError("Crossref records: a record without a DOI")
    return items, total, str(message.get("next-cursor") or "")


def crossref_date(item: Mapping[str, Any], name: str = "issued") -> str:
    """Date of a Crossref record as deposited: ``YYYY``, ``YYYY-MM`` or ``YYYY-MM-DD``; ``""`` when absent."""
    value = item.get(name)
    parts = (value.get("date-parts") or [[]])[0] if isinstance(value, Mapping) else []
    parts = [p for p in parts if p is not None]
    try:
        numbers = [int(p) for p in parts[:3]]
    except (TypeError, ValueError):
        return ""
    if not numbers or numbers[0] <= 0:
        return ""
    return "-".join([f"{numbers[0]:04d}"] + [f"{n:02d}" for n in numbers[1:]])


def crossref_title(item: Mapping[str, Any]) -> str:
    raw = item.get("title")
    text = " ".join(str(t) for t in raw) if isinstance(raw, list) else (raw if isinstance(raw, str) else "")
    return " ".join(text.split())


def choose_record(candidates: list[tuple[str, str]]) -> tuple[str, str]:
    """Of ``(doi, date)`` pairs: the more precise date, then the earlier date, then the DOI."""
    return sorted(candidates, key=lambda pair: (-len(pair[1]), pair[1], pair[0]))[0]


def _list_parser(state: dict):
    def parse(body: bytes) -> ParsedPage:
        titles, continuation = parse_list(json.loads(body.decode("utf-8")))
        state["pages"] += 1
        if state["pages"] > MAX_LIST_PAGES:
            raise ResponseFormatError(f"the list exceeds {MAX_LIST_PAGES} pages")
        return ParsedPage(len(titles), continuation or None, terminal=not continuation)
    return parse


def _recheck_parser(body: bytes) -> ParsedPage:
    titles, _ = parse_list(json.loads(body.decode("utf-8")))
    return ParsedPage(len(titles), None, terminal=True)


def _batch_parser(state: dict, total: int, count):
    """Parser of a walk over ``total`` batches; the cursor is the number of the batch, from 0."""
    def parse(body: bytes) -> ParsedPage:
        found = count(json.loads(body.decode("utf-8")))
        last = state["batch"] + 1 >= total
        return ParsedPage(found, None if last else str(state["batch"] + 1), terminal=last)
    return parse


def _crossref_parser(state: dict):
    def parse(body: bytes) -> ParsedPage:
        items, total, cursor = parse_crossref(json.loads(body.decode("utf-8")))
        state["pages"] += 1
        state["items"] += len(items)
        if state["pages"] > MAX_CROSSREF_PAGES:
            raise ResponseFormatError(f"the Crossref records exceed {MAX_CROSSREF_PAGES} pages")
        done = not items or state["items"] >= total or not cursor
        return ParsedPage(len(items), None if done else cursor, total_results=total, terminal=done)
    return parse


# ------------------------------------------------------------------- checks
def listed_pages(store: RawStore, walk: WalkRecord) -> list[tuple[Any, list[str]]]:
    return [(page, parse_list(store.read_response_json(page.response_path))[0]) for page in walk.pages]


def list_check(store: RawStore, walk: WalkRecord, recheck: WalkRecord,
               scope: WikiversityScope) -> tuple[dict[str, Any], list[tuple[str, Any]]]:
    """Checks of the list and the works it names, as ``(article page, page entry of the list)``."""
    pages = listed_pages(store, walk)
    titles = [t for _, page in pages for t in page]
    duplicates = sorted(t for t, n in Counter(titles).items() if n > 1)
    first = pages[0][1] if pages else []
    again = [t for _, page in listed_pages(store, recheck) for t in page]
    works: list[tuple[str, Any]] = []
    excluded, foreign = 0, []
    for entry, page in pages:
        for title in page:
            try:
                work = scope.work_page(title)
            except SelectorError:
                foreign.append(title)
                continue
            if work is None:
                excluded += 1
            else:
                works.append((work, entry))
    failures = []
    if first != again:
        failures.append("first page of the list changed during the walk")
    if duplicates:
        failures.append(f"{len(duplicates)} page(s) occur twice in the list")
    if foreign:
        failures.append(f"{len(foreign)} listed page(s) outside the selector of row {scope.row_id}")
    if not works and not foreign:
        failures.append("the list names no work of the row")
    check = {
        "passed": not failures, "failures": failures,
        "listed_pages": len(titles), "list_pages": len(pages), "works": len(works), "excluded_pages": excluded,
        "first_page_unchanged": first == again,
        "first_page_sha256": walk.pages[0].sha256 if walk.pages else None,
        "recheck_walk_id": recheck.walk_id,
        "recheck_sha256": recheck.pages[0].sha256 if recheck.pages else None,
        "recheck_accepted_at_utc": recheck.pages[0].accepted_at_utc if recheck.pages else None,
        "duplicate_pages": len(duplicates), "duplicate_page_examples": duplicates[:10],
        "foreign_pages": len(foreign), "foreign_page_examples": foreign[:10],
    }
    return check, works


def item_requests(works: list[tuple[str, Any]], settings: Settings) -> list[list[str]]:
    return batches(sorted({work for work, _ in works}), settings.titles_per_request)


def read_items(store: RawStore, walk: WalkRecord) -> dict[str, tuple[str, str]]:
    found: dict[str, tuple[str, str]] = {}
    for page in walk.pages:
        found.update(parse_items(store.read_response_json(page.response_path)))
    return found


def statement_requests(items: Mapping[str, tuple[str, str]], works: list[tuple[str, Any]],
                       settings: Settings) -> list[list[str]]:
    ids = {items[work][1] for work, _ in works if work in items and items[work][1]}
    return batches(sorted(ids, key=lambda i: (len(i), i)), settings.ids_per_request)


def read_statements(store: RawStore, walk: WalkRecord | None) -> dict[str, Any]:
    found: dict[str, Any] = {}
    for page in (walk.pages if walk is not None else []):
        found.update(parse_statements(store.read_response_json(page.response_path)))
    return found


def read_crossref(store: RawStore, walk: WalkRecord) -> tuple[list[tuple[str, Mapping[str, Any], Any]], int | None]:
    """Records as ``(doi, record, page entry)`` in walk order, and the total stated by the first page."""
    records, stated = [], None
    for page in walk.pages:
        items, total, _ = parse_crossref(store.read_response_json(page.response_path))
        stated = total if stated is None else stated
        records.extend((clean_doi(item.get("DOI")), item, page) for item in items)
    return records, stated


def assemble(store: RawStore, scope: WikiversityScope, settings: Settings, walk: WalkRecord, check: dict[str, Any],
             works: list[tuple[str, Any]], items_walk: WalkRecord, statements_walk: WalkRecord | None,
             crossref_walk: WalkRecord) -> list[dict[str, Any]]:
    """Complete ``check`` with the checks of the three later scopes and return one line per work."""
    items = read_items(store, items_walk)
    entities = read_statements(store, statements_walk)
    records, stated = read_crossref(store, crossref_walk)
    by_doi: dict[str, tuple[Mapping[str, Any], Any]] = {}
    for doi, item, page in records:
        by_doi.setdefault(doi, (item, page))
    repeated = sorted(d for d, n in Counter(d for d, _, _ in records).items() if n > 1)
    unread_items = sorted(work for work, _ in works if work not in items)
    needed = sorted({items[work][1] for work, _ in works if work in items and items[work][1]})
    unread_entities = [i for i in needed if i not in entities]
    failures = check["failures"]
    if unread_items:
        failures.append(f"item id not read for {len(unread_items)} work(s)")
    if unread_entities:
        failures.append(f"statements not read for {len(unread_entities)} item(s)")
    if stated is None or len(records) != stated:
        failures.append(f"{len(records)} Crossref record(s) read, Crossref states {stated}")
    if repeated:
        failures.append(f"{len(repeated)} DOI(s) occur twice among the Crossref records")

    rows: list[dict[str, Any]] = []
    named: set[str] = set()
    outside = 0
    for work, entry in works:
        state, item_id = items.get(work, ("", ""))
        stated_dois = entity_dois(entities.get(item_id), settings.doi_property) if item_id else []
        entity = entities.get(item_id) if item_id else None
        if not state and item_id and isinstance(entity, Mapping) and "missing" in entity:
            state = ITEM_MISSING
        own = [(doi, raw) for doi, raw in stated_dois if scope.doi_matches(doi)]
        outside += len(stated_dois) - len(own)
        named.update(doi for doi, _ in own)
        doi, original, issued, title, retrieved = "", "", "", "", entry.accepted_at_utc
        if not state:
            held = [(d, crossref_date(by_doi[d][0])) for d, _ in own if d in by_doi]
            if not own:
                state = NO_DOI
            elif not held:
                state = NO_RECORD
            else:
                doi, issued = choose_record(held)
                original = next(raw for d, raw in own if d == doi)
                record, page = by_doi[doi]
                title, retrieved = crossref_title(record), page.accepted_at_utc
                state = MATCHED if issued else NO_DATE
        rows.append({
            "page_title": work, "journal": work.split("/", 1)[0], "item_id": item_id,
            "dois": "; ".join(d for d, _ in stated_dois), "doi": doi, "doi_original": original,
            "doi_flag": identifier_flag(original) if original else "", "title": title, "state": state,
            "issued": issued, "retrieved_at_utc": retrieved, "platform_id": scope.row_id,
            "walk_id": walk.walk_id, "page": entry.page, "accepted_attempt": entry.accepted_attempt,
        })
    shared = {d for d, n in Counter(r["doi"] for r in rows if r["state"] == MATCHED).items() if n > 1}
    for row in rows:
        if row["state"] == MATCHED and row["doi"] in shared:
            row["state"] = DOI_SHARED
    states = Counter(r["state"] for r in rows)
    precision = Counter({10: "day", 7: "month", 4: "year"}.get(len(r["issued"]), "other")
                        for r in rows if r["state"] == MATCHED)
    check.update(
        passed=not failures,
        items_walk_id=items_walk.walk_id, statements_walk_id=statements_walk.walk_id if statements_walk else None,
        crossref_walk_id=crossref_walk.walk_id,
        works_without_item_id_read=len(unread_items), items_without_statements_read=len(unread_entities),
        crossref_records=len(records), crossref_total_results=stated,
        crossref_repeated_dois=len(repeated),
        crossref_records_not_named=sum(1 for d in by_doi if d not in named),
        states=dict(sorted(states.items())),
        works_matched=states.get(MATCHED, 0), works_not_matched=len(rows) - states.get(MATCHED, 0),
        works_with_several_dois=sum(1 for r in rows if "; " in r["dois"]),
        stated_dois_outside_selector=outside,
        issued_precision=dict(sorted(precision.items())))
    return rows


def _entry(walk: WalkRecord | None, status: str, reason: str, **more) -> dict[str, Any]:
    """Scope entry of the run manifest: the walk this stage relies on, not the latest complete one."""
    chosen = walk if (walk is not None and status == "complete") else None
    return {"extraction_status": status, "selected_walk_id": chosen.walk_id if chosen else None,
            "selection_reason": reason, "completed_at": chosen.ended_at_utc if chosen else None,
            "pages": len(chosen.pages) if chosen else None, "items": chosen.items_total if chosen else None,
            "completion": chosen.completion if chosen else None,
            "anomalies": chosen.anomalies if chosen else [], **more}


def run(run_config: RunConfig, sources_config: Mapping[str, Any], platforms: list[Mapping[str, Any]], logger,
        *, raw_root=None, manifest_root: Path | None = None, interim_root=None, transport=None, sleeper=None,
        force_new_walk: bool = False) -> list[WikiversityOutcome]:
    scopes = wikiversity_scopes(platforms)
    if not scopes:
        if logger is not None:
            logger.event("stage_without_scope", source=SOURCE)
        return []
    store = RawStore(raw_root)
    manifest_root = Path(manifest_root) if manifest_root else DEFAULT_MANIFEST_ROOT
    interim = resolve_interim_root(interim_root)
    client = build_client(run_config, sources_config, transport=transport, sleeper=sleeper, logger=logger)
    manifest_path = run_manifest_path(manifest_root, run_config.run_id)
    manifest_kwargs = dict(run_id=run_config.run_id, cutoff=run_config.analysis_cutoff_date.isoformat(),
                           policy=run_config.selected_walk_policy, source=SOURCE)

    def walks_of(scope_name: str) -> list[WalkRecord]:
        return list_walks(manifest_root, run_config.run_id, SOURCE, scope_name)

    def walk_scope(scope_name: str, build_url, parse_page, initial: str, force: bool) -> WalkRecord | None:
        walker = CursorWalker(client=client, store=store, manifest_root=manifest_root, run_id=run_config.run_id,
                              source=SOURCE, scope=scope_name, logger=logger)
        try:
            return walker.run(build_url=build_url, parse_page=parse_page, initial_cursor=initial,
                              force_new_walk=force)
        except ResponseFormatError as exc:
            # the walk is already closed as failed in its manifest
            if logger is not None:
                logger.event("response_format_error", source=SOURCE, scope=scope_name, error=str(exc))
            walks = walks_of(scope_name)
            return walks[-1] if walks else None

    def later_scope(scope_name: str, build_url, make_parser, initial: str, force: bool,
                    after: WalkRecord) -> WalkRecord | None:
        """A scope that depends on ``after``: a reused walk must have been made after it."""
        record = walk_scope(scope_name, build_url, make_parser(), initial, force)
        if record is not None and record.is_complete and not force and record.started_at_utc < after.ended_at_utc:
            record = walk_scope(scope_name, build_url, make_parser(), initial, True)
        return record

    outcomes: list[WikiversityOutcome] = []
    foreign_error: ForeignPageError | None = None
    for scope in scopes:
        settings = settings_for(run_config, sources_config, scope)   # configuration checks before any request
        outcome = WikiversityOutcome(scope=scope, walk=None)
        rows: list[dict[str, Any]] = []
        for attempt in range(1, settings.max_attempts + 1):
            outcome.attempts = attempt
            force = force_new_walk or attempt > 1
            known = {w.walk_id for w in walks_of(scope.scope_id)}
            list_state = {"pages": 0}

            def main_url(cursor: str, sc=scope, st=list_state) -> str:
                if not cursor:
                    st["pages"] = 0
                return list_url(settings, sc, cursor)

            outcome.walk = walk_scope(scope.scope_id, main_url, _list_parser(list_state), "", force)
            outcome.recheck = outcome.items = outcome.statements = outcome.crossref = None
            outcome.check, rows = {}, []
            if outcome.walk is None or not outcome.walk.is_complete:
                outcome.reason = f"{scope.scope_id}: {outcome.walk.state if outcome.walk else 'no walk'}"
                break
            fresh = force or outcome.walk.walk_id not in known

            def recheck_url(cursor: str, sc=scope) -> str:
                return list_url(settings, sc, "")

            outcome.recheck = later_scope(scope.recheck_scope_id, recheck_url, lambda: _recheck_parser, "", fresh,
                                          outcome.walk)
            if outcome.recheck is None or not outcome.recheck.is_complete:
                outcome.reason = (f"{scope.recheck_scope_id}: "
                                  f"{outcome.recheck.state if outcome.recheck else 'no walk'}")
                break
            outcome.check, works = list_check(store, outcome.walk, outcome.recheck, scope)
            if not outcome.check["passed"]:
                outcome.reason = "; ".join(outcome.check["failures"])
                if logger is not None:
                    logger.event("wikiversity_check", source=SOURCE, scope=scope.scope_id, attempt=attempt,
                                 walk_id=outcome.walk.walk_id, passed=False, failures=outcome.check["failures"])
                if outcome.check["foreign_pages"]:
                    break
                continue

            title_batches = item_requests(works, settings)
            batch_state = {"batch": 0}

            def titles_url(cursor: str, st=batch_state, groups=title_batches) -> str:
                st["batch"] = int(cursor)
                return items_url(settings, groups[st["batch"]])

            outcome.items = later_scope(
                WIKIVERSITY_ITEMS_SCOPE_ID, titles_url,
                lambda st=batch_state, n=len(title_batches): _batch_parser(st, n, lambda p: len(parse_items(p))),
                "0", fresh, outcome.walk)
            if outcome.items is None or not outcome.items.is_complete:
                outcome.reason = f"{WIKIVERSITY_ITEMS_SCOPE_ID}: {outcome.items.state if outcome.items else 'no walk'}"
                break
            id_batches = statement_requests(read_items(store, outcome.items), works, settings)
            if id_batches:
                id_state = {"batch": 0}

                def ids_url(cursor: str, st=id_state, groups=id_batches) -> str:
                    st["batch"] = int(cursor)
                    return statements_url(settings, groups[st["batch"]])

                outcome.statements = later_scope(
                    WIKIVERSITY_STATEMENTS_SCOPE_ID, ids_url,
                    lambda st=id_state, n=len(id_batches): _batch_parser(st, n, lambda p: len(parse_statements(p))),
                    "0", fresh, outcome.items)
                if outcome.statements is None or not outcome.statements.is_complete:
                    outcome.reason = (f"{WIKIVERSITY_STATEMENTS_SCOPE_ID}: "
                                      f"{outcome.statements.state if outcome.statements else 'no walk'}")
                    break
            record_state = {"pages": 0, "items": 0}

            def records_url(cursor: str, sc=scope, st=record_state) -> str:
                if cursor == "*":
                    st["pages"], st["items"] = 0, 0
                return crossref_url(settings, sc, cursor)

            outcome.crossref = later_scope(WIKIVERSITY_CROSSREF_SCOPE_ID, records_url,
                                           lambda st=record_state: _crossref_parser(st), "*", fresh, outcome.walk)
            if outcome.crossref is None or not outcome.crossref.is_complete:
                outcome.reason = (f"{WIKIVERSITY_CROSSREF_SCOPE_ID}: "
                                  f"{outcome.crossref.state if outcome.crossref else 'no walk'}")
                break
            rows = assemble(store, scope, settings, outcome.walk, outcome.check, works, outcome.items,
                            outcome.statements, outcome.crossref)
            if logger is not None:
                logger.event("wikiversity_check", source=SOURCE, scope=scope.scope_id, attempt=attempt,
                             walk_id=outcome.walk.walk_id, passed=outcome.check["passed"],
                             failures=outcome.check["failures"], works=outcome.check["works"],
                             states=outcome.check["states"])
            outcome.reason = "; ".join(outcome.check["failures"])
            if outcome.check["passed"]:
                break
        passed = bool(outcome.check.get("passed"))
        without_items = passed and outcome.statements is None
        complete = passed and all(w is not None and w.is_complete for w in
                                  (outcome.walk, outcome.recheck, outcome.items, outcome.crossref)) and (
            without_items or (outcome.statements is not None and outcome.statements.is_complete))
        status = "complete" if complete else (
            "failed" if (outcome.walk is not None and outcome.walk.state == "failed") else "incomplete")
        reason = (f"checks passed on attempt {outcome.attempts}" if complete else f"not usable: {outcome.reason}")
        update_run_manifest_scope(
            manifest_path, scope=scope.scope_id, walks=walks_of(scope.scope_id), **manifest_kwargs,
            extra=_entry(outcome.walk, status, reason, wikiversity_check=outcome.check,
                         walk_attempts=outcome.attempts))
        for name, record, role, done in (
                (scope.recheck_scope_id, outcome.recheck, "stability_probe", "first page read again after the walk"),
                (WIKIVERSITY_ITEMS_SCOPE_ID, outcome.items, "item_ids", "item ids read after the list"),
                (WIKIVERSITY_STATEMENTS_SCOPE_ID, outcome.statements, "statements", "statements read after the item ids"),
                (WIKIVERSITY_CROSSREF_SCOPE_ID, outcome.crossref, "date_records", "records read after the list")):
            if record is None:
                continue
            good = record.is_complete
            update_run_manifest_scope(
                manifest_path, scope=name, walks=walks_of(name), **manifest_kwargs,
                extra=_entry(record, "complete" if good else "incomplete", done if good else "no complete walk",
                             role=role))
        if complete:
            outcome.rows_written = write_csv(interim / f"wikiversity_works__{scope.row_id}.csv",
                                             WIKIVERSITY_WORK_COLUMNS, rows)
            if logger is not None:
                logger.event("scope_flattened", source=SOURCE, scope=scope.scope_id, rows=outcome.rows_written,
                             works_not_matched=outcome.check["works_not_matched"], states=outcome.check["states"])
        else:
            if logger is not None:
                logger.event("scope_blocked", source=SOURCE, scope=scope.scope_id, reason=outcome.reason,
                             blocked_rows=[scope.row_id])
            if outcome.check.get("foreign_pages"):
                foreign_error = ForeignPageError(
                    f"{scope.scope_id}: {outcome.check['foreign_pages']} listed page(s) do not match the selector "
                    f"of row {scope.row_id}, e.g. {outcome.check['foreign_page_examples'][:3]}")
        outcome.check["complete"] = complete
        outcomes.append(outcome)
    if foreign_error is not None:
        raise foreign_error
    incomplete = [o for o in outcomes if not o.complete]
    if incomplete:
        detail = "; ".join(f"{o.scope.scope_id}: {o.reason} (blocks {o.scope.row_id})" for o in incomplete)
        raise ExtractionIncomplete(f"{len(incomplete)} Wikiversity scope(s) not complete — {detail}")
    return outcomes
