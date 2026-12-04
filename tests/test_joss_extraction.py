"""Offline run of the catalogue stage: completeness checks, reuse, failures.

The two fixture pages are pages 190 and 191 of the catalogue as read on
2026-11-24 (the two oldest pages), renumbered 1 and 2 and reduced to the
four fields the stage reads.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.common.interim import read_csv
from src.common.manifest import load_run_manifest, run_manifest_path
from src.extract import joss_catalogue
from src.extract.crossref_common import ExtractionIncomplete
from tests.offline import FixtureTransport, crossref_page, run_context

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "joss"
BLOCK = {"catalogue_url": "https://joss.theoj.org/papers/published.json",
         "doi_regex": r"^10\.21105/joss\.\d{5}$"}
PAGE = "https://joss.theoj.org/papers/published.json?page="


def _page(number: int) -> list[dict]:
    return json.loads((FIXTURES / f"published__page{number}.json").read_text(encoding="utf-8"))


def _body(records: list[dict]):
    return 200, {}, json.dumps(records).encode()


def _run(tmp_path, transport=None, counted=True, block=None):
    run_config, sources, platforms, logger, roots = run_context(tmp_path)
    rows = [dict(r) for r in platforms]
    for row in rows:
        if row["row_id"] == "joss":
            if counted:
                row["data_source"] = "joss_catalogue"
                row["extraction_selector"] = {"joss_catalogue": dict(block or BLOCK)}
            else:
                row["data_source"] = "none"
                row["extraction_selector"] = {"none": {"reason": "not counted in this test"}}
    transport = transport or FixtureTransport()
    outcomes = joss_catalogue.run(run_config, sources, rows, logger, transport=transport,
                                  sleeper=lambda s: None, **roots)
    return outcomes, roots, transport, run_config


def _scope_entry(roots, run_config, scope):
    manifest = load_run_manifest(run_manifest_path(roots["manifest_root"], run_config.run_id))
    return manifest["scopes"][f"joss_catalogue/{scope}"]


def test_no_request_while_no_row_is_counted_from_the_catalogue(tmp_path: Path):
    outcomes, _, transport, _ = _run(tmp_path, counted=False)
    assert outcomes == [] and transport.requests == []


def test_complete_walk_reads_to_two_empty_pages_and_rechecks_the_first(tmp_path: Path):
    outcomes, roots, transport, run_config = _run(tmp_path)
    assert [o.complete for o in outcomes] == [True] and outcomes[0].attempts == 1
    assert [r["url"] for r in transport.requests[:5]] == [PAGE + n for n in ("1", "2", "3", "4", "1")]
    assert len(transport.requests) == 6 and transport.requests[5]["url"].startswith(
        "https://api.crossref.org/works?filter=issn:2475-9066,type:journal-article&rows=0&mailto=")
    rows = read_csv(roots["interim_root"] / "joss_catalogue_works__joss.csv")
    assert len(rows) == 30 and len({r["doi"] for r in rows}) == 30
    assert rows[0]["doi"] == "10.21105/joss.00055" and rows[0]["page"] == "1"
    oldest_page = [r for r in rows if r["page"] == "2"]
    assert len(oldest_page) == 10
    armadillo = next(r for r in rows if r["doi"] == "10.21105/joss.00026")
    assert armadillo["published_at"] == "2016-06-10" and armadillo["submitted_at"] == "2016-06-09"
    assert {r["state"] for r in rows} == {"accepted"} and {r["platform_id"] for r in rows} == {"joss"}
    check = outcomes[0].check
    assert check["records"] == 30 and check["states"] == {"accepted": 30}
    assert check["first_page_unchanged"] and check["duplicate_dois"] == 0 and check["short_pages"] == []
    assert check["records_not_accepted"] == 0 and check["records_without_published_at"] == 0
    entry = _scope_entry(roots, run_config, "published__all")
    assert entry["extraction_status"] == "complete" and entry["items"] == 30 and entry["pages"] == 4
    assert entry["completion"]["rule"] == "joss_two_empty_pages"
    assert entry["selected_walk_id"] == outcomes[0].walk.walk_id
    probe = _scope_entry(roots, run_config, "published__first_page_recheck")
    assert probe["role"] == "stability_probe" and probe["extraction_status"] == "complete"
    count = _scope_entry(roots, run_config, "published__crossref_count")
    assert count["role"] == "reference_count" and count["extraction_status"] == "complete"
    assert check["crossref_journal_articles"] == 0 and check["catalogue_minus_crossref"] == 30


def test_second_invocation_reuses_the_checked_walks(tmp_path: Path):
    _run(tmp_path)
    outcomes, roots, transport, _ = _run(tmp_path)
    assert transport.requests == [] and outcomes[0].complete
    assert len(read_csv(roots["interim_root"] / "joss_catalogue_works__joss.csv")) == 30


def test_first_page_changed_during_the_walk_starts_a_new_walk(tmp_path: Path):
    newer = [{"doi": "10.21105/joss.09999", "state": "accepted", "submitted_at": "2016-09-01T00:00:00.000Z",
              "published_at": "2016-09-30T00:00:00.000Z"}] + _page(1)[:19]
    transport = FixtureTransport(scripted={"page=1": [_body(_page(1)), _body(newer)]})
    outcomes, roots, transport, run_config = _run(tmp_path, transport)
    assert outcomes[0].complete and outcomes[0].attempts == 2 and len(transport.requests) == 12
    entry = _scope_entry(roots, run_config, "published__all")
    assert len(entry["walk_ids"]) == 2 and entry["selected_walk_id"] == outcomes[0].walk.walk_id
    assert entry["walk_attempts"] == 2
    assert len(read_csv(roots["interim_root"] / "joss_catalogue_works__joss.csv")) == 30


def test_first_page_that_keeps_changing_blocks_the_row(tmp_path: Path):
    newer = [{"doi": "10.21105/joss.09999", "state": "accepted", "submitted_at": "", "published_at": ""}] + _page(1)[:19]
    transport = FixtureTransport(scripted={"page=1": [_body(_page(1)), _body(newer)] * 3})
    with pytest.raises(ExtractionIncomplete) as excinfo:
        _run(tmp_path, transport)
    assert "first page changed during the walk (blocks joss)" in str(excinfo.value)
    assert not (tmp_path / "interim" / "joss_catalogue_works__joss.csv").exists()
    manifest = load_run_manifest(run_manifest_path(tmp_path / "manifests", "run_test_01"))
    entry = manifest["scopes"]["joss_catalogue/published__all"]
    assert entry["extraction_status"] == "incomplete" and entry["selected_walk_id"] is None
    assert len(entry["walk_ids"]) == 3 and set(entry["walk_states"].values()) == {"complete"}


def test_repeated_doi_blocks_the_row(tmp_path: Path):
    repeated = [_page(1)[0]] + _page(2)[1:]
    transport = FixtureTransport(scripted={"page=2": [_body(repeated)] * 3})
    with pytest.raises(ExtractionIncomplete, match="1 DOI\\(s\\) occur twice"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / "joss_catalogue_works__joss.csv").exists()


def test_short_page_before_the_last_blocks_the_row(tmp_path: Path):
    transport = FixtureTransport(scripted={"page=1": [_body(_page(1)[:19])] * 6})
    with pytest.raises(ExtractionIncomplete, match="fewer than 20 records before the last page"):
        _run(tmp_path, transport)


def test_records_after_an_empty_page_fail_the_walk(tmp_path: Path):
    transport = FixtureTransport(scripted={"page=2": [_body([])], "page=3": [_body(_page(2))]})
    with pytest.raises(ExtractionIncomplete, match="published__all: failed \\(blocks joss\\)"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / "joss_catalogue_works__joss.csv").exists()


def test_record_outside_the_selector_stops_the_stage(tmp_path: Path):
    foreign = [dict(_page(2)[0], doi="10.21105/jose.00001")] + _page(2)[1:]
    transport = FixtureTransport(scripted={"page=2": [_body(foreign)]})
    with pytest.raises(joss_catalogue.ForeignRecordError, match="jose.00001"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / "joss_catalogue_works__joss.csv").exists()
    assert len(transport.requests) == 6   # one walk, its recheck and the reference count; a foreign record is not retried


def test_page_that_is_not_a_list_fails_the_walk(tmp_path: Path):
    transport = FixtureTransport(scripted={"page=1": [(200, {}, b'{"error": "x"}')]})
    with pytest.raises(ExtractionIncomplete, match="published__all: failed"):
        _run(tmp_path, transport)


def test_http_failure_blocks_the_row(tmp_path: Path):
    transport = FixtureTransport(scripted={"page=2": [crossref_page(503)] * 5})
    with pytest.raises(ExtractionIncomplete, match="published__all: failed \\(blocks joss\\)"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / "joss_catalogue_works__joss.csv").exists()


def test_titles_reach_the_interim_file_and_missing_titles_are_reported(tmp_path: Path):
    titled = [dict(r, title=" A  package\nfor tests ") for r in _page(1)[:5]] + _page(1)[5:]
    transport = FixtureTransport(scripted={"page=1": [_body(titled)] * 2})
    outcomes, roots, _, _ = _run(tmp_path, transport)
    rows = read_csv(roots["interim_root"] / "joss_catalogue_works__joss.csv")
    assert [r["title"] for r in rows[:6]] == ["A package for tests"] * 5 + [""]
    assert outcomes[0].complete and outcomes[0].check["records_without_title"] == 25


def _total(n: int):
    return 200, {}, json.dumps({"status": "ok", "message": {"total-results": n, "items": []}}).encode()


def test_catalogue_one_record_ahead_of_crossref_is_complete(tmp_path: Path):
    outcomes, _, _, _ = _run(tmp_path, FixtureTransport(scripted={"issn:2475-9066": [_total(29)]}))
    assert outcomes[0].complete and outcomes[0].check["catalogue_minus_crossref"] == 1


def test_catalogue_equal_to_crossref_is_complete(tmp_path: Path):
    outcomes, _, _, _ = _run(tmp_path, FixtureTransport(scripted={"issn:2475-9066": [_total(30)]}))
    assert outcomes[0].complete and outcomes[0].check["crossref_journal_articles"] == 30


def test_catalogue_with_fewer_records_than_crossref_blocks_the_row(tmp_path: Path):
    # the case the walk rules cannot see: the last page answered with an empty list
    transport = FixtureTransport(scripted={"page=2": [_body([])] * 3, "issn:2475-9066": [_total(30)] * 3})
    with pytest.raises(ExtractionIncomplete, match="catalogue holds 20 records, Crossref holds 30 journal articles"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / "joss_catalogue_works__joss.csv").exists()
    manifest = load_run_manifest(run_manifest_path(tmp_path / "manifests", "run_test_01"))
    entry = manifest["scopes"]["joss_catalogue/published__all"]
    assert entry["extraction_status"] == "incomplete" and entry["selected_walk_id"] is None
    assert entry["walk_attempts"] == 3 and entry["catalogue_check"]["catalogue_minus_crossref"] == -10


def test_reference_count_that_cannot_be_read_blocks_the_row(tmp_path: Path):
    transport = FixtureTransport(scripted={"issn:2475-9066": [crossref_page(503)] * 5})
    with pytest.raises(ExtractionIncomplete, match="published__crossref_count: failed \\(blocks joss\\)"):
        _run(tmp_path, transport)
    assert not (tmp_path / "interim" / "joss_catalogue_works__joss.csv").exists()


def test_reference_count_without_a_total_blocks_the_row(tmp_path: Path):
    transport = FixtureTransport(scripted={"issn:2475-9066": [(200, {}, b'{"message": {}}')]})
    with pytest.raises(ExtractionIncomplete, match="published__crossref_count: failed"):
        _run(tmp_path, transport)


def test_selector_must_name_the_configured_catalogue(tmp_path: Path):
    block = dict(BLOCK, catalogue_url="https://example.org/papers/published.json")
    with pytest.raises(ValueError, match="config/sources.yaml declares"):
        _run(tmp_path, block=block)


@pytest.mark.parametrize("value, day", [
    ("2016-06-10T00:00:00.000Z", "2016-06-10"), ("2016-06-09T07:40:18.870Z", "2016-06-09"),
    ("2016-06-09T23:30:00-05:00", "2016-06-10"), ("", ""), (None, ""), ("soon", "")])
def test_utc_day(value, day):
    assert joss_catalogue.utc_day(value) == day
