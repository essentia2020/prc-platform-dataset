"""Consistency of the candidate log and the search log; no retrieval or network calls."""

import csv

import yaml

CANDIDATE_COLUMNS = [
    "source_id", "entry", "entry_url", "outcome", "outcome_id",
    "basis", "evidence_url", "checked_on", "note",
]
OUTCOMES = [
    "register_row", "excluded", "covered_by_row",
    "not_candidate", "not_verifiable", "pending",
]
SEARCH_COLUMNS = [
    "source_id", "source", "source_url", "entry_unit", "read_on",
    "read_in_full", "entries_read", *OUTCOMES, "note",
]
NOT_CANDIDATE_BASES = {
    "journal_experiment", "research_study", "proposal", "tool",
    "conventional_journal", "test_records", "supporting_organisation",
    "publisher_journal_reports", "non_review_record",
}


def _read(path):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def _ids(repo_root):
    register = yaml.safe_load((repo_root / "config/platforms.yaml").read_text(encoding="utf-8"))
    excluded = yaml.safe_load((repo_root / "config/excluded_candidates.yaml").read_text(encoding="utf-8"))
    rows = {row["row_id"] for row in register["platforms"]}
    records = {record["candidate_id"]: record for record in excluded["excluded_candidates"]}
    return rows, records


def test_candidate_log_columns_and_vocabularies(repo_root):
    columns, lines = _read(repo_root / "docs/candidate_log.csv")
    assert columns == CANDIDATE_COLUMNS
    assert lines
    seen = set()
    for line in lines:
        label = f"{line['source_id']}: {line['entry']}"
        assert line["outcome"] in OUTCOMES, label
        assert line["source_id"] and line["entry"] and line["entry_url"] and line["evidence_url"], label
        assert len(line["checked_on"]) == 10 and line["checked_on"][4] == "-" and line["checked_on"][7] == "-", label
        key = (line["source_id"], line["entry"])
        assert key not in seen, label
        seen.add(key)
        if line["outcome"] == "not_candidate":
            assert line["basis"] in NOT_CANDIDATE_BASES, label
        elif line["outcome"] == "excluded":
            assert line["basis"] in ("criterion_1", "criterion_2", "criterion_3"), label
        else:
            assert line["basis"] == "", label


def test_candidate_log_identifiers_exist(repo_root):
    rows, records = _ids(repo_root)
    _, lines = _read(repo_root / "docs/candidate_log.csv")
    for line in lines:
        label = f"{line['source_id']}: {line['entry']}"
        ids = [part for part in line["outcome_id"].split(";") if part]
        if line["outcome"] in ("register_row", "covered_by_row"):
            assert ids, label
            assert all(part in rows for part in ids), label
        elif line["outcome"] == "excluded":
            assert len(ids) == 1 and ids[0] in records, label
            assert line["basis"] == f"criterion_{records[ids[0]]['failed_criterion']}", label
        elif line["outcome"] == "pending":
            assert all(records[part]["verification_status"] == "pending" for part in ids), label
        elif line["outcome"] == "not_candidate":
            assert all(part in records for part in ids), label
            if ids:
                assert line["basis"] == "tool", label
        else:
            assert not ids, label


def test_search_log_counters_equal_candidate_log(repo_root):
    columns, sources = _read(repo_root / "docs/search_log.csv")
    assert columns == SEARCH_COLUMNS
    _, lines = _read(repo_root / "docs/candidate_log.csv")
    counted = {}
    for line in lines:
        per_source = counted.setdefault(line["source_id"], dict.fromkeys(OUTCOMES, 0))
        per_source[line["outcome"]] += 1
    ids = [source["source_id"] for source in sources]
    assert len(ids) == len(set(ids))
    assert set(ids) == set(counted)
    for source in sources:
        label = source["source_id"]
        assert source["source"] and source["entry_unit"], label
        assert source["read_in_full"] in ("true", "false"), label
        assert len(source["read_on"]) == 10, label
        counters = {name: int(source[name]) for name in OUTCOMES}
        assert counters == counted[label], label
        assert int(source["entries_read"]) == sum(counters.values()), label
