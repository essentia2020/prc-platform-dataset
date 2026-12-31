"""D-049: a recommendation with an external target is an evaluation record of the row
even when it also points to a work under the prefix of the row.

A Peer Community In recommendation whose preprint was later published in Peer
Community Journal carries a second ``is-review-of`` relation, asserted by the
article record, to ``10.24072/pcjournal.<n>``. The row keeps the record; its
works are the external targets; a target under the prefix creates no work. A
record whose targets all lie under the prefix is not a record of the row.
"""
from __future__ import annotations

import pytest

from src.common.interim import read_csv
from src.common.register import load_platforms, platforms_by_row_id
from src.extract.selectors import compile_crossref_selector, review_targets
from tests.offline import FixtureTransport, crossref_page, run_full_pipeline

ROW = "pci_recommendations"
EXTERNAL_ONLY = "10.24072/pci.ecology.100901"
EXTERNAL_AND_OWN = "10.24072/pci.ecology.100902"
OWN_ONLY = "10.24072/pci.ecology.100903"
PREPRINT_A = "10.1101/2024.10.10.618001"
PREPRINT_B = "10.1101/2024.11.11.618002"
ARTICLE_B = "10.24072/pcjournal.901"
ARTICLE_C = "10.24072/pcjournal.902"


def _record(doi, issued, targets, record_type="journal-article"):
    stamp = {"date-time": "2026-01-05T10:00:00Z"}
    return {"DOI": doi, "type": record_type, "prefix": doi.split("/")[0], "member": "10161",
            "title": ["Synthetic recommendation"], "container-title": ["Peer Community in Ecology"],
            "created": stamp, "deposited": stamp, "indexed": stamp,
            "issued": {"date-parts": [issued]}, "published-online": {"date-parts": [issued]},
            "relation": {"is-review-of": [{"id": target, "id-type": "doi", "asserted-by": asserted_by}
                                          for target, asserted_by in targets]}}


RECORDS = [
    _record(EXTERNAL_ONLY, [2025, 2, 3], [(PREPRINT_A, "subject")]),
    _record(EXTERNAL_AND_OWN, [2025, 4, 7], [(PREPRINT_B, "subject"), (ARTICLE_B, "object")]),
    _record(OWN_ONLY, [2025, 5, 5], [(ARTICLE_C, "object")]),
]


@pytest.fixture(scope="module")
def selectors():
    rows = platforms_by_row_id(load_platforms())
    return {row_id: compile_crossref_selector(row) for row_id, row in rows.items()
            if (row.get("extraction_selector") or {}).get("crossref")}


# ------------------------------------------------------------------ selector
def test_one_external_target_is_enough_for_the_claim(selectors):
    sel = selectors[ROW]
    assert sel.target_filter == "external" and sel.review_doi_regex is None
    claimed = [r["DOI"] for r in RECORDS if sel.claims_review(r, review_targets(r))]
    assert claimed == [EXTERNAL_ONLY, EXTERNAL_AND_OWN]


def test_the_target_under_the_prefix_is_not_kept(selectors):
    sel = selectors[ROW]
    kept = {r["DOI"]: [t.doi for t in sel.review_work_targets(review_targets(r))] for r in RECORDS[:2]}
    assert kept == {EXTERNAL_ONLY: [PREPRINT_A], EXTERNAL_AND_OWN: [PREPRINT_B]}
    # a flagged target stays a flagged line of the record
    flagged = _record("10.24072/pci.ecology.100904", [2025, 6, 1], [(PREPRINT_A, "subject"), ("not a doi", "subject")])
    assert [t.flag for t in sel.review_work_targets(review_targets(flagged))] == ["", "malformed"]
    # a URL target is external by construction
    url = _record("10.24072/pci.ecology.100905", [2025, 6, 2], [(ARTICLE_B, "object")])
    url["relation"]["is-review-of"].append({"id": "https://hal.science/hal-04000001", "id-type": "uri",
                                            "asserted-by": "subject"})
    assert sel.claims_review(url, review_targets(url))
    assert [t.raw for t in sel.review_work_targets(review_targets(url))] == ["https://hal.science/hal-04000001"]


def test_records_without_a_valid_external_target_are_not_the_rows(selectors):
    sel = selectors[ROW]
    for targets in ([], [("10.24072/pci.ecology.100906", "subject")], [("not a doi", "subject")]):
        record = _record("10.24072/pci.ecology.100906", [2025, 7, 1], targets)
        assert not sel.claims_review(record, review_targets(record)), targets


