#!/usr/bin/env python3
"""Offline check of a finished DataCite probe run (no network access).

Reads the raw target pages of one probe run and reports, for one repository:
record roles in the relation graph (container, edition, standalone), the
agreement between publicationYear and the year of the created timestamp,
candidate counts under a cutoff date, and the review families with the
families they review. A review family without any Reviews relation is
followed through its Continues relation, and that basis is reported
separately. Nothing is counted for the register.

Usage::

    python tools/datacite_offline_check.py
    python tools/datacite_offline_check.py --run data/probes/datacite_probe_YYYYMMDDTHHMMSSZ
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BY_REVIEWS, BY_CONTINUES, NO_TARGET = "reviews_relation", "continues_fallback", "no_target"


def find_run(label):
    runs = sorted(p for p in (ROOT / "data" / "probes").glob("datacite_probe_*")
                  if list((p / "raw").glob(f"*_{label}_p*.json")))
    if not runs:
        sys.exit(f"no probe run with raw pages for label {label!r}")
    return runs[-1]


def load(run, label):
    records, files = {}, 0
    for path in sorted((run / "raw").glob(f"*_{label}_p*.json")):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        files += 1
        for rec in doc.get("data") or []:
            records[str(rec.get("id")).lower()] = rec.get("attributes") or {}
    return records, files


def kind(attrs):
    t = attrs.get("types") or {}
    return f"{t.get('resourceTypeGeneral') or ''}/{t.get('resourceType') or ''}"


def targets(attrs, relation):
    return {str(r.get("relatedIdentifier") or "").lower().replace("https://doi.org/", "")
            for r in attrs.get("relatedIdentifiers") or [] if r.get("relationType") == relation}


def table(counter):
    def key(item):
        k = item[0]
        return [str(x) for x in (k if isinstance(k, tuple) else (k,))]
    return [[*(k if isinstance(k, tuple) else (k,)), n] for k, n in sorted(counter.items(), key=key)]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--run", help="probe run directory; default: the newest run holding raw target pages")
    p.add_argument("--label", default="octopus")
    p.add_argument("--cutoff", default="2026-09-30", help="inclusive UTC date applied to the created timestamp")
    a = p.parse_args(argv)
    run = Path(a.run) if a.run else find_run(a.label)
    records, files = load(run, a.label)
    if not records:
        sys.exit(f"no records read from {run}")

    def day(rid):
        return str(records[rid].get("created") or "")[:10]

    def within(d):
        return bool(d) and d <= a.cutoff

    def side(d):
        return "within_cutoff" if within(d) else "after_cutoff"

    roles, role_by_kind, set_field, outside = {}, collections.Counter(), collections.Counter(), collections.Counter()
    for rid, at in records.items():
        has, of = targets(at, "HasVersion"), targets(at, "IsVersionOf")
        role = "edition" if of else ("container" if has else "standalone")
        roles[rid] = role
        role_by_kind[(kind(at), role)] += 1
        set_field[(role, "set" if at.get("version") not in (None, "") else "empty")] += 1
        for rel in ("HasVersion", "IsVersionOf", "IsNewVersionOf", "IsPreviousVersionOf", "Reviews", "IsReviewedBy"):
            for t in targets(at, rel):
                outside[(rel, "inside_repository" if t in records else "outside_repository")] += 1

    def family(rid):
        if roles.get(rid) == "edition":
            parents = sorted(t for t in targets(records[rid], "IsVersionOf") if t in records)
            return parents[0] if parents else rid
        return rid

    editions_per_container, containers_per_edition = collections.Counter(), collections.Counter()
    years, lag, unit = collections.Counter(), collections.Counter(), collections.Counter()
    for rid, at in records.items():
        if roles[rid] == "container":
            editions_per_container[len(targets(at, "HasVersion"))] += 1
        elif roles[rid] == "edition":
            containers_per_edition[len(targets(at, "IsVersionOf"))] += 1
        created, pub = day(rid)[:4], str(at.get("publicationYear") or "")
        years[(roles[rid], pub, created)] += 1
        lag[(roles[rid], "same_year" if pub == created else "different_year")] += 1
        if roles[rid] != "edition":
            group = "peer_review" if kind(at).startswith("PeerReview/") else (
                "problem" if kind(at).endswith("/PROBLEM") else (
                    "other_research" if kind(at).startswith("Other/") else "other_kind"))
            unit[(group, day(rid)[:4], side(day(rid)))] += 1

    # Review families: relations are pooled over the records of one family.
    by_reviews = collections.defaultdict(set)     # review family -> families named by Reviews
    by_continues = collections.defaultdict(set)   # review family -> families named by Continues
    has_reviews_relation, stray = set(), collections.Counter()
    review_fams = set()
    for rid, at in records.items():
        if not kind(at).startswith("PeerReview/"):
            continue
        fam = family(rid)
        review_fams.add(fam)
        for rel, store in (("Reviews", by_reviews), ("Continues", by_continues)):
            for t in targets(at, rel):
                if rel == "Reviews":
                    has_reviews_relation.add(fam)
                if t in records:
                    store[fam].add(family(t))
                else:
                    stray[(rel, "target_outside_repository")] += 1

    basis, reviewed_of = {}, {}
    for fam in review_fams:
        if fam in has_reviews_relation:
            basis[fam], reviewed_of[fam] = BY_REVIEWS, by_reviews[fam]
        elif by_continues[fam]:
            basis[fam], reviewed_of[fam] = BY_CONTINUES, by_continues[fam]
        else:
            basis[fam], reviewed_of[fam] = NO_TARGET, set()
    both = sum(1 for fam in review_fams if fam in has_reviews_relation and by_continues[fam])

    backlinks = set()
    for rid, at in records.items():
        for t in targets(at, "IsReviewedBy"):
            if t in records:
                backlinks.add((family(rid), family(t)))
    forward = {(tf, rf) for rf in review_fams if basis[rf] == BY_REVIEWS for tf in reviewed_of[rf]}

    review_table = collections.Counter()
    for fam in review_fams:
        review_table[(basis[fam], day(fam)[:4], side(day(fam)))] += 1

    first_review, reached_by = {}, collections.defaultdict(set)
    for rf in review_fams:
        for tf in reviewed_of[rf]:
            reached_by[tf].add(basis[rf])
            if tf not in first_review or day(rf) < first_review[tf]:
                first_review[tf] = day(rf)

    def work_basis(tf):
        return BY_REVIEWS if BY_REVIEWS in reached_by[tf] else BY_CONTINUES

    def qualifies(tf):
        return within(day(tf)) and within(first_review[tf])

    reviewed_table, basis_table, order = collections.Counter(), collections.Counter(), collections.Counter()
    for tf in first_review:
        state = "qualifying" if qualifies(tf) else "not_qualifying"
        reviewed_table[(kind(records[tf]), roles[tf], day(tf)[:4], state)] += 1
        basis_table[(work_basis(tf), state)] += 1
        order["review_on_or_after_posting" if first_review[tf] >= day(tf) else "review_before_posting"] += 1

    listing = [
        {"review_family": rf, "review_created": day(rf), "review_role": roles[rf], "basis": basis[rf],
         "reviewed_families": [{"family": tf, "kind": kind(records[tf]), "role": roles[tf], "posted": day(tf)}
                               for tf in sorted(reviewed_of[rf])]}
        for rf in sorted(review_fams)]

    out = {
        "run": str(run), "raw_pages_read": files, "records": len(records), "cutoff": a.cutoff,
        "role_by_kind": table(role_by_kind),
        "role_totals": dict(collections.Counter(roles.values())),
        "role_by_version_field": table(set_field),
        "relation_targets": table(outside),
        "editions_per_container": table(editions_per_container),
        "containers_per_edition": table(containers_per_edition),
        "publication_year_vs_created_year": table(lag),
        "role_publication_year_created_year": table(years),
        "non_edition_records_by_group_created_year_cutoff": table(unit),
        "review_families_total": len(review_fams),
        "review_families_by_basis_created_year_cutoff": table(review_table),
        "review_families_with_both_relations": both,
        "review_relation_targets_outside": table(stray),
        "reviewed_families_total": len(first_review),
        "reviewed_families_qualifying_total": sum(1 for tf in first_review if qualifies(tf)),
        "reviewed_families_by_basis_and_state": table(basis_table),
        "reviewed_families_by_kind_role_posting_year_state": table(reviewed_table),
        "reviewed_families_date_order": dict(order),
        "review_links": {"from_review_side": len(forward), "from_reviewed_side": len(backlinks),
                         "only_from_review_side": len(forward - backlinks),
                         "only_from_reviewed_side": len(backlinks - forward)},
        "review_family_listing": listing,
    }
    path = run / f"{a.label}_offline_check.json"
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
    brief = {k: out[k] for k in ("records", "raw_pages_read", "review_families_total",
                                 "review_families_by_basis_created_year_cutoff",
                                 "review_families_with_both_relations", "reviewed_families_total",
                                 "reviewed_families_qualifying_total", "reviewed_families_by_basis_and_state",
                                 "reviewed_families_by_kind_role_posting_year_state",
                                 "reviewed_families_date_order", "review_links")}
    print(json.dumps(brief, indent=2, ensure_ascii=False))
    print(f"written: {path}")
    return out


if __name__ == "__main__":
    main()
