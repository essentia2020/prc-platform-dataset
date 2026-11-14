#!/usr/bin/env python3
"""Read-only DataCite REST API probe for the PRC platform dataset (pre-decision).

GET requests only. Nothing is written inside the repository unless --out points there.
Every response is stored unmodified with its SHA-256 before it is parsed.
"""
import argparse, collections, csv, datetime as dt, hashlib, json, os, re, sys, time
import http.client
import urllib.error, urllib.parse, urllib.request

API = "https://api.datacite.org"
CUTOFF = "2026-09-30"
REVIEW_REL = {"Reviews", "IsReviewedBy"}
VERSION_REL = {"IsNewVersionOf", "IsPreviousVersionOf", "IsVersionOf", "HasVersion"}


class Store:
    def __init__(self, root, mailto, pause, timeout):
        self.root, self.mailto, self.pause, self.timeout, self.n = root, mailto, pause, timeout, 0
        os.makedirs(os.path.join(root, "raw"), exist_ok=False)
        self.manifest = os.path.join(root, "requests.jsonl")

    def get(self, label, url):
        self.n += 1
        req = urllib.request.Request(url, headers={
            "Accept": "application/vnd.api+json",
            "User-Agent": f"prc-platform-dataset-probe (mailto:{self.mailto})"})
        body, status, err = b"", None, None
        for attempt in range(1, 5):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as r:
                    body, status = r.read(), r.status
                break
            except urllib.error.HTTPError as e:
                status, body, err = e.code, e.read(), str(e)
                if e.code == 429 or e.code >= 500:
                    wait = int(e.headers.get("Retry-After") or 0) or 5 * attempt
                    time.sleep(wait)
                    continue
                break
            except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException) as e:
                status, body, err = None, b"", f"{type(e).__name__}: {e}"
                time.sleep(5 * attempt)
        name = f"{self.n:04d}_{label}.json"
        with open(os.path.join(self.root, "raw", name), "xb") as f:
            f.write(body)
        rec = {"n": self.n, "label": label, "url": url, "status": status, "attempts": attempt,
               "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "file": name,
               "retrieved_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
               "error": err if status != 200 else None}
        with open(self.manifest, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        time.sleep(self.pause)
        if status != 200:
            return None, rec
        try:
            return json.loads(body), rec
        except ValueError:
            rec["error"] = "invalid JSON"
            return None, rec


def url(path, **params):
    return f"{API}{path}?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)


def facet_probe(store, label, **params):
    params.update({"page[size]": 0, "disable-facets": "false"})
    u = url("/dois", **params)
    doc, rec = store.get(label, u)
    out = {"url": u, "status": rec["status"], "error": rec["error"]}
    if doc:
        meta = doc.get("meta", {})
        out["total"] = meta.get("total")
        for k in ("states", "resourceTypes", "published", "created", "registered",
                  "clients", "prefixes", "providers", "schemaVersions"):
            if k in meta:
                out[k] = meta[k]
    return out


def walk(store, label, max_pages, page_size, **params):
    sizes, size = [], page_size
    while size >= 25:
        sizes.append(size)
        size //= 2
    records, first_total, pages, seen_urls, stop, used, last_error, tried = [], None, 0, set(), None, None, None, []
    u = None
    for size in sizes or [page_size]:
        tried.append(size)
        first = dict(params)
        first.update({"page[cursor]": 1, "page[size]": size})
        doc, rec = store.get(f"{label}_p1_size{size}", url("/dois", **first))
        if doc is not None:
            used = size
            break
        last_error = {"status": rec["status"], "error": rec["error"], "attempts": rec["attempts"]}
    if used is None:
        stop = "first_page_failed_at_every_page_size"
    while used is not None:
        pages += 1
        if first_total is None:
            first_total = doc.get("meta", {}).get("total")
        data = doc.get("data") or []
        records.extend(data)
        if not data:
            stop = "empty_page"; break
        u = (doc.get("links") or {}).get("next")
        if not u:
            stop = "no_next_link"; break
        if u in seen_urls:
            stop = "repeated_next_url"; break
        if pages >= max_pages:
            stop = "page_cap"; break
        seen_urls.add(u)
        doc, rec = store.get(f"{label}_p{pages + 1}", u)
        if doc is None:
            last_error = {"status": rec["status"], "error": rec["error"], "attempts": rec["attempts"]}
            stop = f"request_failed_on_page_{pages + 1}"; break
    ids = [r.get("id") for r in records]
    info = {"pages": pages, "page_size_used": used, "page_sizes_tried": tried, "first_page_total": first_total,
            "records_accepted": len(records), "distinct_ids": len(set(ids)), "stop_reason": stop,
            "last_error": last_error,
            "complete": stop in ("empty_page", "no_next_link") and first_total == len(set(ids)) == len(records)}
    return records, info


def precision(s):
    s = (s or "").strip()
    for name, pat in (("day", r"\d{4}-\d{2}-\d{2}"), ("month", r"\d{4}-\d{2}"), ("year", r"\d{4}")):
        if re.fullmatch(pat, s):
            return name
    if re.match(r"\d{4}-\d{2}-\d{2}T", s):
        return "timestamp"
    return "range_or_other" if s else "empty"


def tabulate(records):
    C = collections.Counter
    types, type_year, dates, rels, versions, hosts, states = C(), C(), C(), C(), C(), C(), C()
    name_types, creators, created_year, issued_prec_by_type = C(), C(), C(), C()
    flags = C()
    samples = collections.defaultdict(list)
    for r in records:
        a = r.get("attributes") or {}
        t = a.get("types") or {}
        key = (t.get("resourceTypeGeneral") or "", t.get("resourceType") or "")
        types[key] += 1
        type_year[key + (a.get("publicationYear"),)] += 1
        states[a.get("state")] += 1
        created_year[(a.get("created") or "")[:4]] += 1
        versions[str(a.get("version"))] += 1
        hosts[urllib.parse.urlparse(a.get("url") or "").netloc] += 1
        issued = [d for d in (a.get("dates") or []) if d.get("dateType") == "Issued"]
        for d in a.get("dates") or []:
            dates[(d.get("dateType") or "", precision(d.get("date")))] += 1
        ip = precision(issued[0].get("date")) if issued else "no_issued_date"
        issued_prec_by_type[key + (ip,)] += 1
        flags["has_issued_day_precision"] += ip in ("day", "timestamp")
        flags["published_attribute_not_null"] += a.get("published") is not None
        flags["created_after_cutoff"] += (a.get("created") or "")[:10] > CUTOFF
        flags["issued_after_cutoff_day_precision"] += ip in ("day", "timestamp") and issued[0]["date"][:10] > CUTOFF
        rl = a.get("relatedIdentifiers") or []
        kinds = {x.get("relationType") for x in rl}
        flags["has_any_relation"] += bool(rl)
        flags["has_review_relation"] += bool(kinds & REVIEW_REL)
        flags["has_version_relation"] += bool(kinds & VERSION_REL)
        flags["versionCount_gt0"] += (a.get("versionCount") or 0) > 0
        flags["versionOfCount_gt0"] += (a.get("versionOfCount") or 0) > 0
        for x in rl:
            rels[(key[0], key[1], x.get("relationType") or "", x.get("relatedIdentifierType") or "",
                  x.get("resourceTypeGeneral") or "")] += 1
        cr = a.get("creators") or []
        name_types[(cr[0].get("nameType") if cr else "no_creator") or "unspecified"] += 1
        if cr:
            creators[cr[0].get("name") or ""] += 1
        if len(samples[key]) < 5:
            ti = a.get("titles") or [{}]
            samples[key].append({"doi": a.get("doi"), "title": (ti[0].get("title") or "")[:120],
                                 "url": a.get("url"), "issued": issued[0].get("date") if issued else None,
                                 "created": a.get("created"), "version": a.get("version"),
                                 "relations": sorted(k for k in kinds if k)})
    return {"n": len(records), "flags": dict(flags), "states": dict(states),
            "types": sorted(([*k, v] for k, v in types.items()), key=lambda x: -x[-1]),
            "type_year": sorted(([*k, v] for k, v in type_year.items()), key=lambda x: (x[0], x[1], str(x[2]))),
            "issued_precision_by_type": sorted(([*k, v] for k, v in issued_prec_by_type.items()), key=str),
            "dates": sorted(([*k, v] for k, v in dates.items()), key=str),
            "relations": sorted(([*k, v] for k, v in rels.items()), key=lambda x: -x[-1]),
            "versions": versions.most_common(15), "url_hosts": hosts.most_common(10),
            "created_year": sorted(created_year.items()),
            "first_creator_name_type": dict(name_types),
            "first_creator_top10": creators.most_common(10),
            "samples": [{"resourceTypeGeneral": k[0], "resourceType": k[1], **s}
                        for k, v in samples.items() for s in v]}


def write_csv(path, header, rows):
    with open(path, "x", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mailto", default=os.environ.get("PRC_MAILTO"))
    p.add_argument("--client-id", help="DataCite repository id of the target platform (from the discovery step)")
    p.add_argument("--prefix", help="DOI prefix of the target platform")
    p.add_argument("--label", default="target")
    p.add_argument("--name-query", default="octopus", help="term for the /clients discovery query")
    p.add_argument("--register-prefixes", default="10.21956,10.5256,10.68336,10.3310",
                   help="review prefixes declared in the register; checked for presence in DataCite")
    p.add_argument("--max-pages", type=int, default=500, help="cap on pages of the target walk")
    p.add_argument("--page-size", type=int, default=200,
                   help="records per page of the target walk; halved down to 25 if the first page fails")
    p.add_argument("--timeout", type=float, default=180.0, help="seconds to wait for one response")
    p.add_argument("--pause", type=float, default=1.0)
    p.add_argument("--skip-landscape", action="store_true")
    p.add_argument("--out", default=None)
    a = p.parse_args(argv)
    if not a.mailto:
        sys.exit("Set --mailto or PRC_MAILTO.")
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = a.out or os.path.join("data", "probes", f"datacite_probe_{stamp}")
    store = Store(out, a.mailto, a.pause, a.timeout)
    S = {"probe": "datacite_read_only", "started_at": stamp, "api": API, "analysis_cutoff_date": CUTOFF,
         "arguments": {k: v for k, v in vars(a).items() if k != "mailto"}}

    doc, rec = store.get("clients_discovery", url("/clients", query=a.name_query, **{"page[size]": 25}))
    S["clients_discovery"] = {"status": rec["status"], "total": (doc or {}).get("meta", {}).get("total"),
        "clients": [{"id": c.get("id"), "name": (c.get("attributes") or {}).get("name"),
                     "clientType": (c.get("attributes") or {}).get("clientType"),
                     "url": (c.get("attributes") or {}).get("url"),
                     "provider": (((c.get("relationships") or {}).get("provider") or {}).get("data") or {}).get("id"),
                     "prefixes": [x.get("id") for x in (((c.get("relationships") or {}).get("prefixes") or {}).get("data") or [])]}
                    for c in (doc or {}).get("data", [])]}
    S["doi_discovery"] = {
        "publisher_exact": facet_probe(store, "disc_publisher", query=f'publisher:"{a.name_query.capitalize()}"'),
        "publisher_name_exact": facet_probe(store, "disc_publisher_name", query=f'publisher.name:"{a.name_query.capitalize()}"'),
        "url_wildcard": facet_probe(store, "disc_url", query=f"url:*{a.name_query}*")}

    S["register_review_prefixes_in_datacite"] = {
        px: facet_probe(store, f"prefix_{px.replace('.', '_')}", prefix=px)
        for px in [x.strip() for x in a.register_prefixes.split(",") if x.strip()]}

    if not a.skip_landscape:
        S["landscape"] = {
            "all_peer_review": facet_probe(store, "peer_review_all", **{"resource-type-id": "peer-review"}),
            "zenodo_peer_review": facet_probe(store, "peer_review_zenodo",
                                              **{"client-id": "cern.zenodo", "resource-type-id": "peer-review"}),
            "zenodo_peer_review_title_prereview": facet_probe(
                store, "peer_review_zenodo_prereview",
                **{"client-id": "cern.zenodo", "resource-type-id": "peer-review", "query": "titles.title:PREreview"}),
            "relation_reviews_any_type": facet_probe(store, "rel_reviews",
                                                     query="relatedIdentifiers.relationType:Reviews"),
            "relation_isreviewedby_any_type": facet_probe(store, "rel_isreviewedby",
                                                          query="relatedIdentifiers.relationType:IsReviewedBy")}

    target = {}
    if a.client_id:
        target["client-id"] = a.client_id
    if a.prefix:
        target["prefix"] = a.prefix
    if target:
        S["target"] = {"selector": target, "facets": facet_probe(store, f"{a.label}_facets", **target)}
        records, info = walk(store, a.label, a.max_pages, a.page_size, **target)
        S["target"]["walk"] = info
        T = tabulate(records)
        S["target"]["tabulation"] = T
        write_csv(os.path.join(out, f"{a.label}_types.csv"),
                  ["resourceTypeGeneral", "resourceType", "n"], T["types"])
        write_csv(os.path.join(out, f"{a.label}_type_year.csv"),
                  ["resourceTypeGeneral", "resourceType", "publicationYear", "n"], T["type_year"])
        write_csv(os.path.join(out, f"{a.label}_issued_precision.csv"),
                  ["resourceTypeGeneral", "resourceType", "issued_precision", "n"], T["issued_precision_by_type"])
        write_csv(os.path.join(out, f"{a.label}_relations.csv"),
                  ["resourceTypeGeneral", "resourceType", "relationType", "relatedIdentifierType",
                   "related_resourceTypeGeneral", "n"], T["relations"])
        write_csv(os.path.join(out, f"{a.label}_samples.csv"),
                  ["resourceTypeGeneral", "resourceType", "doi", "title", "url", "issued", "created",
                   "version", "relations"],
                  [[s["resourceTypeGeneral"], s["resourceType"], s["doi"], s["title"], s["url"], s["issued"],
                    s["created"], s["version"], "|".join(s["relations"])] for s in T["samples"]])
    else:
        S["target"] = None

    S["requests_made"] = store.n
    with open(os.path.join(out, "summary.json"), "x", encoding="utf-8") as f:
        json.dump(S, f, ensure_ascii=False, indent=2, default=str)
    print(json.dumps({"out": out, "requests": store.n,
                      "clients_found": S["clients_discovery"]["clients"],
                      "target_walk": (S["target"] or {}).get("walk")}, ensure_ascii=False, indent=2))
    return S


if __name__ == "__main__":
    main()
