"""S8: the checksum file of the repository against a release archive at a given path.

Set ``PRC_RELEASE_ARCHIVE`` to the ZIP file to run the comparison; without it
that test is skipped. The checksum file is the one under ``reports/`` whose
``# archive:`` line names the ZIP file. The other tests build small synthetic
archives and need nothing outside the temporary directory.
"""
from __future__ import annotations

import hashlib
import os
import re
import zipfile
from pathlib import Path

import pytest

ARCHIVE_ENV = "PRC_RELEASE_ARCHIVE"
REPORTS = Path(__file__).resolve().parents[1] / "reports"
INNER_SUMS = "SHA256SUMS.txt"
HEX = re.compile(r"[0-9a-f]{64}")
SHOWN = 5


def _digest(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            sha.update(block)
    return sha.hexdigest()


def _sum_lines(text: str, label: str, problems: list[str]) -> dict[str, str]:
    sums: dict[str, str] = {}
    for line in text.splitlines():
        if not line or line.startswith("#"):
            continue
        value, sep, name = line.partition("  ")
        if not sep or not HEX.fullmatch(value) or not name:
            problems.append(f"{label}: malformed line {line[:80]!r}")
        elif name in sums:
            problems.append(f"{label}: {name} listed twice")
        else:
            sums[name] = value
    return sums


def _some(names) -> str:
    names = sorted(names)
    return ", ".join(names[:SHOWN]) + (f" and {len(names) - SHOWN} more" if len(names) > SHOWN else "")


def checksum_file_for(archive_name: str, reports: Path = REPORTS) -> Path | None:
    """The ``*.sha256`` file under ``reports`` whose first line names the archive."""
    for path in sorted(reports.glob("*.sha256")):
        first = path.read_text(encoding="utf-8").split("\n", 1)[0]
        if first == f"# archive: {archive_name}":
            return path
    return None


def compare(archive: Path, checksum_file: Path) -> list[str]:
    """Every difference between the archive and its checksum file; empty when they agree."""
    problems: list[str] = []
    listed = _sum_lines(checksum_file.read_text(encoding="utf-8"), checksum_file.name, problems)
    if archive.name not in listed:
        return problems + [f"{checksum_file.name} has no line for {archive.name}"]
    expected_archive = listed.pop(archive.name)
    actual_archive = _digest(archive)
    if actual_archive != expected_archive:
        problems.append(f"archive digest {actual_archive} differs from the listed {expected_archive}")
    with zipfile.ZipFile(archive) as bundle:
        names = bundle.namelist()
        if len(names) != len(set(names)):
            problems.append("archive holds a member name twice")
        members = set(names) - {INNER_SUMS}
        if set(listed) - members:
            problems.append(f"listed but not in the archive: {_some(set(listed) - members)}")
        if members - set(listed):
            problems.append(f"in the archive but not listed: {_some(members - set(listed))}")
        changed = []
        for name in sorted(members & set(listed)):
            sha = hashlib.sha256()
            with bundle.open(name) as handle:
                for block in iter(lambda: handle.read(1 << 20), b""):
                    sha.update(block)
            if sha.hexdigest() != listed[name]:
                changed.append(name)
        if changed:
            problems.append(f"content differs from the listed digest: {_some(changed)}")
        if INNER_SUMS not in names:
            problems.append(f"archive has no {INNER_SUMS}")
        else:
            inner = _sum_lines(bundle.read(INNER_SUMS).decode("utf-8"), INNER_SUMS, problems)
            if inner != listed:
                differing = {n for n in set(inner) | set(listed) if inner.get(n) != listed.get(n)}
                problems.append(f"{INNER_SUMS} differs from {checksum_file.name}: {_some(differing)}")
    return problems


def test_repository_checksums_equal_the_archive():
    location = os.environ.get(ARCHIVE_ENV, "").strip()
    if not location:
        pytest.skip(f"{ARCHIVE_ENV} is not set")
    archive = Path(location)
    assert archive.is_file(), f"{ARCHIVE_ENV} does not name a file: {archive}"
    checksum_file = checksum_file_for(archive.name)
    assert checksum_file is not None, f"no checksum file under reports/ names {archive.name}"
    problems = compare(archive, checksum_file)
    assert not problems, "\n".join(problems)


# ----------------------------------------------------------- synthetic archives
PAYLOAD = {"data/processed/works.csv": b"doi\n10.1234/example\n", "data/interim/.gitkeep": b"",
           "data/manifests/run.json": b"{}\n"}


def _sums(payload: dict[str, bytes]) -> str:
    return "".join(f"{hashlib.sha256(body).hexdigest()}  {name}\n" for name, body in sorted(payload.items()))


def _build(tmp_path: Path, payload=None, inner=None, listed=None, archive_digest=None):
    payload = PAYLOAD if payload is None else payload
    archive = tmp_path / "synthetic.zip"
    with zipfile.ZipFile(archive, "w") as bundle:
        for name, body in sorted(payload.items()):
            bundle.writestr(name, body)
        if inner is not False:
            bundle.writestr(INNER_SUMS, _sums(payload) if inner is None else inner)
    reports = tmp_path / "reports"
    reports.mkdir()
    checksum_file = reports / "synthetic.sha256"
    checksum_file.write_text(f"# archive: {archive.name}\n# zenodo_doi: pending\n"
                             + _sums(PAYLOAD if listed is None else listed)
                             + f"{archive_digest or _digest(archive)}  {archive.name}\n", encoding="utf-8")
    return archive, checksum_file


def test_agreeing_archive_has_no_difference(tmp_path):
    archive, checksum_file = _build(tmp_path)
    assert compare(archive, checksum_file) == []
    assert checksum_file_for(archive.name, checksum_file.parent) == checksum_file
    assert checksum_file_for("another.zip", checksum_file.parent) is None


def test_changed_member_is_reported(tmp_path):
    archive, checksum_file = _build(tmp_path, payload={**PAYLOAD, "data/processed/works.csv": b"doi\n"},
                                    inner=_sums(PAYLOAD))
    problems = compare(archive, checksum_file)
    assert any("content differs" in p and "data/processed/works.csv" in p for p in problems)


def test_missing_and_unlisted_members_are_reported(tmp_path):
    payload = {k: v for k, v in PAYLOAD.items() if k != "data/manifests/run.json"}
    payload["data/processed/extra.csv"] = b"x\n"
    archive, checksum_file = _build(tmp_path, payload=payload)
    problems = compare(archive, checksum_file)
    assert any("listed but not in the archive: data/manifests/run.json" in p for p in problems)
    assert any("in the archive but not listed: data/processed/extra.csv" in p for p in problems)


def test_archive_digest_is_compared(tmp_path):
    archive, checksum_file = _build(tmp_path, archive_digest="0" * 64)
    assert any(p.startswith("archive digest") for p in compare(archive, checksum_file))


def test_inner_sums_must_equal_the_checksum_file(tmp_path):
    archive, checksum_file = _build(tmp_path, inner=_sums({**PAYLOAD, "data/interim/.gitkeep": b"x"}))
    assert any(p.startswith(f"{INNER_SUMS} differs") for p in compare(archive, checksum_file))
    other = tmp_path / "second"
    other.mkdir()
    archive, checksum_file = _build(other, inner=False)
    assert f"archive has no {INNER_SUMS}" in compare(archive, checksum_file)


def test_malformed_and_repeated_lines_are_reported(tmp_path):
    archive, checksum_file = _build(tmp_path)
    text = checksum_file.read_text(encoding="utf-8")
    first = _sums(PAYLOAD).splitlines()[0]
    checksum_file.write_text(text + "not a checksum line\n" + first + "\n", encoding="utf-8")
    problems = compare(archive, checksum_file)
    assert any("malformed line" in p for p in problems) and any("listed twice" in p for p in problems)
