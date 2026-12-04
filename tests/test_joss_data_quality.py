"""Catalogue records in a state other than ``accepted`` are counted and reported once per run."""

from __future__ import annotations

from types import SimpleNamespace

from src.analyse.build_aggregates import update_data_quality_log
from src.common.interim import read_csv

KEY = "joss_catalogue/published__all"


def _analysis():
    state = SimpleNamespace(primary_scopes={KEY: "complete"}, selected_walks={KEY: "w01"})
    return SimpleNamespace(row_id="joss", complete=True, diagnostics={}, state=state, selector_no_match=False,
                           source_not_covering=False, included_works=lambda: [])


def _manifest(states):
    return {"run_id": "run_x", "analysis_cutoff_date": "2026-09-30",
            "scopes": {KEY: {"catalogue_check": {"states": states}}}}


def test_retracted_catalogue_records_are_reported_and_not_removed(tmp_path):
    path = tmp_path / "data_quality_log.csv"
    update_data_quality_log(path, {"joss": _analysis()}, _manifest({"accepted": 3808, "retracted": 2}))
    rows = [r for r in read_csv(path) if r["row_id"] == "joss"]
    assert len(rows) == 1
    row = rows[0]
    assert row["issue_type"] == "other" and row["n_records_affected"] == "2" and row["origin"] == "run"
    assert "retracted: 2" in row["description"] and row["effect_on_counts"] == "none on counts"
    assert row["walk_id"] == f"{KEY}=w01"


def test_catalogue_of_accepted_records_only_adds_no_row(tmp_path):
    path = tmp_path / "data_quality_log.csv"
    update_data_quality_log(path, {"joss": _analysis()}, _manifest({"accepted": 30}))
    assert [r for r in read_csv(path) if r["row_id"] == "joss"] == []
