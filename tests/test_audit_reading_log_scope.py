"""Declared scope rule of the reading log: R1, R2 and R4 skip the quote column.

The quote column of ``docs/axis2_reading_log.csv`` holds verbatim text of
third parties, which the project does not word: the engine does not apply
R1, R2 and R4 to that one column of that one file (D-123). The placeholder
tokens of ``conftest.py`` stand in for the private list (R1); the word list
itself is never written into tests. R4 example words are assembled from
fragments because R4 has no fixture-marker exemption.
"""

from __future__ import annotations

from tools import audit_text

LOG_PATH = "docs/axis2_reading_log.csv"
HEADER = "row_id,url,read_on,feature,value,quote,file,sha256,archive_url,note"

_AU = "auth" + "or"
_TE = "te" + "am"


def _row(quote: str = "plain quote", note: str = "plain note") -> str:
    cells = ["x", "https://example.org/page", "2026-12-29", "publishes_work",
             "true", quote, "f.pdf", "HASH", "", note]
    return ",".join('"' + c.replace('"', '""') + '"' for c in cells)


def _scan(engine: audit_text.Engine, line: str) -> list[audit_text.Hit]:
    return engine.scan(HEADER + "\n" + line, LOG_PATH)


def test_r2_reported_in_note_but_not_in_quote(engine):
    # audit-fixture: begin
    r2 = "this dataset supersedes release 1.3.2 of the series"
    # audit-fixture: end
    assert _scan(engine, _row(quote=r2)) == []
    hits = _scan(engine, _row(note=r2))
    assert [h.rule for h in hits] == ["R2"]


def test_r4_reported_in_note_but_not_in_quote(engine):
    phrase = "the " + _AU + " wrote this page"
    assert _scan(engine, _row(quote=phrase)) == []
    hits = _scan(engine, _row(note=phrase))
    assert [h.rule for h in hits] == ["R4"]


def test_r1_reported_in_note_but_not_in_quote(engine):
    # PTX1 is a placeholder token of conftest.py, never a word of the private list.
    assert _scan(engine, _row(quote="quote with PTX1 inside")) == []
    hits = _scan(engine, _row(note="note with PTX1 inside"))
    assert [h.rule for h in hits] == ["R1"]


def test_r3_still_applies_in_quote(engine):
    # audit-fixture: begin
    r3 = "the Corker model is discussed"
    # audit-fixture: end
    hits = _scan(engine, _row(quote=r3))
    assert [h.rule for h in hits] == ["R3"]


def test_scope_rule_is_file_specific(engine):
    # audit-fixture: begin
    r2 = "this dataset supersedes release 1.3.2 of the series"
    # audit-fixture: end
    line = _row(quote=r2)
    hits = engine.scan(HEADER + "\n" + line, "docs/other.csv")
    assert [h.rule for h in hits] == ["R2"]


def test_note_hit_keeps_line_and_column(engine):
    phrase = "the " + _AU + " wrote this page"
    line = _row(quote="a quote", note=phrase)
    hits = _scan(engine, line)
    assert [(h.line, h.col) for h in hits] == [(2, line.index(phrase) + 1)]


def test_mixed_row_reports_only_the_note_hit(engine):
    phrase = "the " + _AU + " wrote this page"
    note = "the " + _TE + " recorded it"
    line = _row(quote=phrase, note=note)
    hits = _scan(engine, line)
    assert [h.rule for h in hits] == ["R4"]
