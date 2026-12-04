"""Listed works without a dated Crossref record are not counted and are reported once per run."""

from __future__ import annotations

from types import SimpleNamespace

from src.analyse.build_aggregates import update_data_quality_log
from src.common.interim import read_csv

KEY = "wikiversity/review_pages__all"


def _analysis():
    state = SimpleNamespace(primary_scopes={KEY: "complete"}, selected_walks={KEY: "w01"})
    return SimpleNamespace(row_id="wikijournal", complete=True, diagnostics={}, state=state,
                           selector_no_match=False, source_not_covering=False, included_works=lambda: [])


def _manifest(states):
    return {"run_id": "run_x", "analysis_cutoff_date": "2026-09-30",
            "scopes": {KEY: {"wikiversity_check": {"states": states}}}}


def test_works_that_are_not_matched_are_reported(tmp_path):
    path = tmp_path / "data_quality_log.csv"
    update_data_quality_log(path, {"wikijournal": _analysis()},
                            _manifest({"matched": 105, "no_item": 2, "no_record": 1}))
    rows = [r for r in read_csv(path) if r["row_id"] == "wikijournal"]
    assert len(rows) == 1
    row = rows[0]
    assert row["issue_type"] == "other" and row["n_records_affected"] == "3" and row["origin"] == "run"
    assert "no_item: 2, no_record: 1" in row["description"] and row["effect_on_counts"] == "lowers the row count"
    assert row["walk_id"] == f"{KEY}=w01" and "wikiversity_works__wikijournal.csv" in row["evidence"]


def test_collection_of_matched_works_only_adds_no_row(tmp_path):
    path = tmp_path / "data_quality_log.csv"
    update_data_quality_log(path, {"wikijournal": _analysis()}, _manifest({"matched": 108}))
    assert [r for r in read_csv(path) if r["row_id"] == "wikijournal"] == []