def test_other_rows_with_a_target_filter_keep_their_records(selectors):
    external = sorted(row_id for row_id, sel in selectors.items() if sel.target_filter == "external")
    assert external == ["metaror", "pci_recommendations", "peerref", "qeios_external_works",
                        "rapid_reviews_infectious_diseases", "review_commons", "the_unjournal"]
    # peerref: every record has an external target; nothing changes
    peerref = selectors["peerref"]
    report = _record("10.58505/review.000001", [2023, 3, 1], [("10.1101/2022.12.12.520001", "subject")], "peer-review")
    targets = review_targets(report)
    assert peerref.claims_review(report, targets) and peerref.review_work_targets(targets) == targets
    # Qeios: a review of a work under the prefix belongs to the hosted row, a review of an external work
    # to the external row
    hosted, outside = selectors["qeios_hosted_works"], selectors["qeios_external_works"]
    own = _record("10.32388/aaaa11", [2023, 3, 1], [("10.32388/bbbb22", "subject")], "peer-review")
    assert hosted.claims_review(own, review_targets(own)) and not outside.claims_review(own, review_targets(own))
    other = _record("10.32388/cccc33", [2023, 3, 1], [("10.1101/2022.12.12.520002", "subject")], "peer-review")
    assert outside.claims_review(other, review_targets(other)) and not hosted.claims_review(other, review_targets(other))
    # a row with a declared review-DOI shape is selected by that shape and keeps every target
    for row_id, doi in (("metaror", "10.70744/metaror.900.1.rv1"), ("review_commons", "10.15252/rc.2024900001"),
                        ("rapid_reviews_infectious_diseases", selectors["rapid_reviews_infectious_diseases"].sample_review_doi),
                        ("the_unjournal", selectors["the_unjournal"].sample_review_doi)):
        sel = selectors[row_id]
        mixed = _record(doi, [2025, 1, 1], [("10.1101/2024.12.12.620001", "subject"),
                                            (f"{sel.prefixes[0]}/own.1", "object")], "peer-review")
        targets = review_targets(mixed)
        assert sel.review_doi_regex.match(doi), row_id
        assert sel.claims_review(mixed, targets) and sel.review_work_targets(targets) == targets, row_id
    # a row without a target filter keeps every target as well
    f1000 = selectors["f1000research"]
    assert f1000.target_filter is None and f1000.review_work_targets(targets) == targets


# --------------------------------------------------------------- fixture run
@pytest.fixture(scope="module")
def outputs(tmp_path_factory):
    pages = [crossref_page(200, {"status": "ok", "message": {"items": RECORDS, "total-results": len(RECORDS),
                                                             "next-cursor": "CURSOR-DATA-2"}}),
             crossref_page(200, {"status": "ok", "message": {"items": [], "total-results": len(RECORDS),
                                                             "next-cursor": None}})]
    transport = FixtureTransport(scripted={"prefix:10.24072,type:journal-article": pages})
    return run_full_pipeline(tmp_path_factory.mktemp("external_target"), transport=transport, with_figures=False)


def test_interim_holds_the_two_records_and_their_external_targets(outputs):
    interim = outputs.roots["interim_root"]
    lines = read_csv(interim / f"crossref_peer_reviews__{ROW}.csv")
    assert [(r["doi"], r["target_id_raw"], r["asserted_by"]) for r in lines] == [
        (EXTERNAL_ONLY, PREPRINT_A, "subject"), (EXTERNAL_AND_OWN, PREPRINT_B, "subject")]
    left = read_csv(interim / "crossref_peer_reviews__unattributed__10.24072.csv")
    assert [(r["doi"], r["target_id_raw"]) for r in left] == [(OWN_ONLY, ARTICLE_C)]


def test_works_are_the_external_targets(outputs):
    works = {w["canonical_work_id"]: w for w in outputs.works(ROW)}
    assert sorted(works) == [f"doi:{PREPRINT_A}", f"doi:{PREPRINT_B}"]
    assert works[f"doi:{PREPRINT_A}"]["counting_event_date_raw"] == "2025-02-03"
    assert works[f"doi:{PREPRINT_B}"]["counting_event_date_raw"] == "2025-04-07"
    assert all(w["included"] == "true" and w["counting_year"] == "2025" for w in works.values())
    assert outputs.cell("works_by_row_year", row_id=ROW, year=2025)["count"] == "2"
    records = outputs.records(ROW)
    evaluations = [r["source_record_id"] for r in records if r["row_entity_type"] == "evaluation_record"]
    assert evaluations == [EXTERNAL_ONLY, EXTERNAL_AND_OWN]
    assert not [r for r in records if "pcjournal" in (r["reviewed_work_id"] + r["source_record_id"])]
    diagnostics = outputs.analysis_manifest["rows"][ROW]["diagnostics"]
    assert diagnostics["n_evaluation_records"] == 2 and diagnostics["n_relations_flagged"] == 0
