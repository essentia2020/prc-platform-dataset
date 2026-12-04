"""Cross-row pairs of counted works asserted by Crossref relations.

Two counted works of different register rows form a pair when a work record
of one carries a ``has-preprint``, ``is-preprint-of``, ``is-version-of`` or
``has-version`` relation whose DOI target is the other work (its canonical
identifier or one of its work-record DOIs).  A pair is accepted only when it
stands alone: exactly two identifiers linked to each other and to nothing
else, and no row counting both.  Everything else is recorded as a conflict
and left unpaired.  Titles never establish a pair and no external source is
consulted.

Pairs live in this map only.  Canonical identifiers, record files and row
series are unchanged; the deduplicated tables and ``cross_platform_overlap``
read the map through :meth:`CrossRowPairs.key`.  This differs from the
declared preprint/article pairs of D-041, which rewrite the identifier at
normalisation.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping

from .identifiers import IdentifierError, normalise_doi

RELATION_BASIS = {"has-preprint": "has_preprint", "is-preprint-of": "is_preprint_of",
                  "is-version-of": "is_version_of", "has-version": "has_version"}
REASON_SEVERAL = "more than two identifiers linked"
REASON_SAME_ROW = "one row counts both identifiers"


def _bare(value: Any) -> str:
    try:
        return normalise_doi(str(value or ""))
    except IdentifierError:
        return ""


def relation_edges(relation_json: str) -> list[tuple[str, str]]:
    """``(relation type, DOI target)`` for the four pair relations of a stored ``relation_json``."""
    if not relation_json or not any(k in relation_json for k in RELATION_BASIS):
        return []
    try:
        relation = json.loads(relation_json)
    except json.JSONDecodeError:
        return []
    out: list[tuple[str, str]] = []
    if not isinstance(relation, Mapping):
        return out
    for kind in RELATION_BASIS:
        for entry in relation.get(kind) or []:
            if not isinstance(entry, Mapping) or str(entry.get("id-type") or "doi").lower() != "doi":
                continue
            target = _bare(entry.get("id"))
            if target:
                out.append((kind, target))
    return out


@dataclass
class CrossRowPairs:
    _key: dict[str, str] = field(default_factory=dict)        # canonical id -> identifier the pair is counted under
    _partner: dict[str, str] = field(default_factory=dict)    # that identifier -> the other identifier
    _basis: dict[str, list[str]] = field(default_factory=dict)
    conflicts: list[dict[str, Any]] = field(default_factory=list)

    def key(self, canonical_work_id: str) -> str:
        return self._key.get(canonical_work_id, canonical_work_id)

    def partner(self, key: str) -> str:
        return self._partner.get(key, "")

    def basis(self, key: str) -> list[str]:
        return list(self._basis.get(key, ()))

    @property
    def pairs(self) -> list[tuple[str, str, list[str]]]:
        return [(k, self._partner[k], self.basis(k)) for k in sorted(self._partner)]

    def summary(self) -> dict[str, Any]:
        by_basis = Counter("+".join(basis) for _, _, basis in self.pairs)
        return {"n_pairs": len(self._partner), "by_basis": dict(sorted(by_basis.items())),
                "n_conflicts": len(self.conflicts), "conflicts": self.conflicts}


def build_cross_row_pairs(counted: Mapping[str, Iterable[str]],
                          record_ids: Mapping[str, Mapping[str, Iterable[str]]],
                          edges: Mapping[str, Iterable[tuple[str, str, str]]]) -> CrossRowPairs:
    """Pairs among the counted works of a run.

    ``counted``: row id -> canonical identifiers of its counted works.
    ``record_ids``: row id -> canonical identifier -> DOIs of its work records.
    ``edges``: row id -> ``(canonical identifier, relation type, DOI target)`` read from its work records.
    """
    rows_of: dict[str, set[str]] = {}
    for row_id, ids in counted.items():
        for cwid in ids:
            rows_of.setdefault(cwid, set()).add(row_id)
    by_record: dict[str, set[str]] = {}
    for row_id, per_work in record_ids.items():
        for cwid, dois in per_work.items():
            if row_id not in rows_of.get(cwid, ()):
                continue
            for doi in dois:
                bare = _bare(doi)
                if bare:
                    by_record.setdefault(bare, set()).add(cwid)
    links: dict[frozenset, dict[str, set[str]]] = {}
    for row_id, row_edges in edges.items():
        for cwid, kind, target in row_edges:
            if kind not in RELATION_BASIS or row_id not in rows_of.get(cwid, ()):
                continue
            direct = "doi:" + target
            for other in ({direct} if direct in rows_of else by_record.get(target, set())):
                if other == cwid or not any(a != b for a in rows_of[cwid] for b in rows_of[other]):
                    continue                                   # same work, or a link inside one row
                link = links.setdefault(frozenset((cwid, other)), {"basis": set(), "asserting": set()})
                link["basis"].add(RELATION_BASIS[kind])
                link["asserting"].add(cwid)
    parent: dict[str, str] = {}

    def find(x: str) -> str:
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for link_ids in links:
        a, b = sorted(link_ids)
        parent[find(a)] = find(b)
    members: dict[str, set[str]] = {}
    for x in list(parent):
        members.setdefault(find(x), set()).add(x)
    out = CrossRowPairs()
    for link_ids, link in sorted(links.items(), key=lambda kv: sorted(kv[0])):
        a, b = sorted(link_ids)
        reason = ""
        if len(members[find(a)]) > 2:
            reason = REASON_SEVERAL
        elif rows_of[a] & rows_of[b]:
            reason = REASON_SAME_ROW
        if reason:
            out.conflicts.append({"work_ids": [a, b], "basis": sorted(link["basis"]), "reason": reason})
            continue
        key = next(iter(link["asserting"])) if len(link["asserting"]) == 1 else a
        other = b if key == a else a
        out._key[a] = out._key[b] = key
        out._partner[key] = other
        out._basis[key] = sorted(link["basis"])
    return out
