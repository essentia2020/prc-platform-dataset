"""Step J3a: a row counted from the catalogue of published papers reaches the record layer.

The register row stays ``register_only``; every test works on a copy of the
row with the selector switched on.
"""

from __future__ import annotations

from datetime import date

from src.common.interim import JOSS_WORK_COLUMNS, write_csv
from src.common.manifest import retrieval_snapshot
from src.common.register import load_platforms
from src.common.run_state import RowState, row_scopes, row_states
from src.normalise.clean_and_normalise import RECORD_COLUMNS, build_row_records, joss_records

KEY = "joss_catalogue/published__all"


def _row(counted: bool = True) -> dict:
    row = dict(next(r for r in load_platforms() if r["row_id"] == "joss"))
    if counted:
        row.update(data_source="joss_catalogue", register_status="quantified", data_status="complete",
                   counting_event_date_field="published_at",
                   extraction_selector={"joss_catalogue": {
                       "catalogue_url": "https://joss.theoj.org/papers/published.json",
                       "doi_regex": r"^10\.21105/joss\.\d{5}$"}})
    else:
        row.update(data_source="none", register_status="register_only", data_status="not_machine_readable",
                   extraction_selector={"none": {"reason": "not counted in this test"}})
    return row


def _interim(doi: str, published: str, state: str = "accepted") -> dict:
    return {"doi": doi, "doi_original": doi, "title": "A package", "state": state, "submitted_at": "2016-05-04",
            "published_at": published, "retrieved_at_utc": "2026-11-28T10:00:00Z", "platform_id": "joss",
            "walk_id": "w01", "page": "1", "accepted_attempt": "1", "doi_flag": ""}


ROWS = [_interim("10.21105/joss.00026", "2016-06-10"), _interim("10.21105/joss.01839", "2019-11-22", "retracted"),
        _interim("10.21105/joss.11111", "2026-11-22"), _interim("10.21105/joss.00099", "")]


def test_register_row_declares_no_scope_while_register_only():
    assert row_scopes(_row(counted=False)) == ([], [])


def test_counted_row_depends_on_the_catalogue_walk_only():
    primary, cross = row_scopes(_row())
    assert primary == [KEY] and cross == []      # the recheck of page 1 is folded into the status of the walk
    for status in ("complete", "incomplete", "failed"):
        manifest = {"scopes": {KEY: {"extraction_status": status, "selected_walk_id": "w01"}}}
        assert row_states(manifest, [_row()])["joss"].extraction_status == status
    assert row_states({"scopes": {}}, [_row()])["joss"].extraction_status == "incomplete"


def test_catalogue_walk_counts_for_the_retrieval_snapshot():
    manifest = {"scopes": {"crossref/works__a": {"source": "crossref", "completed_at": "2026-11-02T09:10:00Z"},
                           KEY: {"source": "joss_catalogue", "completed_at": "2026-11-28T10:00:00Z"}}}
    assert retrieval_snapshot(manifest) == "2026-11-28T10:00:00Z"


def test_catalogue_records_are_final_article_work_records():
    records = joss_records(_row(), ROWS)
    assert len(records) == 4 and all(list(r.keys()) == RECORD_COLUMNS for r in records)
    first = records[0]
    assert first["row_entity_type"] == "work_record" and first["source"] == "joss_catalogue"
    assert first["event_kind"] == "final_article" and first["source_record_type"] == "catalogue_record"
    assert first["work_id"] == first["canonical_work_id"] == "doi:10.21105/joss.00026"
    assert first["work_doi"] == first["source_record_id"] == "10.21105/joss.00026"
    assert (first["event_date_raw"], first["event_date_precision"]) == ("2016-06-10", "day")
    assert first["event_interval_start"] == first["event_interval_end"] == "2016-06-10"
    assert first["issued"] == "" and first["posted"] == "" and first["created"] == ""
    assert first["walk_id"] == "w01" and first["page"] == "1"
    # a retracted paper was published: it stays an ordinary work record
    assert records[1]["record_flag"] == "" and records[1]["exclusion_reason"] == ""
    assert records[1]["event_date_raw"] == "2019-11-22"
    assert records[3]["event_date_raw"] == "" and records[3]["event_interval_start"] == ""   # no date is imputed


def test_row_records_are_read_from_the_catalogue_file_of_a_complete_walk(tmp_path):
    write_csv(tmp_path / "joss_catalogue_works__joss.csv", JOSS_WORK_COLUMNS, ROWS)
    state = RowState("joss", "quantified", primary_scopes={KEY: "complete"})
    records = build_row_records(_row(), state, tmp_path)
    assert [r["work_doi"] for r in records] == [r["doi"] for r in ROWS]
    assert build_row_records(_row(), RowState("joss", "quantified"), tmp_path) == []


def test_analysis_counts_catalogue_works_by_year_of_publication(tmp_path):
    from src.analyse.build_aggregates import analyse_row
    state = RowState("joss", "quantified", primary_scopes={KEY: "complete"})
    analysis = analyse_row(_row(), state, joss_records(_row(), ROWS), date(2026, 9, 30))
    included = {w.work_doi: w.decision.counting_interval.year for w in analysis.included_works()}
    assert included == {"10.21105/joss.00026": 2016, "10.21105/joss.01839": 2019}
    excluded = {w.work_doi: w.decision.exclusion_reason for w in analysis.works if not w.included}
    assert excluded == {"10.21105/joss.11111": "future_event", "10.21105/joss.00099": "missing_event_date"}
