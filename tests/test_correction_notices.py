"""D-076: separate notices deposited as journal-article are flagged, kept and not counted."""

from __future__ import annotations

from datetime import date

import pytest

from src.analyse.build_aggregates import analyse_row
from src.common import register
from src.common.eligibility import EXCLUSION_REASONS
from src.common.run_state import RowState
from src.normalise.clean_and_normalise import (NOTICE_RE, RECORD_FLAGS, WITHDRAWN_RE, _has_journal_output,
                                               joss_records, work_records)

CUTOFF = date(2026, 11, 2)
DATE_FIELDS = ("issued", "posted", "published_online", "published_print", "created", "deposited")

NOTICE_TITLES = [
    "RETRACTION:\u00a0 How blockchain-timestamped protocols could improve the trustworthiness of medical science",
    "Correction: The Virasoro minimal string",
    "Retraction: Comparison Between Male and Female Survivors",
    "Corrigendum: Carbapenemase-producing Enterobacteriaceae isolated from pigs",
    "Erratum: Towards an inclusive conference experience",
    "Corrigendum to a study of soil bacteria",
    "Erratum for a study of soil bacteria",
    "Retraction notice: Antimicrobial effect of blue light",
    "Expression of concern: Emergent periodicity in collective flashing",
    "  correction: lower case with leading space",
]
ORDINARY_TITLES = [
    "Correction of gene model annotations improves isoform abundance estimates",
    "Correction technique for raman water vapor lidar",
    "Correction of amblyopia in cats and mice after the critical period",
    "Retract p < 0.005 and propose using JASP, instead",
    "RETRACTED: Enhanced conventional method is as precise as navigation",
    "[Retracted] Political Transition in Sudan",
    "Comment on Coleman-DeLuccia instantons",
    "Reply to: Erosive balanitis in a healthy man",
    "Expression of a reporter gene in mice",
    "Corrections in the literature of a field",
]


def _row(row_id):
    return {r["row_id"]: r for r in register.load_platforms()}[row_id]


def _record(doi, title, record_type="journal-article", day="2024-05-01"):
    return {"doi": doi, "type": record_type, "title": title, **{k: day for k in DATE_FIELDS}}


def _flags(row_id, records):
    return {r["source_record_id"]: r["record_flag"] for r in work_records(_row(row_id), records)}


def _state(row_id):
    return RowState(row_id=row_id, register_status="quantified",
                    primary_scopes={"crossref/works__test__journal-article": "complete"})


@pytest.mark.parametrize("title", NOTICE_TITLES)
def test_notice_titles_match(title):
    assert NOTICE_RE.match(title)


@pytest.mark.parametrize("title", ORDINARY_TITLES)
def test_ordinary_titles_do_not_match(title):
    assert not NOTICE_RE.match(title)


def test_vocabularies_carry_the_notice_value():
    assert "correction_notice" in RECORD_FLAGS
    assert "correction_notice" in EXCLUSION_REASONS


def test_journal_output_rows_are_read_from_the_register():
    assert _has_journal_output(_row("scipost"))
    assert not _has_journal_output(_row("prereview"))
    quantified = [r for r in register.load_platforms() if r.get("register_status") == "quantified"]
    assert sum(1 for r in quantified if _has_journal_output(r)) == 28
    assert _has_journal_output(_row("joss"))
    assert _has_journal_output(_row("wikijournal"))


def _catalogue(doi, title, day="2024-05-01"):
    return {"doi": doi, "doi_original": doi, "title": title, "state": "accepted", "submitted_at": "2024-01-10",
            "published_at": day, "retrieved_at_utc": "2026-11-28T10:00:00Z", "platform_id": "joss",
            "walk_id": "w01", "page": "1", "accepted_attempt": "1", "doi_flag": ""}


def test_catalogue_record_with_a_notice_title_is_flagged_and_not_counted():
    row = _row("joss")
    records = joss_records(row, [
        _catalogue("10.21105/joss.00026", "Correction of gene model annotations improves isoform abundance estimates"),
        _catalogue("10.21105/joss.09001", "Erratum: a package for soil bacteria"),
        _catalogue("10.21105/joss.09002", ""),
    ])
    assert {r["source_record_id"]: r["record_flag"] for r in records} == {
        "10.21105/joss.00026": "", "10.21105/joss.09001": "correction_notice", "10.21105/joss.09002": ""}
    assert records[1]["title"] == "Erratum: a package for soil bacteria"
    state = RowState(row_id="joss", register_status="quantified",
                     primary_scopes={"joss_catalogue/published__all": "complete"})
    analysis = analyse_row(row, state, records, CUTOFF)
    works = {w.work_doi: w for w in analysis.works}
    assert works["10.21105/joss.09001"].decision.exclusion_reason == "correction_notice"
    assert works["10.21105/joss.00026"].included and works["10.21105/joss.09002"].included
    assert analysis.diagnostics["excluded_correction_notice"] == 1


def test_notice_record_is_flagged_and_kept():
    flags = _flags("scipost", [
        _record("10.21468/scipostphys.16.2.057", "The Virasoro minimal string"),
        _record("10.21468/scipostphys.16.2.057-update-1", "Correction: The Virasoro minimal string"),
    ])
    assert flags == {"10.21468/scipostphys.16.2.057": "",
                     "10.21468/scipostphys.16.2.057-update-1": "correction_notice"}


def test_flag_needs_the_journal_article_type():
    flags = _flags("copernicus_interactive_public_peer_review", [
        _record("10.5194/amtd-5-6553-2012", "Correction for a measurement artifact of a photometer",
                record_type="posted-content"),
    ])
    assert flags == {"10.5194/amtd-5-6553-2012": ""}


def test_flag_needs_a_journal_output_row():
    flags = _flags("prereview", [_record("10.5281/zenodo.0000009", "Correction: a title")])
    assert flags == {"10.5281/zenodo.0000009": ""}


@pytest.mark.parametrize("title, expected", [
    ("WITHDRAWN", True), ("  withdrawn  ", True), ("[Withdrawn] Elohim or Elohayim", True),
    ("Withdrawn consent in clinical trials", False), ("[Retracted] Political Transition in Sudan", False),
])
def test_withdrawn_forms(title, expected):
    assert bool(WITHDRAWN_RE.match(title)) is expected


def test_notice_work_is_listed_but_not_counted():
    row = _row("scipost")
    records = work_records(row, [
        _record("10.21468/scipostphys.16.2.057", "The Virasoro minimal string"),
        _record("10.21468/scipostphys.16.2.057-update-1", "Correction: The Virasoro minimal string"),
    ])
    analysis = analyse_row(row, _state("scipost"), records, CUTOFF)
    works = {w.work_doi: w for w in analysis.works}
    notice = works["10.21468/scipostphys.16.2.057-update-1"]
    assert not notice.included and notice.decision.exclusion_reason == "correction_notice"
    assert works["10.21468/scipostphys.16.2.057"].included
    assert analysis.diagnostics["excluded_correction_notice"] == 1
    assert analysis.diagnostics["n_correction_notice_records"] == 1
    assert analysis.diagnostics["n_included"] == 1


def test_work_with_an_ordinary_record_stays_counted():
    row = _row("f1000research")
    records = work_records(row, [
        _record("10.12688/f1000research.99999.1", "An ordinary article", day="2024-03-01"),
        _record("10.12688/f1000research.99999.2", "Correction: An ordinary article", day="2024-06-01"),
    ])
    analysis = analyse_row(row, _state("f1000research"), records, CUTOFF)
    assert [(w.work_doi, w.included) for w in analysis.works] == [("10.12688/f1000research.99999", True)]
