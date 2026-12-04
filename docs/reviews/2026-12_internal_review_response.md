# Response to the internal review of 2026-12-02

Object of the review: branch `review-1.6.0` at commit `8a3ff15` and a snapshot
of run `run_20261201_01`. Level: two independent passes (curation and FAIR;
subject criteria), an offline repeat of the stages normalise, analyse and
report, and the full test suite. Recommendation: minor revision. No error was
found in the data, in the arithmetic of the tables, in the pair rule of D-092
or in the counts of `peerref` (D-106) and `wikijournal` (D-105).

This file states what was done for each item. The state described is the
commit carrying the tag `v1.6.0` (`1ce37fc`); the data baseline is `106e4bd`.
The working commits made between 2026-12-02 and 2026-12-04 were combined into
`106e4bd`, so an item is located by file, not by a commit of its own. Four
commits follow the baseline: `747a7bb`, `02e25c3`, `e04a090` and `1ce37fc`.
They change documents and add the checksum file of the archive.

The reviewer checked the changes up to `422a270` (same file content as
`106e4bd`) and, on 2026-12-04, the changes from `106e4bd` to `1ce37fc`, and
reported no obstacle to publication.

## Major items

| Item | Subject | Response |
|---|---|---|
| M1 | Terms of the JOSS catalogue and of Wikiversity not read; not named in `LICENSE-DATA` and `README.md` | Done. The terms of the JOSS catalogue, of Wikiversity and of Wikidata were read and are recorded in `config/sources.yaml`; `LICENSE-DATA` and the licensing section of `README.md` name them. |
| M2 | Four statements on `peerref` in `docs/limitations.md` contradicted D-106 | Done. The four passages now describe Crossref peer-review records as the source of the row, `peerref` is listed among `lower_bound_rows`, and `excluded_rows` is described as empty. The state of the request to Sciety is dated 2026-12-02. |

## Items known before the review

| Item | Subject | Response |
|---|---|---|
| K1 | `DQ-019` still said that the cross-row pairs are not merged | Done. The entry describes the merge of D-092; the digest of `data/processed/data_quality_log.csv` in `reports/CHECKSUMS.txt` was recomputed. |
| K2 | No S13 repeat, no archive, texts pointing to the deposit of 2026-11-07 | Done. S13 passed on `106e4bd` with the complete raw store: 101 raw-to-interim files and 90 downstream files matched, no network attempt, `no_figure_exception: true`. The archive was built from that snapshot (804 payload files and `SHA256SUMS.txt`, 104,424,834 bytes); its digests are in `reports/release_archive_run_20261201_01_v1.6.0.sha256`. `CITATION.cff`, `README.md`, `docs/zenodo_description.md` and `docs/release_notes.md` carry DOI 10.5281/zenodo.24815426 and the date 2026-12-04. |

## Minor items

| Item | Subject | Response |
|---|---|---|
| m1 | `README.md` and the docstring of `src/run_pipeline.py` named two sources and fewer stages | Done. All sources and the nine stages are named in both places. |
| m2 | Sentence on ResearchHub contradicted D-089 | Done. The sentence follows D-089. |
| m3 | `DQ-027` written in the future tense | Done, and extended. The check was made on 2026-12-02 and found three peer-review records of Open Research Europe, registered on 2026-10-30 under the owner prefix 10.21956, that the row did not read. The selector of `open_research_europe` now reads the reviews under 10.68336 and 10.21956; the row has 5,214 reviews, and the work 10.12688/openreseurope.23530 has three evaluations. `DQ-027`, a note to D-048 and a line in `docs/release_notes.md` describe the change. Tables and figures did not change. The reviewer raised no objection (2026-12-02). |
| m4 | `docs/data_dictionary.md` did not name the sources `joss_catalogue` and `wikiversity` or the record types `catalogue_record` and `listed_work` | Done. |
| m5 | `datapackage.json` lacked the data-quality log, field descriptions and package-level fields; the abstract of `CITATION.cff` did not name JOSS and Wikiversity | Done. The data-quality log is the seventeenth table; all 263 columns have a description; `version`, `homepage`, `licenses` and `contributors` are set; two tests in `tests/test_datapackage.py` check this. The abstract names both sources. |
| m6 | Repository layout in `README.md` incomplete; coverage of `datapackage.json` and `data/probes/` by the licences not stated | Done. The layout names the modules of `common/`, `extract/`, `normalise/`, `analyse/` and `report/` (the last three in `1ce37fc`), the tools, the two search logs and the root files. `LICENSE` and `LICENSE-DATA` state what each covers, including `datapackage.json`, the probe scripts and the probe outputs. |
| m7 | Review snapshot lacked `data/interim/.gitkeep`; probe files with a byte-order mark and transliterated names | Partly done. The archive contains the empty `data/interim/.gitkeep`. The probe files are unchanged: they are cited in `docs/decisions.md` under their names and are evidence of checks already made. |
| m8 | No file with exact package versions | Done. `requirements-lock.txt` lists the packages of the environment in which the test suite was run; its header says so. |

## Suggestions

| Item | Subject | Response |
|---|---|---|
| s1 | Table note to mention rows with automated evaluation (D-079) | Done in `src/analyse/build_aggregates.py`; `works_by_class_year.md` and `works_by_configuration_year.md` were regenerated. |
| s2 | Note of `cross_platform_overlap.md` to state how overlap enters the deduplicated tables (D-092) | Done; the table was regenerated. No CSV file changed with s1 and s2; S13 passed after the change. |
| s3 | Illustrative figures in `docs/limitations.md` taken from runs before `run_20261201_01` | Done in `02e25c3`. Copernicus works without journal attribution: 13, 2, 5, 15 and 547 for 2022 to 2026; eLife works without a posting record: 16,084. Both were counted from `works_included.csv`. |

## Points answered without a change

- Sufficiency of the review snapshot for S13. The snapshot has no raw store,
  so it supports the downstream gate only; the S13 repeat reported under K2
  was run on the complete raw store.
- One raster layer of `fig4_coverage_matrix.svg` differed in the offline
  repeat on another operating system. In the S13 repeat, run in the
  environment of the run, the figures matched byte for byte.
- Three reviewer e-mail addresses in
  `records_copernicus_interactive_public_peer_review.csv` come from public
  Crossref titles; the reviewer saw no disclosure risk, and the records are
  unchanged.
