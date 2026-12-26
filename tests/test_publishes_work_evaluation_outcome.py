"""``publishes_work`` and ``evaluation_outcome``: vocabulary, the ``unknown`` rule and presence."""

import pytest
import yaml

from src.common import register


@pytest.fixture(scope="module")
def register_data():
    return yaml.safe_load(register.PLATFORMS_YAML.read_text(encoding="utf-8"))


def test_evaluation_outcome_vocabulary_and_publishes_work_boolean(register_data):
    meta = register_data["register_meta"]
    assert meta["evaluation_outcomes"] == ["binary_mechanistic_rule", "binary_editorial_decision",
                                       "ratings", "narrative", "none", "unknown"]
    assert register.VOCABULARY_FIELDS["evaluation_outcome"] == "evaluation_outcomes"
    for row in register_data["platforms"]:
        assert row["evaluation_outcome"] in meta["evaluation_outcomes"], row["row_id"]
        assert isinstance(row["publishes_work"], bool), row["row_id"]


def test_evaluation_outcome_unknown_requires_provisional(register_data):
    for row in register_data["platforms"]:
        if row["evaluation_outcome"] == "unknown":
            assert row["provisional"] is True, row["row_id"]
    rows = [dict(r) for r in register_data["platforms"]]
    rows[0]["evaluation_outcome"] = "unknown"
    rows[0]["provisional"] = False
    with pytest.raises(register.RegisterError, match="evaluation_outcome 'unknown'"):
        register.validate_platforms(rows, register_data["register_meta"])


def test_both_fields_present_on_every_row(register_data):
    for row in register_data["platforms"]:
        assert "publishes_work" in row, row["row_id"]
        assert "evaluation_outcome" in row, row["row_id"]
    register.validate_platforms(register_data["platforms"], register_data["register_meta"])
