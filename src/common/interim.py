"""Interim CSV layer (``data/interim/``, outside Git).

Column lists follow docs/data_dictionary.md §4.  Files are written whole,
from a *complete* walk only; a failed or incomplete walk writes nothing.
"""

from __future__ import annotations

import csv
import os
from pathlib import Path
from typing import Iterable, Mapping

DEFAULT_INTERIM_ROOT = Path("data") / "interim"
INTERIM_ROOT_ENV = "PRC_INTERIM_ROOT"

CROSSREF_WORK_COLUMNS = [
    "doi", "doi_original", "type", "title", "prefix", "member", "container_title",
    "created", "deposited", "indexed", "issued", "posted", "published_online", "published_print",
    "relation_is_review_of", "relation_json", "retrieved_at_utc", "platform_id", "walk_id", "page", "accepted_attempt",
    "attribution_basis", "included", "exclusion_reason", "doi_flag",
]
CROSSREF_REVIEW_COLUMNS = CROSSREF_WORK_COLUMNS + ["target_id_raw", "target_id_type", "target_flag",
                                                  "target_relation_type", "asserted_by", "target_doi_flag"]
SCIETY_EVALUATION_COLUMNS = [
    "group_id", "group_name", "docmap_id", "evaluation_index", "evaluated_work_doi", "evaluation_id",
    "evaluation_url", "evaluation_doi", "evaluation_date", "evaluation_type", "retrieved_at_utc",
    "platform_id", "walk_id", "page", "accepted_attempt",
]
# One line per record of the catalogue of published papers; dates are UTC calendar days.
JOSS_WORK_COLUMNS = [
    "doi", "doi_original", "title", "state", "submitted_at", "published_at", "retrieved_at_utc",
    "platform_id", "walk_id", "page", "accepted_attempt", "doi_flag",
]
# One line per reviewed work of the journals of a row counted from Wikiversity.  ``dois`` holds every DOI
# stated by the Wikidata item; ``doi`` and ``issued`` come from the Crossref record chosen among them, and
# ``issued`` keeps the precision of that record (YYYY, YYYY-MM or YYYY-MM-DD).  Only ``state`` = matched is counted.
WIKIVERSITY_WORK_COLUMNS = [
    "page_title", "journal", "item_id", "dois", "doi", "doi_original", "title", "state", "issued",
    "retrieved_at_utc", "platform_id", "walk_id", "page", "accepted_attempt", "doi_flag",
]


def resolve_interim_root(explicit: str | os.PathLike[str] | None = None) -> Path:
    if explicit:
        return Path(explicit)
    env = os.environ.get(INTERIM_ROOT_ENV)
    return Path(env) if env else DEFAULT_INTERIM_ROOT


def write_csv(path: Path, columns: list[str], rows: Iterable[Mapping[str, object]]) -> int:
    """Write ``rows`` atomically; returns the number of data rows."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    count = 0
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="raise", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({c: ("" if row.get(c) is None else row.get(c)) for c in columns})
            count += 1
    os.replace(tmp, path)
    return count


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))
