"""Source ``joss_catalogue``: vocabulary, selector requirement, scope and configuration."""

from __future__ import annotations

import copy

import pytest
import yaml

from src.common import register
from src.common.config import load_sources_config
from src.extract.selectors import JOSS_SCOPE_ID, SelectorError, joss_scopes

BLOCK = {"catalogue_url": "https://joss.theoj.org/papers/published.json",
         "doi_regex": r"^10\.21105/joss\.\d{5}$"}


@pytest.fixture(scope="module")
def register_data():
    return yaml.safe_load(register.PLATFORMS_YAML.read_text(encoding="utf-8"))


def _joss_row(register_data, **changes):
    row = copy.deepcopy(register.platforms_by_row_id(register_data["platforms"])["joss"])
    row.update(changes)
    return row


def test_vocabulary_and_selector_requirement(register_data):
    assert "joss_catalogue" in register_data["register_meta"]["data_sources"]
    assert register.SELECTOR_REQUIREMENTS["joss_catalogue"] == ("joss_catalogue",)


def test_validator_requires_the_selector_block(register_data):
    rows = copy.deepcopy(register_data["platforms"])
    for row in rows:
        if row["row_id"] == "joss":
            row["data_source"] = "joss_catalogue"
            row["extraction_selector"] = {"none": {"reason": "x"}}
    with pytest.raises(register.RegisterError, match="extraction_selector.joss_catalogue"):
        register.validate_platforms(rows, register_data["register_meta"])


def test_scope_needs_data_source_and_block(register_data):
    row = _joss_row(register_data, data_source="joss_catalogue", extraction_selector={"joss_catalogue": dict(BLOCK)})
    scopes = joss_scopes([row])
    assert [(s.row_id, s.scope_id, s.role) for s in scopes] == [("joss", JOSS_SCOPE_ID, "primary")]
    assert scopes[0].doi_matches("10.21105/joss.00026")
    assert not scopes[0].doi_matches("10.21105/jose.00026")
    assert not scopes[0].doi_matches("10.21105/joss.00026.v2")


def test_block_on_a_row_with_another_data_source_is_inert(register_data):
    row = _joss_row(register_data, data_source="none", extraction_selector={"joss_catalogue": dict(BLOCK)})
    assert joss_scopes([row]) == []


def test_the_register_row_is_counted_from_the_catalogue():
    scopes = joss_scopes(register.load_platforms())
    assert [(s.row_id, s.scope_id, s.role) for s in scopes] == [("joss", JOSS_SCOPE_ID, "primary")]
    row = register.platforms_by_row_id(register.load_platforms())["joss"]
    assert row["register_status"] == "quantified" and row["counting_event_date_field"] == "published_at"
    assert row["extraction_selector"]["joss_catalogue"]["catalogue_url"] == BLOCK["catalogue_url"]
    assert row["extraction_selector"]["joss_catalogue"]["doi_regex"] == BLOCK["doi_regex"]


@pytest.mark.parametrize("missing", ["catalogue_url", "doi_regex"])
def test_incomplete_selector_is_an_error(register_data, missing):
    block = {k: v for k, v in BLOCK.items() if k != missing}
    row = _joss_row(register_data, data_source="joss_catalogue", extraction_selector={"joss_catalogue": block})
    with pytest.raises(SelectorError, match=missing):
        joss_scopes([row])


def test_two_rows_cannot_declare_the_catalogue(register_data):
    first = _joss_row(register_data, data_source="joss_catalogue", extraction_selector={"joss_catalogue": dict(BLOCK)})
    second = dict(first, row_id="joss_copy")
    with pytest.raises(SelectorError, match="more than one row"):
        joss_scopes([first, second])


def test_source_is_declared_with_page_numbered_requests():
    source = load_sources_config()["sources"]["joss_catalogue"]
    assert source["base_url"] == "https://joss.theoj.org"
    assert "{page}" in source["query_templates"]["published_page"]
    assert source["pagination"]["page_size"] == 20 and source["pagination"]["first_page"] == 1
    for key in ("licence", "rate_limit", "coverage_limits", "reproducibility"):
        assert source[key]
