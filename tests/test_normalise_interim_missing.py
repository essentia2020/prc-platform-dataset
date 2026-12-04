"""The normalisation stage stops when a collected row has no interim file."""

from types import SimpleNamespace

from src.extract.selectors import JOSS_SOURCE
from src.normalise.clean_and_normalise import missing_interim_sources


def _state(scopes, status="complete"):
    return SimpleNamespace(primary_scopes=scopes, cross_check_scopes={}, extraction_status=status)


def _crossref_row(row_id="row_a"):
    return {"row_id": row_id, "extraction_selector": {"crossref": {"role": "primary"}}}


def test_row_with_no_interim_file_is_reported(tmp_path):
    states = {"row_a": _state({"crossref/scope": "complete"})}
    assert missing_interim_sources([_crossref_row()], states, tmp_path) == {
        "row_a": ["crossref_works__row_a.csv", "crossref_peer_reviews__row_a.csv"]}


def test_one_file_of_the_source_is_enough(tmp_path):
    (tmp_path / "crossref_works__row_a.csv").write_text("doi\n", encoding="utf-8")
    states = {"row_a": _state({"crossref/scope": "complete"})}
    assert missing_interim_sources([_crossref_row()], states, tmp_path) == {}


def test_incomplete_and_sourceless_rows_are_not_reported(tmp_path):
    rows = [_crossref_row("row_a"), {"row_id": "row_b"}]
    states = {"row_a": _state({"crossref/scope": "failed"}, status="failed"), "row_b": _state({})}
    assert missing_interim_sources(rows, states, tmp_path) == {}


def test_cross_check_source_is_not_required(tmp_path):
    row = {"row_id": "row_a", "extraction_selector": {"crossref": {"role": "cross_check"}}}
    states = {"row_a": _state({"crossref/scope": "complete"})}
    assert missing_interim_sources([row], states, tmp_path) == {}


def test_catalogue_row_without_its_file_is_reported(tmp_path):
    states = {"joss": _state({f"{JOSS_SOURCE}/published__all": "complete"})}
    assert missing_interim_sources([{"row_id": "joss"}], states, tmp_path) == {
        "joss": ["joss_catalogue_works__joss.csv"]}


def _typed_row(record_types, **extra):
    return {"row_id": "row_a", "extraction_selector": {"crossref": {"record_types": record_types, **extra}}}


def _complete():
    return {"row_a": _state({"crossref/scope": "complete"})}


def test_works_file_alone_is_not_enough_when_reviews_are_collected(tmp_path):
    (tmp_path / "crossref_works__row_a.csv").write_text("doi\n", encoding="utf-8")
    row = _typed_row(["journal-article", "peer-review"])
    assert missing_interim_sources([row], _complete(), tmp_path) == {"row_a": ["crossref_peer_reviews__row_a.csv"]}


def test_reviews_file_alone_is_not_enough_when_works_are_collected(tmp_path):
    (tmp_path / "crossref_peer_reviews__row_a.csv").write_text("doi\n", encoding="utf-8")
    row = _typed_row(["posted-content", "peer-review"])
    assert missing_interim_sources([row], _complete(), tmp_path) == {"row_a": ["crossref_works__row_a.csv"]}


def test_both_files_present_pass(tmp_path):
    for name in ("crossref_works__row_a.csv", "crossref_peer_reviews__row_a.csv"):
        (tmp_path / name).write_text("doi\n", encoding="utf-8")
    assert missing_interim_sources([_typed_row(["journal-article", "peer-review"])], _complete(), tmp_path) == {}


def test_row_of_reviews_only_needs_no_works_file(tmp_path):
    (tmp_path / "crossref_peer_reviews__row_a.csv").write_text("doi\n", encoding="utf-8")
    assert missing_interim_sources([_typed_row(["peer-review"])], _complete(), tmp_path) == {}


def test_row_of_works_only_needs_no_reviews_file(tmp_path):
    (tmp_path / "crossref_works__row_a.csv").write_text("doi\n", encoding="utf-8")
    assert missing_interim_sources([_typed_row(["journal-article"])], _complete(), tmp_path) == {}


def test_evaluation_record_types_require_the_reviews_file(tmp_path):
    (tmp_path / "crossref_works__row_a.csv").write_text("doi\n", encoding="utf-8")
    row = _typed_row(["journal-article"], evaluation_record_types=["journal-article"])
    assert missing_interim_sources([row], _complete(), tmp_path) == {"row_a": ["crossref_peer_reviews__row_a.csv"]}
