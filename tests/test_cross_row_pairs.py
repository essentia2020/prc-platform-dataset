"""Cross-row pairs of counted works: unit tests of ``src.common.cross_row_pairs``."""

import json

import pytest

from src.common.cross_row_pairs import (REASON_SAME_ROW, REASON_SEVERAL, RELATION_BASIS, build_cross_row_pairs,
                                        relation_edges)

RP = "doi:10.7554/elife.1"
PRE = "doi:10.1101/2024.01.01.000001"


def _build(counted, edges, record_ids=None):
    return build_cross_row_pairs(counted, record_ids or {}, edges)


@pytest.mark.parametrize("kind", sorted(RELATION_BASIS))
def test_each_relation_type_alone_makes_a_pair(kind):
    pairs = _build({"elife": {RP}, "service": {PRE}}, {"elife": [(RP, kind, PRE[4:])]})
    assert pairs.pairs == [(RP, PRE, [RELATION_BASIS[kind]])]
    assert pairs.key(PRE) == pairs.key(RP) == RP and pairs.partner(RP) == PRE
    assert pairs.conflicts == []


def test_two_relations_are_both_recorded_and_the_asserting_work_is_the_key():
    pairs = _build({"elife": {RP}, "service": {PRE}},
                   {"elife": [(RP, "has-preprint", PRE[4:]), (RP, "is-version-of", PRE[4:])]})
    assert pairs.basis(RP) == ["has_preprint", "is_version_of"]
    assert pairs.summary()["by_basis"] == {"has_preprint+is_version_of": 1}


def test_asserted_from_both_sides_is_one_pair_with_a_stable_key():
    pairs = _build({"elife": {RP}, "wellcome": {"doi:10.12688/wellcomeopenres.9"}},
                   {"elife": [(RP, "is-version-of", "10.12688/wellcomeopenres.9.1")],
                    "wellcome": [("doi:10.12688/wellcomeopenres.9", "has-version", "10.7554/elife.1.2")]},
                   {"elife": {RP: ["10.7554/eLife.1.1", "10.7554/elife.1.2"]},
                    "wellcome": {"doi:10.12688/wellcomeopenres.9": ["10.12688/wellcomeopenres.9.1"]}})
    assert len(pairs.pairs) == 1 and pairs.key(RP) == "doi:10.12688/wellcomeopenres.9"
    assert pairs.basis(pairs.key(RP)) == ["has_version", "is_version_of"]


def test_target_given_as_a_versioned_record_doi_resolves_to_the_work():
    art = "doi:10.12688/wellcomeopenres.16344"
    pairs = _build({"wellcome": {art}, "service": {PRE}}, {"service": []},
                   {"wellcome": {art: ["10.12688/wellcomeopenres.16344.1"]}})
    assert pairs.pairs == []
    pairs = _build({"wellcome": {art}, "elife": {RP}},
                   {"elife": [(RP, "has-preprint", "10.12688/wellcomeopenres.16344.1")]},
                   {"wellcome": {art: ["10.12688/wellcomeopenres.16344.1"]}})
    assert pairs.pairs == [(RP, art, ["has_preprint"])]


def test_a_work_related_to_several_counterparts_is_a_conflict():
    other = "doi:10.1101/2024.02.02.000002"
    pairs = _build({"elife": {RP}, "service": {PRE, other}},
                   {"elife": [(RP, "is-version-of", PRE[4:]), (RP, "is-version-of", other[4:])]})
    assert pairs.pairs == [] and pairs.key(PRE) == PRE and pairs.key(RP) == RP
    assert [c["reason"] for c in pairs.conflicts] == [REASON_SEVERAL, REASON_SEVERAL]


def test_a_chain_of_three_rows_is_a_conflict():
    art = "doi:10.12688/wellcomeopenres.5"
    pairs = _build({"elife": {RP}, "service": {PRE}, "wellcome": {art}},
                   {"elife": [(RP, "has-preprint", PRE[4:])], "wellcome": [(art, "has-preprint", PRE[4:])]})
    assert pairs.pairs == [] and len(pairs.conflicts) == 2
    assert {c["reason"] for c in pairs.conflicts} == {REASON_SEVERAL}


def test_two_identifiers_counted_by_one_row_are_not_merged():
    pairs = _build({"elife": {RP}, "service": {PRE, RP}}, {"elife": [(RP, "has-preprint", PRE[4:])]})
    assert pairs.pairs == [] and pairs.conflicts[0]["reason"] == REASON_SAME_ROW


def test_links_that_are_not_pairs_are_ignored():
    sibling = "doi:10.7554/elife.2"
    pairs = _build({"elife": {RP, sibling}, "service": {PRE}},
                   {"elife": [(RP, "has-preprint", "10.1101/not.counted"),        # target is no counted work
                              (RP, "is-version-of", sibling[4:]),                 # link inside one row
                              (RP, "is-review-of", PRE[4:]),                      # not a pair relation
                              ("doi:10.7554/elife.99", "has-preprint", PRE[4:])],  # source work not counted
                    "service": []})
    assert pairs.pairs == [] and pairs.conflicts == []
    assert pairs.summary() == {"n_pairs": 0, "by_basis": {}, "n_conflicts": 0, "conflicts": []}


def test_relation_edges_reads_doi_targets_of_the_four_relations_only():
    stored = json.dumps({"has-preprint": [{"id-type": "doi", "id": "10.1101/2024.01.01.000001"}],
                         "is-version-of": [{"id-type": "doi", "id": "10.1101/2024.01.01.000001"},
                                           {"id-type": "uri", "id": "https://example.org/x"}],
                         "is-review-of": [{"id-type": "doi", "id": "10.1101/2024.03.03.000003"}],
                         "has-version": "malformed"})
    assert sorted(relation_edges(stored)) == [("has-preprint", "10.1101/2024.01.01.000001"),
                                              ("is-version-of", "10.1101/2024.01.01.000001")]
    assert relation_edges("") == [] and relation_edges("{not json has-preprint") == []
