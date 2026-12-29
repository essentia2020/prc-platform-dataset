"""The machine-readable schema (datapackage.json) agrees with the CSV tables.

Checked for every described table: the file exists, its header equals the
declared fields in order, every non-empty cell has the declared type and,
where given, a declared value, required cells are filled and the primary
key is unique.  Every CSV under reports/tables must be described, every
column carries a description and the package states its version, licence,
contributors and homepage.
"""

from __future__ import annotations

import csv
import datetime
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] if "__file__" in globals() else Path(".")
SCHEMA = "datapackage.json"
TABLES_DIR = "reports/tables"
INTEGER = re.compile(r"-?[0-9]+")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
MAX_REPORTED = 5


def load_schema(root: Path) -> dict:
    return json.loads((root / SCHEMA).read_text(encoding="utf-8"))


def _cell_problem(field: dict, value: str) -> str:
    kind = field["type"]
    constraints = field.get("constraints", {})
    if value == "":
        return "empty but required" if constraints.get("required") else ""
    parsed: object = value
    if kind == "integer":
        if not INTEGER.fullmatch(value):
            return "not an integer: %r" % value
        parsed = int(value)
    elif kind == "boolean":
        if value not in field.get("trueValues", ["true"]) + field.get("falseValues", ["false"]):
            return "not a boolean: %r" % value
    elif kind == "date":
        try:
            if not DATE.fullmatch(value):
                raise ValueError(value)
            datetime.date.fromisoformat(value)
        except ValueError:
            return "not a date: %r" % value
    elif kind != "string":
        return "type %r is not supported by this test" % kind
    allowed = constraints.get("enum")
    if allowed is not None and parsed not in allowed:
        return "value outside the declared list: %r" % value
    return ""


def resource_problems(resource: dict, root: Path) -> list[str]:
    path = root / resource["path"]
    label = resource["path"]
    if not path.is_file():
        return ["%s: file not found" % label]
    fields = resource["schema"]["fields"]
    names = [f["name"] for f in fields]
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    if not rows:
        return ["%s: empty file" % label]
    if rows[0] != names:
        extra = [c for c in rows[0] if c not in names]
        missing = [c for c in names if c not in rows[0]]
        return ["%s: header differs (not declared: %s; not in file: %s; order %s)"
                % (label, extra, missing, "differs" if not extra and not missing else "not compared")]
    out: list[str] = []
    counts: dict[str, int] = {}
    key = resource["schema"].get("primaryKey") or []
    key_index = [names.index(k) for k in key]
    seen: set[tuple[str, ...]] = set()
    for number, row in enumerate(rows[1:], start=2):
        if len(row) != len(names):
            out.append("%s:%d: %d cells, %d expected" % (label, number, len(row), len(names)))
            continue
        for field, value in zip(fields, row):
            problem = _cell_problem(field, value)
            if problem:
                counts[field["name"]] = counts.get(field["name"], 0) + 1
                if counts[field["name"]] <= MAX_REPORTED:
                    out.append("%s:%d: %s: %s" % (label, number, field["name"], problem))
        if key_index:
            value_key = tuple(row[i] for i in key_index)
            if value_key in seen:
                counts["<key>"] = counts.get("<key>", 0) + 1
                if counts["<key>"] <= MAX_REPORTED:
                    out.append("%s:%d: primary key repeated: %r" % (label, number, value_key))
            seen.add(value_key)
    for name, count in sorted(counts.items()):
        if count > MAX_REPORTED:
            out.append("%s: %s: %d problems in all" % (label, name, count))
    return out


def problems(schema: dict, root: Path) -> list[str]:
    out: list[str] = []
    names = [r["name"] for r in schema["resources"]]
    paths = [r["path"] for r in schema["resources"]]
    if len(set(names)) != len(names) or len(set(paths)) != len(paths):
        out.append("resource names or paths are repeated")
    for resource in schema["resources"]:
        out.extend(resource_problems(resource, root))
    described = {p for p in paths if p.startswith(TABLES_DIR + "/")}
    present = {TABLES_DIR + "/" + p.name for p in (root / TABLES_DIR).glob("*.csv")}
    for path in sorted(present - described):
        out.append("%s: table is not described in %s" % (path, SCHEMA))
    return out


def test_schema_agrees_with_tables():
    found = problems(load_schema(ROOT), ROOT)
    assert found == [], "\n".join(found)


def test_schema_describes_register_and_search_logs():
    paths = {r["path"] for r in load_schema(ROOT)["resources"]}
    for required in ("config/platforms.csv", "config/excluded_candidates.csv",
                     "docs/candidate_log.csv", "docs/search_log.csv",
                     "docs/axis2_reading_log.csv",
                     "data/processed/data_quality_log.csv"):
        assert required in paths


def test_every_column_has_a_description():
    missing = ["%s: %s" % (r["path"], f["name"])
               for r in load_schema(ROOT)["resources"] for f in r["schema"]["fields"]
               if not str(f.get("description", "")).strip()]
    assert missing == [], "\n".join(missing)


def test_package_metadata_is_stated():
    schema = load_schema(ROOT)
    assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", schema.get("version", ""))
    assert schema.get("homepage", "").startswith("https://")
    assert schema.get("licenses") and all(item.get("name") and item.get("path") for item in schema["licenses"])
    assert schema.get("contributors") and all(item.get("title") for item in schema["contributors"])


def test_cell_checks_reject_wrong_values():
    integer = {"name": "n", "type": "integer", "constraints": {"required": True}}
    assert _cell_problem(integer, "12") == ""
    assert _cell_problem(integer, "12.0") != ""
    assert _cell_problem(integer, "") != ""
    flag = {"name": "b", "type": "boolean", "trueValues": ["true"], "falseValues": ["false"]}
    assert _cell_problem(flag, "true") == "" and _cell_problem(flag, "True") != ""
    day = {"name": "d", "type": "date"}
    assert _cell_problem(day, "2026-02-28") == "" and _cell_problem(day, "2026-02-30") != ""
    listed = {"name": "s", "type": "string", "constraints": {"enum": ["a", "b"]}}
    assert _cell_problem(listed, "a") == "" and _cell_problem(listed, "c") != ""
    assert _cell_problem(listed, "") == ""
