"""D-092: cross-row pairs through the whole pipeline, on synthetic records.

Wellcome Open Research and HRB Open Research receive two pairs (one asserted
by the earlier work, one by the later work) and one conflict; Gates Open
Research and VeriXiv receive one declared pair of D-041.  Every expectation
is a difference from a run on the shared fixtures alone, so the test does
not depend on what those fixtures hold.
"""

import json

import pytest

from src.common.cross_row_pairs import REASON_SEVERAL
from src.common.interim import read_csv
from tests.offline import FixtureTransport, run_full_pipeline
from tests.test_preprint_pairs import PairTransport, _rel, _review, _work

W, H = "wellcome_open_research", "hrb_open_research"
G, V = "gates_open_research", "verixiv"
YEAR = "2024"


def _article(stem, number, month, relation=None):
    item = _work(f"10.12688/{stem}.{number}.1", "journal-article", 2024, month, relation)
    item["container-title"] = ["Synthetic venue"]
    return item


ARTICLES = [
    # pair asserted by the earlier work
    _article("wellcomeopenres", 90010, 3, _rel("is-version-of", "10.12688/hrbopenres.90010.1")),
    _article("hrbopenres", 90010, 6),
    # pair asserted by the later work
    _article("wellcomeopenres", 90011, 2),
    _article("hrbopenres", 90011, 8, _rel("has-preprint", "10.12688/wellcomeopenres.90011.1")),
    # one work related to two works of the other row: a conflict
    _article("wellcomeopenres", 90012, 4, {"is-version-of": [
        {"id": "10.12688/hrbopenres.90012.1", "id-type": "doi", "asserted-by": "subject"},
        {"id": "10.12688/hrbopenres.90013.1", "id-type": "doi", "asserted-by": "subject"}]}),
    _article("hrbopenres", 90012, 5),
    _article("hrbopenres", 90013, 5),
    # declared pair of D-041
    _article("gatesopenres", 90020, 7),
]
PREPRINTS = [
    _work("10.12688/verixiv.90020.1", "posted-content", 2024, 1,
          _rel("is-preprint-of", "10.12688/gatesopenres.90020.1")),
]
REVIEWS = [_review(f"10.21956/{item['DOI'].split('/')[1].rsplit('.', 1)[0]}.r1", item["DOI"], 2024, 9)
           for item in ARTICLES + PREPRINTS]


class CrossRowTransport(PairTransport):
    EXTRA = {("10.12688", "journal-article"): ARTICLES, ("10.12688", "posted-content"): PREPRINTS,
             ("10.21956", "peer-review"): REVIEWS}


@pytest.fixture(scope="module")
def baseline(tmp_path_factory):
    return run_full_pipeline(tmp_path_factory.mktemp("d092_base"), transport=FixtureTransport(), with_figures=False)


@pytest.fixture(scope="module")
def outputs(tmp_path_factory):
    return run_full_pipeline(tmp_path_factory.mktemp("d092"), transport=CrossRowTransport(), with_figures=False)


def _count(run, table, row_id, blank_allowed=True):
    cells = [c for c in read_csv(run.tables / f"{table}.csv") if c["row_id"] == row_id and c["year"] == YEAR]
    if not cells:
        assert blank_allowed, (table, row_id)
        return 0
    (cell,) = cells
    assert blank_allowed or cell["count"] != "", (table, row_id)
    return int(cell["count"] or 0)


def _added(outputs, baseline, table, row_id):
    return _count(outputs, table, row_id, blank_allowed=False) - _count(baseline, table, row_id)


def _pairs(run):
    manifest = json.loads((run.processed / "analysis_manifest.json").read_text(encoding="utf-8"))
    return manifest["cross_row_pairs"]


def _overlap(run):
    return {r["canonical_work_id"]: r for r in read_csv(run.tables / "cross_platform_overlap.csv")}


def test_row_series_keep_every_work(outputs, baseline):
    assert _added(outputs, baseline, "works_by_row_year", W) == 3
    assert _added(outputs, baseline, "works_by_row_year", H) == 4
    assert _added(outputs, baseline, "works_by_row_year", G) == 1
    assert _added(outputs, baseline, "works_by_row_year", V) == 1


def test_each_pair_counts_once_with_the_row_of_the_earliest_event(outputs, baseline):
    table = "unique_works_all_rows_by_row_year"
    assert _added(outputs, baseline, table, W) == 3      # both pairs and the conflicting work
    assert _added(outputs, baseline, table, H) == 2      # the two works of the conflict only
    assert _added(outputs, baseline, table, V) == 1      # the declared pair, preprint first
    assert _added(outputs, baseline, table, G) == 0


def test_overlap_table_has_one_line_per_pair(outputs, baseline):
    overlap, before = _overlap(outputs), _overlap(baseline)
    assert set(overlap) - set(before) == {"doi:10.12688/wellcomeopenres.90010", "doi:10.12688/hrbopenres.90011",
                                          "doi:10.12688/gatesopenres.90020"}
    first = overlap["doi:10.12688/wellcomeopenres.90010"]         # keyed by the asserting work
    assert first["paired_work_id"] == "doi:10.12688/hrbopenres.90010"
    assert first["correspondence_basis"] == "is_version_of"
    second = overlap["doi:10.12688/hrbopenres.90011"]
    assert second["paired_work_id"] == "doi:10.12688/wellcomeopenres.90011"
    assert second["correspondence_basis"] == "has_preprint"
    for line in (first, second):
        assert line["row_ids"] == f"{H}; {W}" and line["n_rows"] == "2"
        assert line["earliest_row_id"] == W and line["earliest_year"] == YEAR


def test_conflict_is_reported_and_left_unpaired(outputs, baseline):
    known = {json.dumps(c, sort_keys=True) for c in _pairs(baseline)["conflicts"]}
    new = [c for c in _pairs(outputs)["conflicts"] if json.dumps(c, sort_keys=True) not in known]
    assert sorted(c["work_ids"] for c in new) == [
        ["doi:10.12688/hrbopenres.90012", "doi:10.12688/wellcomeopenres.90012"],
        ["doi:10.12688/hrbopenres.90013", "doi:10.12688/wellcomeopenres.90012"]]
    assert {c["reason"] for c in new} == {REASON_SEVERAL}
    assert all(c["basis"] == ["is_version_of"] for c in new)
    assert _pairs(outputs)["n_conflicts"] - _pairs(baseline)["n_conflicts"] == 2


def test_manifest_counts_the_two_pairs_by_basis(outputs, baseline):
    after, before = _pairs(outputs), _pairs(baseline)
    assert after["n_pairs"] - before["n_pairs"] == 2
    for basis in ("is_version_of", "has_preprint"):
        assert after["by_basis"].get(basis, 0) - before["by_basis"].get(basis, 0) == 1
    assert set(after["by_basis"]) - set(before["by_basis"]) <= {"is_version_of", "has_preprint"}


def test_declared_pair_is_not_paired_a_second_time(outputs):
    line = _overlap(outputs)["doi:10.12688/gatesopenres.90020"]
    assert line["row_ids"] == f"{G}; {V}" and line["earliest_row_id"] == V
    assert line["paired_work_id"] == "" and line["correspondence_basis"] == "is_preprint_of"
    assert not any("90020" in work_id for c in _pairs(outputs)["conflicts"] for work_id in c["work_ids"])
