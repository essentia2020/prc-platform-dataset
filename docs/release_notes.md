# Release notes

## 1.7.0

Release of 2026-12-31. Run `run_20261201_01`; analysis cutoff
2026-09-30. No harvest was made: the stored responses and the requests are
those of 1.6.0 and 1.6.1. The run was read again from the stored responses
after a correction of one selector; the series of `pci_recommendations`
and the totals that contain it changed, and the series of `metaror` is
marked as a lower bound. The register, the tables, the figures and the
documentation are revised.

### Corrections
- `pci_recommendations`: the selector dropped a recommendation that
  names, next to the external work, an article of Peer Community Journal
  under 10.24072, so 569 of the 1,428 recommendation records of the run
  were not read (D-049, note of 2026-12-31). The series gains 564 works: 3,
  6, 15, 23, 43, 68, 117, 122, 134 and 33 for 2017 to 2026 (2026 to the
  cutoff), and holds 1,345 works instead of 781. The series of this row in
  1.5.0, 1.6.0 and 1.6.1 is lower for the same reason. No other series of
  `works_by_row_year` changed. In `unique_works_all_rows_by_row_year` one
  work of 2024 moves from `arcadia_science` to `pci_recommendations`,
  because the recommendation is now its earliest event.
- `metaror`: the series is published as a lower bound (`data_status
  partial_coverage`; D-064, note of 2026-12-31). For 34 of the 79
  manuscripts with review records in the run, every record points to the
  placeholder DOI 10.70744/metaror.placeholder01; these manuscripts cannot
  be identified and are not counted. The values of the series (3, 17 and
  21 works for 2024 to 2026) are unchanged; until now they were published
  without this status.

### Scope of the release
- `prc_configuration` is withdrawn (D-108): removed from the register, the
  CSV, the README table and the schema; the two tables by configuration
  (`works_by_configuration_year`, `unique_works_by_configuration_year`) and
  Figure 6 are removed; Figures 7 and 8 keep their numbers. Two features
  replace it: `publishes_work` (whether the service publishes the work) and
  `evaluation_outcome` (what the evaluation produces:
  `binary_mechanistic_rule`, `binary_editorial_decision`, `ratings`,
  `narrative`, `none`, `unknown`).
- `config/platforms.csv`: the field `prc_configuration` is removed;
  `publishes_work` and `evaluation_outcome` are added; `configuration_confidence`
  and `configuration_note` keep their names and state the confidence in,
  and the grounds for, the two features. The other 45 fields are unchanged.
  The register unit is an item; "series" names its yearly counts.
- All 75 rows were read against their own pages in December 2026
  (`docs/axis2_reading_log.csv`, now in the repository); the register
  was brought in line with the reading and with the consistency report of
  2026-12-28.

### Decisions of this release
- D-109: `publishes_work` is decided by an own DOI of the service for the
  work or by a statement on its pages; where the two disagree, the DOI has
  priority.
- D-110: Peeriodicals is closed, `coverage_end_year` 2026, confidence medium.
- D-111: Cobot is closed, no end year ("closure date not stated").
- D-112: DIGITAL.CSIC review module: `publishes_work` false.
- D-113: Access Microbiology: the end of the preprint workflow is recorded
  in the note; the row stays active here and closes in the next release.
- D-114: `verified_on` is the date the whole row was last checked; 34 rows
  whose content changed take new dates (2 on 2026-12-27, 31 on 2026-12-28,
  1 on 2026-12-29).
- D-115: Grassroots Journals: `evaluation_outcome` ratings.
- D-116: QED Science, The 1%: `evaluation_outcome` ratings (the score and
  the selection by score).
- D-117: ScienceOpen reviews and ResearchHub funding proposals:
  `evaluation_outcome` ratings.
- D-118: record of inclusion of the six rows entered on 2026-11-23 and
  2026-11-30.
- D-119: PREreview and AiraXiv: `evaluation_outcome` ratings.
- D-120: Biophysics Colab: `binary_editorial_decision`; Life Science Editors
  Foundation: `narrative`; the Academy of Public Health row keeps `none`
  and covers one track only.
- D-121: Materials Open Research is closed, no end year.
- D-122: a service with several formats or tracks records the most formal
  outcome, and a track on which the work is evaluated before it is public
  lies outside the row.
- D-123: the reading log is published in the repository; the saved copies
  of the pages are not distributed.

### Changes for users of 1.6.1
- Read the two features `publishes_work` and `evaluation_outcome` instead of
  `prc_configuration`; the tables by configuration and Figure 6 no longer
  exist, and Figures 7 and 8 keep their numbers.
