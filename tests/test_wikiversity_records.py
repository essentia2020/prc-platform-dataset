"""Step W3: a row counted from Wikiversity reaches the record layer and the analysis.

The register row stays ``register_only``; every test works on a copy of the
row with the selector switched on.
"""

from __future__ import annotations

from datetime import date

from src.common.interim import WIKIVERSITY_WORK_COLUMNS, write_csv
from src.common.manifest import retrieval_snapshot
from src.common.register import load_platforms
from src.common.run_state import RowState, row_scopes, row_states
from src.normalise.clean_and_normalise import RECORD_COLUMNS, build_row_records, wikiversity_records

KEY = "wikiversity/review_pages__all"


def _row(counted: bool = True) -> dict:
    row = dict(next(r for r in load_platforms() if r["row_id"] == "wikijournal"))
    if counted:
        row.update(data_source="wikiversity", register_status="quantified", data_status="machine_readable",
                   counting_event_date_field="issued",
                   extraction_selector={"wikiversity": dict(row["extraction_selector"]["wikiversity"])})
    else:
        row.update(data_source="none", register_status="register_only", data_status="not_machine_readable",
                   extraction_selector={"none": {"reason": "not counted in this test"}})
    return row


def _interim(page: str, doi: str, issued: str, state: str = "matched", original: str = "") -> dict:
    return {"page_title": f"WikiJournal of Science/{page}", "journal": "WikiJournal of Science", "item_id": "Q1",
            "dois": doi, "doi": doi if state == "matched" else "", "doi_original": original or doi,
            "title": page, "state": state, "issued": issued, "retrieved_at_utc": "2026-11-29T10:00:00Z",
            "platform_id": "wikijournal", "walk_id": "w01", "page": "1", "accepted_attempt": "1", "doi_flag": ""}


ROWS = [_interim("A", "10.15347/wjs/2014.001", "2014", original="10.15347/WJS/2014.001"),
        _interim("B", "10.15347/wjs/2022.004", "2022-04-13"),
        _interim("C", "10.15347/wjs/2026.003", "2026-11-18"),
        _interim("D", "10.15347/wjs/2026.004", "", state="no_record"),
        _interim("E", "", "", state="no_item")]


def test_register_row_declares_no_scope_while_register_only():
    assert row_scopes(_row(counted=False)) == ([], [])


def test_counted_row_depends_on_the_list_of_reviewed_pages_only():
    primary, cross = row_scopes(_row())
    assert primary == [KEY] and cross == []      # the other four scopes are folded into the status of the list
    for status in ("complete", "incomplete", "failed"):
        manifest = {"scopes": {KEY: {"extraction_status": status, "selected_walk_id": "w01"}}}
        assert row_states(manifest, [_row()])["wikijournal"].extraction_status == status
    assert row_states({"scopes": {}}, [_row()])["wikijournal"].extraction_status == "incomplete"


def test_wikiversity_walks_count_for_the_retrieval_snapshot():
    manifest = {"scopes": {"crossref/works__a": {"source": "crossref", "completed_at": "2026-11-02T09:10:00Z"},
                           KEY: {"source": "wikiversity", "completed_at": "2026-11-29T10:00:00Z"}}}
    assert retrieval_snapshot(manifest) == "2026-11-29T10:00:00Z"


def test_matched_works_are_final_article_work_records():
    records = wikiversity_records(_row(), ROWS)
    assert len(records) == 3 and all(list(r.keys()) == RECORD_COLUMNS for r in records)
    first = records[0]
    assert first["row_entity_type"] == "work_record" and first["source"] == "wikiversity"
    assert first["event_kind"] == "final_article" and first["source_record_type"] == "listed_work"
    assert first["work_doi"] == "10.15347/wjs/2014.001" and first["canonical_work_id"] == "doi:10.15347/wjs/2014.001"
    assert (first["event_date_raw"], first["event_date_precision"]) == ("2014", "year")
    assert (first["event_interval_start"], first["event_interval_end"]) == ("2014-01-01", "2014-12-31")
    assert first["issued"] == "2014" and first["posted"] == "" and first["created"] == ""
    assert first["walk_id"] == "w01" and first["page"] == "1" and first["record_flag"] == ""
    assert (records[1]["event_date_raw"], records[1]["event_date_precision"]) == ("2022-04-13", "day")
    # a listed work without a dated record of its DOI gets no record line
    assert [r["work_doi"] for r in records] == [r["doi"] for r in ROWS[:3]]


def test_row_records_are_read_from_the_file_of_a_complete_collection(tmp_path):
    write_csv(tmp_path / "wikiversity_works__wikijournal.csv", WIKIVERSITY_WORK_COLUMNS, ROWS)
    state = RowState("wikijournal", "quantified", primary_scopes={KEY: "complete"})
    records = build_row_records(_row(), state, tmp_path)
    assert [r["work_doi"] for r in records] == [r["doi"] for r in ROWS[:3]]
    assert build_row_records(_row(), RowState("wikijournal", "quantified"), tmp_path) == []


def test_analysis_counts_listed_works_by_year_of_the_crossref_record(tmp_path):
    from src.analyse.build_aggregates import analyse_row
    state = RowState("wikijournal", "quantified", primary_scopes={KEY: "complete"})
    analysis = analyse_row(_row(), state, wikiversity_records(_row(), ROWS), date(2026, 9, 30))
    included = {w.work_doi: w.decision.counting_interval.year for w in analysis.included_works()}
    assert included == {"10.15347/wjs/2014.001": 2014, "10.15347/wjs/2022.004": 2022}
    excluded = {w.work_doi: w.decision.exclusion_reason for w in analysis.works if not w.included}
    assert excluded == {"10.15347/wjs/2026.003": "future_event"}


def test_stage_runs_after_the_catalogue_and_before_normalisation():
    from src.run_pipeline import FORCE_WALK_STAGES, STAGE_NAMES
    names = list(STAGE_NAMES)
    assert names.index("extract_wikiversity_reviewed") == names.index("extract_joss_catalogue") + 1
    assert names.index("extract_wikiversity_reviewed") < names.index("normalise")
    assert "extract_wikiversity_reviewed" in FORCE_WALK_STAGES
