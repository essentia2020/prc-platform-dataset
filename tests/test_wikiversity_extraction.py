"""Offline run of the Wikiversity stage: completeness checks, reuse, states, failures.

The fixtures are the answers read on 2026-11-24 (list of review pages, kept
whole) and 2026-11-28 (item ids, statements, Crossref records).  The item
ids of the three answers are joined in one file; the statements are reduced
to the DOI property and the Crossref records to the fields the stage reads.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.common.interim import read_csv
from src.common.manifest import load_run_manifest, run_manifest_path
from src.extract import wikiversity_reviewed
from src.extract.crossref_common import ExtractionIncomplete
from tests.offline import FixtureTransport, crossref_page, run_context

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "wikiversity"
INTERIM = "wikiversity_works__wikijournal.csv"
LIST = "list=embeddedin"
KIVU = "WikiJournal of Medicine/The Kivu Ebola Epidemic"
HILDA = "WikiJournal of Humanities/Hilda Rix Nicholas"


def _fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def _body(payload: dict):
    return 200, {}, json.dumps(payload).encode()


def _list(entries: list[dict], continuation: dict | None = None):
    payload = {"batchcomplete": True, "query": {"embeddedin": entries}}
    if continuation:
        payload["continue"] = continuation
    return _body(payload)


def _entries() -> list[dict]:
    return _fixture("review_pages.json")["query"]["embeddedin"]


def _records(drop: str | None = None, total: int | None = None):
    payload = _fixture("crossref_journal_articles.json")
    items = [i for i in payload["items"] if i["DOI"].lower() != drop]
    return _body({"status": "ok", "message": {"items": items, "next-cursor": "CURSOR-WJ-2",
                                              "total-results": len(items) if total is None else total}})


def _run(tmp_path, transport=None, counted=True, block_changes=None):
    run_config, sources, platforms, logger, roots = run_context(tmp_path)
    rows = [dict(r) for r in platforms]
    for row in rows:
        if row["row_id"] == "wikijournal":
            block = dict(row["extraction_selector"]["wikiversity"], **(block_changes or {}))
            if counted:
                row["data_source"] = "wikiversity"
                row["extraction_selector"] = {"wikiversity": block}
            else:
                row["data_source"] = "none"
                row["extraction_selector"] = {"none": {"reason": "not counted in this test"}}
    transport = transport or FixtureTransport()
    outcomes = wikiversity_reviewed.run(run_config, sources, rows, logger, transport=transport,
                                        sleeper=lambda s: None, **roots)
    return outcomes, roots, transport, run_config


def _scope_entry(roots, run_config, scope):
    manifest = load_run_manifest(run_manifest_path(roots["manifest_root"], run_config.run_id))
    return manifest["scopes"][f"wikiversity/{scope}"]


def _work(rows, title):
    return next(r for r in rows if r["page_title"] == title)


def test_no_request_while_no_row_is_counted_from_wikiversity(tmp_path: Path):
    outcomes, _, transport, _ = _run(tmp_path, counted=False)
    assert outcomes == [] and transport.requests == []


def test_complete_collection_reads_the_five_scopes(tmp_path: Path):
    outcomes, roots, transport, run_config = _run(tmp_path)
    assert [o.complete for o in outcomes] == [True] and outcomes[0].attempts == 1
    hosts = [r["url"].split("/")[2] for r in transport.requests]
    assert hosts == ["en.wikiversity.org"] * 8 + ["www.wikidata.org"] * 3 + ["api.crossref.org"]
    assert transport.requests[0]["url"] == transport.requests[1]["url"] and LIST in transport.requests[0]["url"]
    assert "eititle=Template%3AReview" in transport.requests[0]["url"]
    assert all("prop=pageprops" in r["url"] and len(r["url"]) < 4000 for r in transport.requests[2:8])
    assert transport.requests[11]["url"].startswith(
        "https://api.crossref.org/works?filter=prefix:10.15347,type:journal-article&rows=1000&cursor=*&mailto=")
    rows = read_csv(roots["interim_root"] / INTERIM)
    assert len(rows) == 108 and len({r["doi"] for r in rows}) == 108 and len({r["page_title"] for r in rows}) == 108
    assert {r["state"] for r in rows} == {"matched"} and {r["platform_id"] for r in rows} == {"wikijournal"}
    assert {r["journal"] for r in rows} == {"WikiJournal of Medicine", "WikiJournal of Science",
                                            "WikiJournal of Humanities"}
    assert rows[0]["doi"] == "10.15347/wjm/2014.001" and rows[0]["doi_original"] == "10.15347/WJM/2014.001"
    assert rows[0]["issued"] == "2014" and rows[0]["item_id"] == "Q44275619"
    pentagram = _work(rows, "WikiJournal of Science/Pentagram map")
    assert pentagram["issued"] == "2026-11-18"
    check = outcomes[0].check
    assert check["listed_pages"] == 138 and check["works"] == 108 and check["excluded_pages"] == 30
    assert check["first_page_unchanged"] and check["duplicate_pages"] == 0 and check["foreign_pages"] == 0
    assert check["states"] == {"matched": 108} and check["works_not_matched"] == 0
    assert check["crossref_records"] == 120 and check["crossref_total_results"] == 120
    assert check["crossref_records_not_named"] == 10 and check["works_with_several_dois"] == 2
    assert check["issued_precision"] == {"day": 29, "year": 79}
    entry = _scope_entry(roots, run_config, "review_pages__all")
    assert entry["extraction_status"] == "complete" and entry["items"] == 138 and entry["pages"] == 1
    assert entry["completion"]["rule"] == "wikiversity_continuation_exhausted"
    assert entry["selected_walk_id"] == outcomes[0].walk.walk_id and entry["wikiversity_check"]["passed"]
    roles = {scope: _scope_entry(roots, run_config, scope)["role"] for scope in (
        "review_pages__first_page_recheck", "item_ids__by_page", "statements__by_item", "crossref__journal_articles")}
    assert roles == {"review_pages__first_page_recheck": "stability_probe", "item_ids__by_page": "item_ids",
                     "statements__by_item": "statements", "crossref__journal_articles": "date_records"}
    assert _scope_entry(roots, run_config, "item_ids__by_page")["pages"] == 6
    assert _scope_entry(roots, run_config, "statements__by_item")["pages"] == 3


def test_of_several_dois_the_record_with_the_more_precise_date_is_taken(tmp_path: Path):
    _, roots, _, _ = _run(tmp_path)
    rows = read_csv(roots["interim_root"] / INTERIM)
    kivu, hilda = _work(rows, KIVU), _work(rows, HILDA)
    assert (kivu["doi"], kivu["issued"]) == ("10.15347/wjm/2021.005", "2022-04-13")
    assert kivu["dois"] == "10.15347/wjm/2021.005; 10.15347/wjm/2022.001"
    assert (hilda["doi"], hilda["issued"]) == ("10.15347/wjh/2019.004", "2019-11-27")


@pytest.mark.parametrize("candidates, chosen", [
    ([("10.1/b", "2022"), ("10.1/a", "2022-04-13")], ("10.1/a", "2022-04-13")),
    ([("10.1/b", "2021-03-01"), ("10.1/a", "2022-04-13")], ("10.1/b", "2021-03-01")),
    ([("10.1/b", "2022"), ("10.1/a", "2022")], ("10.1/a", "2022")),
    ([("10.1/b", "2022-04"), ("10.1/a", "2021")], ("10.1/b", "2022-04")),
    ([("10.1/b", ""), ("10.1/a", "2021")], ("10.1/a", "2021")),
])
def test_choose_record(candidates, chosen):
    assert wikiversity_reviewed.choose_record(candidates) == chosen


def test_second_invocation_reuses_the_checked_walks(tmp_path: Path):
    _run(tmp_path)
    outcomes, roots, transport, _ = _run(tmp_path)
    assert transport.requests == [] and outcomes[0].complete
    assert len(read_csv(roots["interim_root"] / INTERIM)) == 108


def test_continuation_of_the_list_is_followed(tmp_path: Path):
    entries = _entries()
    first, second = _list(entries[:70], {"eicontinue": "1|290001", "continue": "-||"}), _list(entries[70:])
    transport = FixtureTransport(scripted={LIST: [first, second, first]})
    outcomes, roots, transport, run_config = _run(tmp_path, transport)
    assert outcomes[0].complete and outcomes[0].check["listed_pages"] == 138 and outcomes[0].check["list_pages"] == 2
    assert "&continue=-%7C%7C&eicontinue=1%7C290001" in transport.requests[1]["url"]
    assert "eicontinue" not in transport.requests[2]["url"]
    assert _scope_entry(roots, run_config, "review_pages__all")["pages"] == 2
    assert len(read_csv(roots["interim_root"] / INTERIM)) == 108


def test_first_page_changed_during_the_walk_starts_a_new_collection(tmp_path: Path):
    newer = [{"pageid": 1, "ns": 1, "title": "Talk:WikiJournal of Science/A new article"}] + _entries()
    transport = FixtureTransport(scripted={LIST: [_list(_entries()), _list(newer)]})
    outcomes, roots, transport, run_config = _run(tmp_path, transport)
    assert outcomes[0].complete and outcomes[0].attempts == 2 and len(transport.requests) == 14
    entry = _scope_entry(roots, run_config, "review_pages__all")
    assert len(entry["walk_ids"]) == 2 and entry["selected_walk_id"] == outcomes[0].walk.walk_id
    assert entry["walk_attempts"] == 2


def test_first_page_that_keeps_changing_blocks_the_row(tmp_path: Path):
    newer = [{"pageid": 1, "ns": 1, "title": "Talk:WikiJournal of Science/A new article"}] + _entries()
    transport = FixtureTransport(scripted={LIST: [_list(_entries()), _list(newer)] * 3})
    with pytest.raises(ExtractionIncomplete) as excinfo:
        _run(tmp_path, transport)
    assert "first page of the list changed during the walk (blocks wikijournal)" in str(excinfo.value)
    assert not (tmp_path / "interim" / INTERIM).exists()
    manifest = load_run_manifest(run_manifest_path(tmp_path / "manifests", "run_test_01"))
    entry = manifest["scopes"]["wikiversity/review_pages__all"]
    assert entry["extraction_status"] == "incomplete" and entry["selected_walk_id"] is None
    assert len(entry["walk_ids"]) == 3 and set(entry["walk_states"].values()) == {"complete"}


def test_repeated_page_blocks_the_row(tmp_path: Path):
    repeated = _entries() + _entries()[:1]
    transport = FixtureTransport(scripted={LIST: [_list(repeated)] * 6})
    with pytest.raises(ExtractionIncomplete, match="1 page\\(s\\) occur twice in the list"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / INTERIM).exists()


def test_page_under_a_prefix_the_row_does_not_name_stops_the_stage(tmp_path: Path):
    foreign = _entries() + [{"pageid": 2, "ns": 1, "title": "Talk:WikiJournal of Psychology/First article"}]
    transport = FixtureTransport(scripted={LIST: [_list(foreign)] * 2})
    with pytest.raises(wikiversity_reviewed.ForeignPageError, match="WikiJournal of Psychology/First article"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / INTERIM).exists()
    assert len(transport.requests) == 2   # the list and its recheck; a foreign page is not retried


def test_work_without_an_item_is_written_and_not_counted(tmp_path: Path):
    pages = _fixture("item_ids.json")["pages"]
    title = "WikiJournal of Science/Pentagram map"
    bare = [{k: v for k, v in p.items() if k != "pageprops"} if p["title"] == title else p for p in pages]

    class Transport(FixtureTransport):
        def __call__(self, url, headers, timeout):
            status, response_headers, body = super().__call__(url, headers, timeout)
            if "prop=pageprops" in url:
                known = {p["title"]: p for p in bare}
                answer = json.loads(body)
                answer["query"]["pages"] = [known[p["title"]] for p in answer["query"]["pages"]]
                body = json.dumps(answer).encode()
            return status, response_headers, body

    outcomes, roots, _, _ = _run(tmp_path, Transport())
    rows = read_csv(roots["interim_root"] / INTERIM)
    work = _work(rows, title)
    assert (work["state"], work["item_id"], work["doi"], work["issued"]) == ("no_item", "", "", "")
    assert outcomes[0].complete and outcomes[0].check["states"] == {"matched": 107, "no_item": 1}
    assert outcomes[0].check["works_not_matched"] == 1 and len(rows) == 108


def test_work_without_a_crossref_record_is_written_and_not_counted(tmp_path: Path):
    transport = FixtureTransport(scripted={"prefix:10.15347": [_records(drop="10.15347/wjs/2026.003")]})
    outcomes, roots, _, _ = _run(tmp_path, transport)
    rows = read_csv(roots["interim_root"] / INTERIM)
    missing = [r for r in rows if r["state"] != "matched"]
    assert outcomes[0].complete and outcomes[0].check["states"] == {"matched": 107, "no_record": 1}
    assert [(r["state"], r["dois"], r["doi"]) for r in missing] == [("no_record", "10.15347/wjs/2026.003", "")]


def test_one_of_two_dois_without_a_record_leaves_the_other(tmp_path: Path):
    transport = FixtureTransport(scripted={"prefix:10.15347": [_records(drop="10.15347/wjm/2021.005")]})
    outcomes, roots, _, _ = _run(tmp_path, transport)
    kivu = _work(read_csv(roots["interim_root"] / INTERIM), KIVU)
    assert outcomes[0].complete and (kivu["state"], kivu["doi"], kivu["issued"]) == (
        "matched", "10.15347/wjm/2022.001", "2022")


def test_fewer_crossref_records_than_stated_block_the_row(tmp_path: Path):
    short = _records(drop="10.15347/wjs/2026.003", total=120)
    end = _body({"status": "ok", "message": {"items": [], "next-cursor": None, "total-results": 120}})
    transport = FixtureTransport(scripted={"prefix:10.15347": [short, end] * 3})
    with pytest.raises(ExtractionIncomplete, match="119 Crossref record\\(s\\) read, Crossref states 120"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / INTERIM).exists()
    manifest = load_run_manifest(run_manifest_path(tmp_path / "manifests", "run_test_01"))
    entry = manifest["scopes"]["wikiversity/review_pages__all"]
    assert entry["extraction_status"] == "incomplete" and entry["walk_attempts"] == 3


def test_answer_with_an_error_fails_the_walk(tmp_path: Path):
    transport = FixtureTransport(scripted={"wbgetentities": [_body({"error": {"code": "no-such-entity"}})]})
    with pytest.raises(ExtractionIncomplete, match="statements__by_item: failed \\(blocks wikijournal\\)"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / INTERIM).exists()


def test_http_failure_blocks_the_row(tmp_path: Path):
    transport = FixtureTransport(scripted={"prop=pageprops": [crossref_page(503)] * 5})
    with pytest.raises(ExtractionIncomplete, match="item_ids__by_page: failed \\(blocks wikijournal\\)"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / INTERIM).exists()


def test_selector_must_name_the_configured_api(tmp_path: Path):
    with pytest.raises(ValueError, match="config/sources.yaml declares"):
        _run(tmp_path, block_changes={"api_url": "https://example.org/w/api.php"})


def test_titles_are_followed_through_normalisation_and_redirects():
    answer = {"query": {"normalized": [{"from": "a_b", "to": "A b"}], "redirects": [{"from": "A b", "to": "C"}],
                        "pages": [{"title": "C", "pageprops": {"wikibase_item": "Q1"}},
                                  {"title": "D", "missing": True}, {"title": "E"}]}}
    assert wikiversity_reviewed.parse_items(answer) == {"a_b": ("", "Q1"), "D": ("page_missing", ""),
                                                        "E": ("no_item", "")}


def test_deprecated_statements_and_values_that_are_no_doi(tmp_path: Path):
    def claim(value, rank="normal", kind="value"):
        return {"mainsnak": {"snaktype": kind, "datavalue": {"value": value}}, "rank": rank}
    entity = {"claims": {"P356": [claim("10.15347/WJM/2020.001"), claim("10.15347/wjm/2019.009", "deprecated"),
                                  claim("", kind="novalue")]}}
    assert wikiversity_reviewed.entity_dois(entity, "P356") == [("10.15347/wjm/2020.001", "10.15347/WJM/2020.001")]
    assert wikiversity_reviewed.entity_dois({"id": "Q1", "missing": ""}, "P356") == []


@pytest.mark.parametrize("parts, date", [([[2022, 4, 13]], "2022-04-13"), ([[2022, 4]], "2022-04"), ([[2022]], "2022"),
                                         ([[None]], ""), ([[]], ""), (None, "")])
def test_crossref_date_keeps_the_precision_of_the_record(parts, date):
    item = {"issued": {"date-parts": parts}} if parts is not None else {}
    assert wikiversity_reviewed.crossref_date(item) == date