- `config/platforms.csv` lost one column and gained two; scripts that name
  `prc_configuration` must be updated.
- Values that changed: `evaluation_outcome` of `grassroots_journals`,
  `qed_science_the_one_percent`, `scienceopen_reviews`,
  `researchhub_funding_proposals`, `prereview` and `airaxiv` is now
  `ratings`; `biophysics_colab` is `binary_editorial_decision`;
  `life_science_editors_foundation` is `narrative`; `publishes_work` of
  `digital_csic_review_module` is now `false`. Peeriodicals, Cobot and
  Materials Open Research are `closed`. `verified_on` of 34 rows moved to
  December 2026.
- Counts changed in one row (see Corrections): `unique_works_to_cutoff`
  sums to 116,044 over the 45 quantified items (115,480 in 1.6.1), and the
  all-rows deduplicated total is 115,684 (115,125 in 1.6.1); five of the
  564 added works are counted in another series as well, so 253 counts
  instead of 248 fall away in the deduplicated total.
- `data_status` of `metaror` is `partial_coverage`; its cells of 2024 to
  2026 carry `coverage = partial_coverage`, and the group cells that
  contain them name the row in `lower_bound_rows`.

### Archive and identifiers
`prc-platform-dataset_run_20261201_01_v1.7.0.zip`: 804 payload files
(+ `SHA256SUMS.txt`), 104,505,801 bytes, SHA-256
`59e2949c3cecf002365f04d22cf60c3a837a1ef7ec2959a19fbe5c22ca961ee1`. The archive
is no longer identical to the ones deposited on 2026-12-04
(10.5281/zenodo.24815426) and on 2026-12-07 (10.5281/zenodo.24916446),
which remain available. The stored responses and the requests are
unchanged, and the 654 manifest files are the same. Seven members differ:
`data/interim/crossref_peer_reviews__pci_recommendations.csv`,
`data/interim/crossref_peer_reviews__unattributed__10.24072.csv`,
`data/processed/records_pci_recommendations.csv`,
`data/processed/works_included.csv`,
`data/processed/normalisation_summary.json`,
`data/processed/analysis_manifest.json` and `SHA256SUMS.txt`. Per-file sums in
`reports/release_archive_run_20261201_01_v1.7.0.sha256` (804 payload
entries). The archive was built by `tools/build_release_archive.py` against
the S13 evidence of the data baseline 26fe2d2. Zenodo DOI:
10.5281/zenodo.25795446; all versions
10.5281/zenodo.23812672. `CITATION.cff` carries `date-released:
2026-12-31`, the release date.

## 1.6.1

Documentation release of 2026-12-07. Run `run_20261201_01`; no harvest was made, and no count, table, figure or record file changes.

### Corrections
- `config/classification_scheme.md`: the Episciences row is `core_publish_first` (low), as in the register since the probe of 2026-11-19 and 2026-11-20 (D-082); the scheme said medium.
- `docs/limitations.md`: of the 6 comparators among the excluded candidates, five publish review reports; Peerage of Science reviewed unpublished manuscripts in closed review under a non-disclosure agreement (D-083).
- `docs/data_dictionary.md`: the keys `joss_catalogue` and `wikiversity` of `extraction_selector`, and the values `joss_catalogue`, `wikiversity` and `openalex` of `source` in the walk manifests.
- `docs/analysis_plan.md`: the sources admitted for counting; JOSS and WikiJournal in the table of counting events; the second owner prefix of the reviews of Open Research Europe (note of 2026-12-02 to D-048); The Unjournal, MetaROR and Review Commons are in Figure 8; D-038 as the rule of deduplication; the heading of the implementation map.
- `config/classification_scheme.md` and `config/excluded_candidates.yaml`: general statements name the sources admitted for counting; two section comments of the excluded candidates.
- `config/platforms.yaml`: the selector note of `verixiv` states that the provisional flag was cleared (D-071); `config/platforms.csv` is regenerated.
- The Zenodo record of 2026-12-04 is published; the notes said that its DOI was reserved.
- Added after the tag of 2026-12-04: `docs/reviews/2026-12_internal_review_response.md`.

