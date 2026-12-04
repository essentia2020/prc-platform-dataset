"""Source ``wikiversity``: vocabulary, selector requirement, scope and configuration."""

from __future__ import annotations

import copy

import pytest
import yaml

from src.common import register
from src.common.config import load_sources_config
from src.extract.selectors import WIKIVERSITY_LIST_SCOPE_ID, SelectorError, wikiversity_scopes

BLOCK = {"api_url": "https://en.wikiversity.org/w/api.php",
         "review_template": "Template:Review",
         "journals": ["WikiJournal of Medicine", "WikiJournal of Science", "WikiJournal of Humanities"],
         "excluded_page_prefixes": ["WikiJournal Preprints", "WikiJournal User Group"],
         "doi_prefix": "10.15347",
         "doi_regex": r"^10\.15347/wj[a-z]/\d{4}\.\d{3}(?:\.\d+)?$"}


@pytest.fixture(scope="module")
def register_data():
    return yaml.safe_load(register.PLATFORMS_YAML.read_text(encoding="utf-8"))


def _row(register_data, **changes):
    row = copy.deepcopy(register.platforms_by_row_id(register_data["platforms"])["wikijournal"])
    row.update(changes)
    return row


def _scope(register_data, **block_changes):
    block = {**copy.deepcopy(BLOCK), **block_changes}
    return wikiversity_scopes([_row(register_data, data_source="wikiversity",
                                    extraction_selector={"wikiversity": block})])[0]


def test_vocabulary_and_selector_requirement(register_data):
    assert "wikiversity" in register_data["register_meta"]["data_sources"]
    assert register.SELECTOR_REQUIREMENTS["wikiversity"] == ("wikiversity",)


def test_validator_requires_the_selector_block(register_data):
    rows = copy.deepcopy(register_data["platforms"])
    for row in rows:
        if row["row_id"] == "wikijournal":
            row["data_source"] = "wikiversity"
            row["extraction_selector"] = {"none": {"reason": "x"}}
    with pytest.raises(register.RegisterError, match="extraction_selector.wikiversity"):
        register.validate_platforms(rows, register_data["register_meta"])


def test_the_register_block_equals_the_tested_block(register_data):
    block = _row(register_data)["extraction_selector"]["wikiversity"]
    assert {key: block[key] for key in BLOCK} == BLOCK


def test_scope_needs_data_source_and_block(register_data):
    scope = _scope(register_data)
    assert (scope.row_id, scope.scope_id, scope.role) == ("wikijournal", WIKIVERSITY_LIST_SCOPE_ID, "primary")
    assert scope.doi_matches("10.15347/wjh/2019.004")
    assert scope.doi_matches("10.15347/wjm/2020.001.2")
    assert not scope.doi_matches("10.15347/wjm/2023.xxx")
    assert not scope.doi_matches("10.15347/wjs/2024.002.ja")
    assert not scope.doi_matches("10.21105/joss.00026")


def test_block_on_a_row_with_another_data_source_is_inert(register_data):
    row = _row(register_data, data_source="none", extraction_selector={"wikiversity": copy.deepcopy(BLOCK)})
    assert wikiversity_scopes([row]) == []


def test_work_page_of_a_discussion_page(register_data):
    scope = _scope(register_data)
    assert scope.work_page("Talk:WikiJournal of Science/Pentagram map") == "WikiJournal of Science/Pentagram map"
    assert scope.work_page("Talk:WikiJournal of Medicine/A/B") == "WikiJournal of Medicine/A/B"
    assert scope.work_page("Talk:WikiJournal Preprints/Surface tension") is None
    assert scope.work_page("Talk:WikiJournal User Group/Peer reviewers") is None


@pytest.mark.parametrize("title, message", [
    ("WikiJournal of Science/Pentagram map", "not a discussion page"),
    ("Talk:WikiJournal of PPB/Some article", "does not name"),
    ("Talk:WikiJournal of Science", "names no article"),
    ("Talk:WikiJournal of Science/", "names no article"),
])
def test_foreign_or_malformed_page_is_an_error(register_data, title, message):
    with pytest.raises(SelectorError, match=message):
        _scope(register_data).work_page(title)


@pytest.mark.parametrize("missing", ["api_url", "review_template", "journals", "doi_prefix", "doi_regex"])
def test_incomplete_selector_is_an_error(register_data, missing):
    block = {k: v for k, v in BLOCK.items() if k != missing}
    row = _row(register_data, data_source="wikiversity", extraction_selector={"wikiversity": block})
    with pytest.raises(SelectorError, match=missing):
        wikiversity_scopes([row])


def test_a_journal_cannot_be_an_excluded_prefix(register_data):
    with pytest.raises(SelectorError, match="excluded_page_prefixes"):
        _scope(register_data, excluded_page_prefixes=["WikiJournal of Science"])


def test_two_rows_cannot_declare_the_source(register_data):
    first = _row(register_data, data_source="wikiversity", extraction_selector={"wikiversity": copy.deepcopy(BLOCK)})
    second = dict(first, row_id="wikijournal_copy")
    with pytest.raises(SelectorError, match="more than one row"):
        wikiversity_scopes([first, second])


def test_source_is_declared_with_its_three_services():
    source = load_sources_config()["sources"]["wikiversity"]
    assert source["base_url"] == "https://en.wikiversity.org"
    assert "{template}" in source["query_templates"]["review_pages"]
    assert "{titles}" in source["query_templates"]["item_ids"]
    assert source["pagination"]["page_limit"] == 500 and source["pagination"]["titles_per_request"] == 20
    assert "{ids}" in source["wikidata"]["url_template"] and source["wikidata"]["doi_property"] == "P356"
    assert "{doi_prefix}" in source["crossref"]["url_template"] and "{cursor}" in source["crossref"]["url_template"]
    for key in ("licence", "rate_limit", "coverage_limits", "reproducibility"):
        assert source[key]