### Archive and identifiers
`prc-platform-dataset_run_20261201_01_v1.6.1.zip`: 804 payload files (+ `SHA256SUMS.txt`), 104,424,834 bytes, SHA-256 `f3e85b9e0d29f4aff3c9cdef75431e68c80b311544b083e66e4f4c277f7603ff`. The archive is identical, byte for byte, to the one deposited on 2026-12-04 (10.5281/zenodo.24815426), which remains available. Per-file sums in `reports/release_archive_run_20261201_01_v1.6.1.sha256` (SHA-256 `9e49f4aa3e5c2dde7964765f33ac674c1e7c49be836d5e78a2599a79ab76c1f8`, 804 payload entries). The archive was built against the S13 evidence of the data baseline 106e4bd; S13 was repeated on 1f2ab10 on 2026-12-07 and is PASS (101 interim files and 90 downstream files identical, no network request). Zenodo DOI 10.5281/zenodo.24916446, all versions 10.5281/zenodo.23812672. `CITATION.cff` carries `date-released: 2026-12-07`.

## 1.6.0

Run `run_20261201_01`; analysis cutoff 2026-09-30. The last walk of a counting source of the run completed on 2026-12-01.

### Scope of the release
- Register: 75 observation series of 57 organisations (`config/platforms.yaml`); 45 `quantified`, 30 `register_only`.
- Published run: all 75 series in `reports/tables/register_summary.csv`. Each of the 45 quantified series carries `unique_works_to_cutoff`, and no series is `source_not_covering`.
- Three counted series are new: `ucl_open_environment` (Crossref, D-095), `joss` (catalogue of the journal, D-104) and `wikijournal` (list of reviewed works on Wikiversity, D-105). Five series are provisional; `wikijournal` is the only counted one among them and is shown as a row series only.
- `peerref` is counted from its Crossref `peer-review` records (D-106): 11 works, 3 in 2022 and 8 in 2023. In the previous run the series was quantified but blank.
- New register field `evaluation_mode` (`human` / `automated`, D-079): the 4 automated series (`screenit`, `qed_science_the_one_percent`, `llmxive_reviewed_preprints`, `airaxiv`) are shown as row series only and belong to no class, configuration or all-rows group.
- Cross-row pairs (D-092): 106 pairs of works counted in different series are merged in the deduplicated tables; `cross_platform_overlap.csv` carries one line per pair, with the other identifier in the new column `paired_work_id`. Row series are unchanged.
- Totals: `unique_works_to_cutoff` sums to 115,480 over the 45 quantified series. The all-rows deduplicated series holds 115,125 works: 107 works of `wikijournal` enter no group, and 248 counts fall away because a work is counted in more than one series (`cross_platform_overlap.csv`).
- Excluded candidates: 51 records (35 verified, 12 not verifiable, 4 pending), 6 of them comparators. The field `machine_readable_source` was checked against Crossref and Sciety on 2026-12-02 (D-107).
- Notices (D-076): 30 notice works of four series are identified and excluded from the work count (SciPost 23, JMIRx Med 4, F1000Research 2, Wellcome Open Research 1); `register_summary.csv` reports them per row in `n_correction_notice_works`. Works marked as retracted in the title stay counted (DQ-025).
- Open Research Europe (note of 2026-12-02 to D-048, DQ-027): the review records of the row are read under both owner prefixes, 10.68336 and 10.21956. Three review records created on 2026-10-30 are held by member 2560 under 10.21956; with them the row has 5,214 review records, and the work 10.12688/openreseurope.23530 carries three evaluation records. The published tables and figures are unchanged.
- Data-quality log: 214 rows in 12 columns; 71 run rows of `run_20261201_01`, 28 preset rows and 115 run rows kept from three runs before it (16, 29 and 70).

### Documentation and schema
- Search protocol (D-093, D-102): `docs/search_log.csv` lists the search sources and `docs/candidate_log.csv` the outcome of every entry read.
- Evidence required of a candidate, and the rule that a result of evaluation is public only when it is read without payment (D-100, D-101), are stated in `config/classification_scheme.md`.
- Machine-readable schema: `datapackage.json` declares the columns, types and controlled values of the register tables, of the analytical tables and of the data-quality log (17 tables), with a one-line description of every column; `tests/test_datapackage.py` compares it with the files.
- Correction of the data dictionary: CSV files carry no comment line. Until this correction the dictionary described a `# snapshot` line at the head of every analytical table; the tables did not carry it. The cutoff, the additivity and the snapshot time are stated at the head of the Markdown twin of each table.
- The data dictionary now describes the columns `paired_work_id` and `reassess_by` and the values of `machine_readable_source`.

### Archive and identifiers
`prc-platform-dataset_run_20261201_01_v1.6.0.zip`: 804 payload files (+ `SHA256SUMS.txt`), 104,424,834 bytes, SHA-256 `f3e85b9e0d29f4aff3c9cdef75431e68c80b311544b083e66e4f4c277f7603ff`; per-file sums in `reports/release_archive_run_20261201_01_v1.6.0.sha256` (SHA-256 `9d88d973a7b861f9c3263e2bae86b404dfa89626a26d360af16a46fc04640647`, 804 payload entries). Data baseline 106e4bd: the independent re-run S13 on this commit is PASS (101 interim files and 90 downstream files identical, no network request). Zenodo DOI 10.5281/zenodo.24815426 (published on 2026-12-04), all versions 10.5281/zenodo.23812672. The archives of `run_20261102_01` and `run_20261027_01` remain unchanged. `CITATION.cff` carries `date-released: 2026-12-04`.

## 1.5.0

Run `run_20261102_01`, data baseline 9affb3c, docs baseline e9fdcba.

### Scope of the release
- Register: 45 observation series of 27 organisations (`config/platforms.yaml`); 42 `quantified`, 3 `register_only`.
- Published run: all 45 series in `reports/tables/register_summary.csv`; 41 series carry `unique_works_to_cutoff` (PeerRef quantified but blank, `source_not_covering`). No provisional rows; `extraction_status = complete` for every quantified row.
- JMIRx Bio (D-072) is walked by ISSN scope within the run: 14 unique works to the cutoff, 38 excluded, years 2023-2026.
- OpenAlex diagnostics (D-066): 32 `openalex_volume_check` rows (31 before D-072) and one `openalex_pair_signal` row (VeriXiv / Gates Open Research, 0 shared work ids; signal only, D-041 correspondence unchanged).
- Data-quality log: 62 run rows and 69 preset rows, 12 columns.

### Changes against the 2026-11-02 archive (10.5281/zenodo.23891928, 631 files)
605 files identical, 5 added, 26 changed, none removed.
- D-072: JMIRx Bio interim, record and three manifest files added.
- D-067: early F1000Research DOI form recovered (+545 records, +422 canonical works).
- D-050: JMIRx Med companion flags (same line count; note of 2026-11-05).
- D-074: 118,448 duplicated evaluation-relation lines removed from nineteen record files; no count changed.
- D-066: snapshot provenance fields.

### Review items (docs/reviews/2026-11_internal_review_response.md)
S1 POSIX path separators in the archive; S2 frozen release identifier (version + baseline commit + archive hash); S3 relation de-duplication (D-074); S4 test suite runs without private token; S5 volume-check count reconciled at 32; S6 archive metadata aligned with repository metadata (this release); S8 checksum test no longer skips absent harvested files; S9 PeerRef header-only record file documented; S10 contact address policy; S11 reuse entry guide; S12 machine-readable schema; S13 independent re-run from the archive: PASS (report `prc-s13-report-v1.3-PASS.zip`, SHA-256 e5275819b79f67f372c4ffff8f5be43aa5aedde4bbc860f8b8f0fff4ca1cc559).
External pre-review (Denis Kosyakov, comments of 2026-11-03; `docs/reviews/2026-11_external_prereview_response.md`): assessments filled 2026-11-05, rulings recorded in D-067 to D-075.

### Known limits carried into this release
Thirty notice works remain counted as documented in D-076 and DQ-021 through DQ-024; notice identification is approved in principle, implementation deferred to the next minor release pending assessment of Crossref `update-to` / `relation` metadata. Three header-only interim files bound to no selected walk are retained for continuity.

### Archive and identifiers
`prc-platform-dataset_run_20261102_01_v1.5.0.zip`: 636 payload files (+ `SHA256SUMS.txt`), SHA-256 `da814ac04d985971bf1e6e77191cd3e84d60a5659a38a0bed04fac1e9aa01dbe`; per-file sums in the versioned checksum file under `reports/` (SHA-256 `01b94b3cc52200a831a617f247d3819151a2fb95937119af55c98431635dddea`, 636 payload entries). Zenodo DOI 10.5281/zenodo.24015301 (published 2026-11-07), all versions 10.5281/zenodo.23812672. The 2026-11-02 archive and the `run_20261027_01` archive (10.5281/zenodo.23812673) remain unchanged. Audit policy: current release 1.5.0 with a revision-aware history scan (D-056 note 2026-11-06). `CITATION.cff` carries `date-released: 2026-11-07`, the publication date of the Zenodo record; the DOI was reserved on the draft before publication.
