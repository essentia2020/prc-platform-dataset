# PRC Platform Dataset 1.7.0

An open, reproducible dataset of research works flowing through
Publish–Review–Curate (PRC) platforms. Platforms are classified by **who
initiates the evaluation** and described by two workflow features —
**whether the service publishes the work** (`publishes_work`) and **what
its evaluation produces for it** (`evaluation_outcome`) — plus a register
of evidence fields. Counts are
derived from the Crossref REST API and Sciety docmaps and, for two rows,
from the JOSS catalogue and from Wikiversity with Wikidata; they are
organised as one series of yearly counts per register item.

## Purpose

The dataset answers five questions: how many unique research works per year
flow through each machine-readable PRC platform; how volumes compare between
author-initiated, community-initiated and mixed evaluation; how the rows are
described by two workflow features; which PRC services are verifiable but not
quantifiable from the sources read; and which transparency features each
platform exhibits. See `docs/analysis_plan.md`.

## Start here for reuse

- Which services are in the register, and why? `config/platforms.yaml`
  (one row per register item) and `config/excluded_candidates.yaml`;
  `docs/register_construction.md` explains how the list was assembled.
- How many works per platform and year? `reports/tables/works_by_row_year.csv`
  (one row per item and year) and `reports/tables/register_summary.csv` (totals).
- How do initiation classes compare? `reports/tables/unique_works_by_class_year.csv`
  (deduplicated within class; `docs/analysis_plan.md` for the unit-of-analysis
  rule). The two workflow features of each row (`publishes_work`,
  `evaluation_outcome`) are read from the register table below.
- What does each column mean, and how was a work counted or excluded?
  `docs/data_dictionary.md` (§5.2 for `works_included.csv`, §6 for tables).
- Which columns, types and controlled values does a table have, in
  machine-readable form? `datapackage.json` (register tables, analytical
  tables and data-quality log; `tests/test_datapackage.py` compares it
  with the files).
- Which rules were decided and why, and what is known to be wrong or
  limited? `docs/decisions.md` (D-001 onwards), `docs/limitations.md` and
  `data/processed/data_quality_log.csv`.

## Definition

The dataset follows the definition of the PRC model by Corker, Waltman and
Coates (2024): research works are first made public, then evaluated in the
open, and finally curated through recommendations, assessments or approval
statuses, with the three functions decoupled from one another and from any
single journal. The full decision rules are in
`config/classification_scheme.md`.

## The classification

**Axis 1 — who initiates the evaluation** (`initiation_class`):

| Code | Meaning |
|---|---|
| `author_initiated` | authors submit or post the work and thereby request evaluation; the platform organises reviewing only for submitted works |
| `community_initiated` | reviewers, curators or the service select already-public works hosted elsewhere; author consent is not a prerequisite |
| `mixed` | both an author request route and a documented selection route exist and both produce a non-trivial share of evaluations |

**Axis 2 — two workflow features** (`publishes_work`, `evaluation_outcome`):

- `publishes_work` (`true`, `false`): whether the service publishes the work
  in the workflow that the row describes. The value may be confirmed in
  either of two ways: by a statement on the own pages of the service that it
  publishes the work, or by a DOI of the service registered for the work;
  where the two disagree, the DOI has priority (D-109, note of 2026-12-27).
  A DOI of a review, an assessment or a recommendation is not a DOI of the
  work. A later, optional publication of the work in a journal of the same
  organisation is a separate venue and does not change the value.
- `evaluation_outcome`: what the evaluation produces for the work.
  `binary_mechanistic_rule`: a public status of the work follows from the
  reviewers' statuses by a stated rule, without a decision by an editor.
  `binary_editorial_decision`: an editor or recommender decides to accept or
  reject the work, or to recommend it or not. `ratings`: reviewers or editors
  rate the work on a scale that the service states, and the ratings are
  public; no status or decision follows from them. `narrative`: the service
  publishes an assessment of the work as a whole in text, without a scale;
  the assessment is separate from the individual review reports. `none`: the
  service publishes review reports, comments or highlights only; it issues
  no assessment of the work as a whole. `unknown`: the outcome cannot be
  determined from the pages of the service; the row is provisional.

`configuration_confidence` and `configuration_note` state the confidence in,
and the grounds for, the two features. Axis 1 and the two features are
always reported separately. JMIRx Med: no public discussion precedes its
editorial decision; the decision itself is observed
(`editorial_decision_observed: binary`, `review_disclosure_timing:
with_acceptance`).

## Items are not organisations

A register row describes one **item**: one organisation, one counting
event, one extraction selector. An item is identified by `row_id`; the
word "series" is kept for the yearly counts of an item. One organisation may own several rows
(Qeios has two, linked by `organisation_id = qeios`). Series are comparable
over time within a row, never between rows, and rows of one organisation are
never summed. The unit of analysis is the unique research work per row per
year of its earliest qualifying event; reviews, versions, rounds and
responses never increase counts. Gates Open Research and VeriXiv share
`organisation_id = gates_f1000`; confirmed Version-of-Record/preprint overlap
between them is reported, not an error. Only the two Qeios series are required
to be disjoint.

Counts of the register itself (from `config/platforms.yaml`): 75
items of 57 organisations; 45 items have `register_status =
quantified` and 30 are `register_only`. Run `run_20261201_01`
(`reports/tables/register_summary.csv`) covers all 75 items, and each of
the 45 quantified items carries a value in `unique_works_to_cutoff`; no
item is `source_not_covering` in this run. The values sum to 116,044.
The all-rows deduplicated series holds 115,684 works: the 107 works of
`wikijournal` enter no group, and 253 counts fall away because a work is
counted in more than one series
(`reports/tables/cross_platform_overlap.csv`). Five items are documented
by a decision of their own: `jmirx_bio` is walked by ISSN scope (D-072),
`joss` is read from the catalogue of the journal (D-104),
`ucl_open_environment` from Crossref (D-095), `wikijournal` from
Wikiversity, Wikidata and Crossref (D-105) and `peerref` from its Crossref
`peer-review` records (D-106; 11 works).
The sources of the run were read on 2026-12-01; the header of the tables
gives the last walk of a counting source (2026-12-01T09:14:36Z).
`retrieval_finished_at` of the run manifest reads 2026-12-02T14:43:53Z,
because on 2 December the scope entries were recorded again from the
stored pages after the selector of `open_research_europe` was changed
(DQ-027); no walk of the run is dated 2 December.
"Platform" in this README means a service
described by one or more rows, never a count; counts are stated per
item, per organisation or per numeric series as above.

## Platform register

Source of truth: `config/platforms.yaml` (hand-edited). `config/platforms.csv`
is generated from it (`python -m src.common.register --export`) and never
edited by hand. Medium or low confidence alone does not set `provisional`.
Decisions clear that flag. VeriXiv (deposit confirmed in run_20261026_01,
D-051) and the seven F1000-infrastructure venues added after that run
(D-052) were provisional until their first flattening; D-071 cleared the
eight flags on 2026-11-05 after the venues' own workflow pages were
re-read. Five rows carry the flag by later row-specific rulings and are
marked in the table: `episciences_published_review_reports`, `orvium`,
`journal_of_the_academy_of_public_health`, `grassroots_journals` and
`wikijournal`. Candidates audited
but not included are in `config/excluded_candidates.yaml`.

| Row (`row_id`) | Organisation | Axis 1 (confidence) | Axis 2: publishes_work, evaluation_outcome (confidence) | Source | Counting event | Coverage | Data status |
|---|---|---|---|---|---|---|---|
| `elife_reviewed_preprints` | eLife Sciences Publications Ltd | `author_initiated` (high) | `true`, `ratings` (high) | both | first_public_posting | 2022–cutoff | machine_readable |
| `f1000research` | F1000 Research Ltd (Taylor & Francis) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2013–cutoff | machine_readable |
| `wellcome_open_research` | F1000 Research Ltd for Wellcome | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2016–cutoff | machine_readable |
| `gates_open_research` | F1000 Research Ltd for the Gates Foundation | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2017–2024 | machine_readable |
| `verixiv` | F1000 Research Ltd for the Gates Foundation | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2024–cutoff | machine_readable |
| `open_research_europe` | CERN for the funders of Open Research Europe (since 2026-11-02; F1000 Research Ltd for the European Commission before) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2021–cutoff | machine_readable |
| `hrb_open_research` | F1000 Research Ltd for the Health Research Board (Ireland) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2018–cutoff | machine_readable |
| `stosunki_miedzynarodowe` | F1000 Research Ltd for the University of Warsaw (Faculty of Political Science and International Studies) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2021–cutoff | machine_readable |
| `nuclear_science_technology_open_research` | F1000 Research Ltd for the American Nuclear Society | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2023–cutoff | machine_readable |
| `digital_twin` | F1000 Research Ltd (Taylor & Francis) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2021–2025 | machine_readable |
| `molecular_psychology` | F1000 Research Ltd (Taylor & Francis) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2022–cutoff | machine_readable |
| `materials_open_research` | F1000 Research Ltd (Taylor & Francis) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2021–cutoff | machine_readable |
| `cobot` | F1000 Research Ltd (Taylor & Francis) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2022–cutoff | machine_readable |
| `bioethics_open_research` | F1000 Research Ltd (Taylor & Francis, with the American Journal of Bioethics) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2023–cutoff | machine_readable |
| `nihr_open_research` | F1000 Research Ltd for the National Institute for Health and Care Research | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2021–cutoff | machine_readable |
| `health_open_research` | F1000 Research Ltd with the Association of Medical Research Charities | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2019–cutoff | machine_readable |
| `open_research_africa` | F1000 Research Ltd with the Science for Africa Foundation | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2018–cutoff | machine_readable |
| `routledge_open_research` | F1000 Research Ltd / Routledge (Taylor & Francis) | `author_initiated` (medium) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2021–cutoff | machine_readable |
| `meded_publish` | Association for Medical Education in Europe (AMEE); platform operated by F1000 since 2021 | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (high) | crossref | first_public_posting | 2016–cutoff | machine_readable |
| `emerald_open_research` | Emerald Publishing (platform operated by F1000) | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (medium) | crossref | first_public_posting | 2019–2023 | machine_readable |
| `metaror` | Research on Research Institute (RoRI) and AIMOS | `author_initiated` (high) | `true`, `narrative` (high) | both | earliest_qualifying_evaluation | 2024–cutoff | partial_coverage |
| `pci_recommendations` | Peer Community In (non-profit association) | `author_initiated` (high) | `false`, `binary_editorial_decision` (high) | both | earliest_qualifying_evaluation | 2017–cutoff | machine_readable |
| `scipost` | SciPost Foundation | `author_initiated` (high) | `true`, `binary_editorial_decision` (high) | crossref | final_article | 2016–cutoff | machine_readable |
| `copernicus_interactive_public_peer_review` | Copernicus Publications (Copernicus GmbH) | `author_initiated` (high) | `true`, `binary_editorial_decision` (high) | crossref | first_public_posting | 2001–cutoff | machine_readable |
| `jmirx_med` | JMIR Publications | `mixed` (medium) | `true`, `binary_editorial_decision` (medium) | crossref | final_article | 2020–cutoff | machine_readable |
| `jmirx_bio` | JMIR Publications | `mixed` (medium) | `true`, `binary_editorial_decision` (medium) | crossref | final_article | 2023–cutoff | machine_readable |
| `access_microbiology` | Microbiology Society | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | both | first_public_posting | run-derived–cutoff | machine_readable |
| `review_commons` | Review Commons (EMBO and ASAPbio) | `author_initiated` (high) | `false`, `none` (high) | both | earliest_qualifying_evaluation | 2020–cutoff | machine_readable |
| `peerref` | PeerRef | `author_initiated` (high) | `false`, `none` (high) | both | earliest_qualifying_evaluation | 2022–cutoff | partial_coverage |
| `biophysics_colab` | Science Colab | `mixed` (low) | `false`, `binary_editorial_decision` (medium) | both | earliest_qualifying_evaluation | 2021–cutoff | machine_readable |
| `qeios_hosted_works` | Qeios Ltd | `author_initiated` (medium) | `true`, `binary_mechanistic_rule` (medium) | crossref | first_public_posting | 2019–cutoff | partial_coverage |
| `qeios_external_works` | Qeios Ltd | `community_initiated` (medium) | `false`, `ratings` (high) | crossref | earliest_qualifying_evaluation | 2020–cutoff | partial_coverage |
| `prereview` | PREreview (fiscally sponsored by Code for Science & Society) | `community_initiated` (medium) | `false`, `ratings` (medium) | sciety | earliest_qualifying_evaluation | 2019–cutoff | partial_coverage |
| `prelights` | The Company of Biologists | `community_initiated` (high) | `false`, `none` (high) | sciety | earliest_qualifying_evaluation | 2018–cutoff | partial_coverage |
| `rapid_reviews_infectious_diseases` | MIT Press | `community_initiated` (high) | `false`, `ratings` (high) | both | earliest_qualifying_evaluation | 2020–cutoff | machine_readable |
| `arcadia_science` | Arcadia Science | `community_initiated` (high) | `false`, `none` (high) | sciety | earliest_qualifying_evaluation | 2022–cutoff | machine_readable |
| `asapbio_crowd_review` | ASAPbio | `community_initiated` (medium) | `false`, `none` (high) | sciety | earliest_qualifying_evaluation | 2021–cutoff | machine_readable |
| `asapbio_scielo_crowd_review` | ASAPbio with SciELO Preprints | `community_initiated` (medium) | `false`, `none` (high) | sciety | earliest_qualifying_evaluation | 2022–cutoff | machine_readable |
| `ncrc` | Johns Hopkins Bloomberg School of Public Health | `community_initiated` (high) | `false`, `narrative` (high) | sciety | earliest_qualifying_evaluation | 2020–2022 | defunct |
| `life_science_editors_foundation` | Life Science Editors Foundation | `mixed` (low) | `false`, `narrative` (medium) | sciety | earliest_qualifying_evaluation | 2022–cutoff | machine_readable |
| `life_science_editors` | Life Science Editors | `mixed` (low) | `false`, `narrative` (medium) | sciety | earliest_qualifying_evaluation | 2022–cutoff | machine_readable |
| `the_unjournal` | The Unjournal | `mixed` (medium) | `false`, `ratings` (high) | both | earliest_qualifying_evaluation | 2023–cutoff | partial_coverage |
| `scienceopen_reviews` | ScienceOpen GmbH | `mixed` (medium) | `false`, `ratings` (medium) | none | earliest_qualifying_evaluation | 2014–cutoff | not_machine_readable |
| `octopus` | Octopus Publishing CIC with Jisc | `author_initiated` (high) | `true`, `none` (high) | none | first_public_posting | 2022–cutoff | not_machine_readable |
| `peeriodicals` | The PubPeer Foundation | `community_initiated` (medium) | `false`, `binary_editorial_decision` (medium) | none | earliest_qualifying_evaluation | 2018–2026 | not_machine_readable |
| `digital_csic_review_module` | Spanish National Research Council (CSIC) | `author_initiated` (high) | `false`, `ratings` (medium) | none | earliest_qualifying_evaluation | 2016–2018 | not_machine_readable |
| `researchhub_funding_proposals` | ResearchHub Foundation with ResearchHub, Inc. | `author_initiated` (medium) | `true`, `ratings` (medium) | none | first_public_posting | 2025–cutoff | not_machine_readable |
| `screenit` | Automated Screening Working Group | `community_initiated` (high) | `false`, `none` (high) | none | earliest_qualifying_evaluation | 2020–2022 | not_machine_readable |
| `episciences_published_review_reports` | CCSD (CNRS, Inria, INRAE) | `author_initiated` (medium) | `true`, `binary_editorial_decision` (low) (provisional) | none | final_article | 2021–cutoff | not_machine_readable |
| `the_scientific_review` | The Scientific Review | `author_initiated` (medium) | `true`, `none` (medium) | none | first_public_posting | 2026–cutoff | not_machine_readable |
| `rio_voluntary_review` | Pensoft Publishers | `author_initiated` (high) | `true`, `none` (medium) | none | first_public_posting | 2015–cutoff | not_machine_readable |
| `replication_research` | University of Münster (Münster Center for Open Science) with FORRT | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | none | final_article | 2025–cutoff | not_machine_readable |
| `psicologica` | Spanish Society for Experimental Psychology (SEPEX) with the University of Valencia | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | none | final_article | 2022–cutoff | not_machine_readable |
| `qed_science_the_one_percent` | QED Science | `community_initiated` (high) | `false`, `ratings` (high) | none | earliest_qualifying_evaluation | 2026–cutoff | not_machine_readable |
| `sinai_immunology_review_project` | Precision Immunology Institute, Icahn School of Medicine at Mount Sinai | `community_initiated` (medium) | `false`, `none` (high) | none | earliest_qualifying_evaluation | 2020–2020 | not_machine_readable |
| `preprint_club` | Preprint Club (cross-institutional journal club) | `community_initiated` (high) | `false`, `none` (high) | none | earliest_qualifying_evaluation | 2020–cutoff | not_machine_readable |
| `discrete_analysis` | Discrete Analysis | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | none | final_article | 2016–cutoff | not_machine_readable |
| `llmxive_reviewed_preprints` | llmXive | `community_initiated` (medium) | `false`, `none` (high) | none | earliest_qualifying_evaluation | 2026–cutoff | not_machine_readable |
| `xsci` | XSci | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (medium) | none | first_public_posting | 2026–cutoff | not_machine_readable |
| `airaxiv` | AiraXiv | `author_initiated` (medium) | `true`, `ratings` (medium) | none | first_public_posting | 2025–cutoff | not_machine_readable |
| `cadernos_de_linguistica` | Associação Brasileira de Linguística (Abralin) | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | none | final_article | 2020–cutoff | not_machine_readable |
| `orvium` | Orvium Labs, S.L.U. | `author_initiated` (medium) | `true`, `unknown` (low) (provisional) | none | first_public_posting | 2020–cutoff | not_machine_readable |
| `hydrosphere` | Tsinghua University Press | `author_initiated` (high) | `true`, `binary_mechanistic_rule` (medium) | none | first_public_posting | 2024–cutoff | not_machine_readable |
| `jnos` | Student Network for Open Science e. V. | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | none | first_public_posting | 2022–cutoff | not_machine_readable |
| `mboc_preprint_highlights` | American Society for Cell Biology (ASCB) | `community_initiated` (high) | `false`, `none` (high) | none | earliest_qualifying_evaluation | 2022–cutoff | not_machine_readable |
| `journal_of_the_academy_of_public_health` | Real Clear Foundation | `author_initiated` (high) | `true`, `none` (medium) (provisional) | none | first_public_posting | 2025–cutoff | not_machine_readable |
| `bioverlay` | biOverlay (volunteer editorial team) | `community_initiated` (high) | `false`, `narrative` (high) | none | earliest_qualifying_evaluation | 2018–2019 | not_machine_readable |
| `the_winnower` | The Winnower | `author_initiated` (medium) | `true`, `ratings` (medium) | none | first_public_posting | 2014–2016 | not_machine_readable |
| `grassroots_journals` | Grassroots Journals | `community_initiated` (medium) | `false`, `ratings` (low) (provisional) | none | earliest_qualifying_evaluation | 2018–2018 | not_machine_readable |
| `error` | Psychology of Digitalisation Lab, University of Bern | `mixed` (medium) | `false`, `ratings` (high) | none | earliest_qualifying_evaluation | 2024–cutoff | not_machine_readable |
| `faculty_opinions` | Faculty Opinions Ltd (H1) | `community_initiated` (high) | `false`, `ratings` (high) | none | earliest_qualifying_evaluation | 2022–2024 | not_machine_readable |
| `joss` | Open Journals (fiscal sponsor: NumFOCUS) | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | joss_catalogue | final_article | 2016–cutoff | machine_readable |
| `wikijournal` | WikiJournal User Group | `author_initiated` (high) | `true`, `binary_editorial_decision` (low) (provisional) | wikiversity | final_article | 2014–cutoff | machine_readable |
| `ucl_open_environment` | UCL Press | `author_initiated` (high) | `true`, `binary_editorial_decision` (high) | crossref | first_public_posting | 2019–cutoff | machine_readable |
| `qualitative_criminology` | Journal of Qualitative Criminal Justice & Criminology | `author_initiated` (high) | `true`, `binary_editorial_decision` (medium) | none | earliest_qualifying_evaluation | 2021–2022 | not_machine_readable |

Coverage "cutoff" means an open series ending at `analysis_cutoff_date`
(`config/run.yaml`). `partial_coverage` and `defunct` explain why a row's
counts are limited; `register_only` rows carry blank analytical values,
never zero. A quantified row whose selector matches no record in any of
its complete scopes is a selector defect and publishes no count
(`selector_no_match`, D-047), never a zero. Copernicus counts
discussion preprints of 29 hand-verified journals (D-027); EGUsphere-era
preprints count only when attributed to a verified journal, so that part of
the series is a lower bound. Access Microbiology has a run-derived start
rather than an assumed 2023 boundary. The 30 `register_only` rows have
`data_source: none`: they satisfy the inclusion criteria, but no selector
in a source admitted for counting is in use for them. Those sources are
Crossref, Sciety and, for a row that names it, the catalogue or list of
the service itself (`joss`, D-104; `wikijournal`, D-105). `wikijournal`
is counted but provisional: it publishes its own series and stays outside
the group tables. A
quantified Sciety row whose group is absent from the docmaps index
retrieved by the same run publishes no count either (`source_not_covering`,
D-058): the index lists only groups enabled for docmaps by Sciety; the
group cells it belongs to are published without it and name it (D-061).
The approved cutoff is 2026-09-30; 2026 is `year_to_date`.

## How to run

Requirements: Python 3.10 or later and the packages in `requirements.txt`
(`pip install -r requirements.txt`). `requirements-lock.txt` pins every
package of the environment in which the test suite was run (Python 3.14.3
on Windows; `pip install -r requirements-lock.txt`). Set `run_id`,
`analysis_cutoff_date` and `mailto` in `config/run.yaml` before each run;
the environment variable
`PRC_MAILTO`, when set, overrides the configured `mailto` without editing
the tracked file.

```
python -m src.common.register --validate     # register schema and vocabularies
python -m src.common.register --export       # regenerate both CSV registers
python -m src.run_pipeline --list            # show the stage order
python -m src.run_pipeline --stages all      # run every stage
python -m src.run_pipeline --stages extract_crossref_works --force-new-walk   # new walk despite a complete one
python -m src.run_pipeline --stages normalise,analyse                        # offline stages, from existing interim files
PRC_MAX_REQUESTS=0 python -m src.run_pipeline --stages extract_crossref_peer_reviews   # replay from the stored walks of the run: complete walks are reused and the interim files rebuilt; the first request stops the stage (RequestBudgetExhausted, logged as request_budget_exhausted) and leaves a failed walk record for the scope it refused
PRC_OPENALEX_API_KEY=<key> python -m src.run_pipeline --stages openalex_diagnostics   # D-066 diagnostics after analyse (contacts the OpenAlex API; rows in data_quality_log.csv only)
python -m src.run_pipeline --stages report                                  # figures and checksums after diagnostics
python -m pytest                             # test suite (offline; no API is contacted)
python tools/check_register_prefixes.py      # one-off register check: resolves one known work and one known review DOI per quantified Crossref row and compares owner prefix and member with the declared scopes (contacts the Crossref API; run by the maintainer before an extraction)
PRC_RAW_STORE=<raw store root> python -m pytest tests/test_manifest_checksums_match.py
python tools/check_walk_shape.py --run <run_id> --raw-root <raw store root>   # walk-shape check after a run: repeated cursor, page count vs total-results, mid-walk short page, record on two pages (rule 5 reads the raw store; --no-raw for the manifest-only rules); rule 6 checks zero-item Sciety walks against the run's docmaps index snapshot (or --sciety-index <stored index response>); exit 1 on an issue, 2 when inconclusive
python tools/audit_text.py --tokens <path outside the repository> --history
python tools/append_dq_rows.py <rows.csv> [--dry-run]   # insert preset rows into data/processed/data_quality_log.csv after the last preset row, written by the same CSV writer as the analysis stage (minimal quoting, LF); rows arrive as a CSV with the log's header or as the + lines of a unified diff
```

Run `report` last because it writes `reports/CHECKSUMS.txt`, including the
checksum of `data_quality_log.csv`, which diagnostics may update.

Stage order, fixed in `src/run_pipeline.py`:

1. `extract_crossref_works` — one cursor walk per `works__<prefix>__<type>` or `works__issn_<issn>__<type>` scope (journal-article, posted-content) → `data/raw/crossref/<scope>/…`, split per row by DOI regex into `data/interim/crossref_works__<row_id>.csv`
2. `extract_crossref_peer_reviews` — one walk per `works__<prefix>__peer-review` scope over every declared review prefix (10.21956, 10.5256, 10.68336, 10.3310, …) plus the declared evaluation-record scopes (PCI: `works__10.24072__journal-article`) → `data/interim/crossref_peer_reviews__<row_id>.csv` (one line per review DOI, `is-review-of` target and `asserted_by`) and `crossref_peer_reviews__unattributed__<prefix>.csv`
3. `extract_sciety_evaluations` — one walk of the unfiltered index per run (`index`, scope `index__all`, the coverage probe of D-058) and one paginated walk per group (`index?publisheraccount=<group page URL>`) → `data/raw/sciety/evaluations__<group_slug>/…`, `data/interim/sciety_evaluations__<group_slug>.csv`; `index_coverage` per group in the run manifest; publisher-account mismatch hard-fails normalisation
4. `extract_joss_catalogue` — for a register row counted from the catalogue of published papers of JOSS (D-104): one page-numbered walk, read until two empty pages and checked by reading the first page again → `data/raw/joss_catalogue/…`, `data/interim/joss_catalogue_works__<row_id>.csv`; requests nothing when no row is counted from the catalogue
5. `extract_wikiversity_reviewed` — for a register row counted from Wikiversity (D-105): the discussion pages that use the review template, the Wikidata item and statements of every article page and the Crossref journal articles under the DOI prefix of the journals → `data/raw/wikiversity/…`, `data/interim/wikiversity_works__<row_id>.csv`; requests nothing when no row is counted from Wikiversity
6. `normalise` — `src/normalise/clean_and_normalise.py`: record-level layer `data/processed/records_<row_id>.csv` (work, evaluation and relation lines; canonical identifiers; evaluation identity; source-precision dates) plus `normalisation_summary.json`; rows with a blocked scope get no file
7. `analyse` — `src/analyse/build_aggregates.py`: work-level decisions `data/processed/works_included.csv`, `analysis_manifest.json`, run counts in `data_quality_log.csv`, every table in `reports/tables/*.csv|md`
8. `openalex_diagnostics` — `src/extract/openalex_diagnostics.py` (D-041, D-066): resolves in OpenAlex by DOI (batches of at most 100) the included works of every item with counts whose `data_source` is `crossref` or `both` (35 in `run_20261201_01`; two of them, `biophysics_colab` and `rapid_reviews_infectious_diseases`, are counted from Sciety with Crossref as the cross-check; their works are resolved by `work_doi`, the works of the other rows by the DOI of the counting record) and, where a source id is configured, retrieves the source's yearly counts; tests the residual Gates Open Research / VeriXiv works (no Crossref relation from either side) for a shared OpenAlex work id. Output: `openalex_volume_check` and `openalex_pair_signal` rows in `data_quality_log.csv`, raw responses under `data/raw/openalex/…`, a summary under `openalex_diagnostics` in the run manifest. Nothing from OpenAlex enters a record file, `works_included.csv`, a table or a figure; a failed or capped walk yields no row and blocks nothing. Requires `PRC_OPENALEX_API_KEY` (never read from a tracked file, never written to a sidecar); per-run request cap in `config/sources.yaml`. Run it again after any re-run of `analyse` (complete walks are reused without requests)
9. `report` — `src/report/make_reports.py`: Figures 1–5, 7, 8 in `reports/figures/*.png|svg` (matplotlib, Agg backend) and `reports/CHECKSUMS.txt` over processed files, tables and figures. Figures 2, 3 and 8 draw group cells that are lower bounds with a dotted hatch; each such figure is a lower bound and excludes the rows named in the table footnotes and in its own footer (D-061). Figure 8 stacks the all-rows total by the register row of each work's earliest counting event, merging rows below 1,000 works over the whole period into `Other`

Extraction is idempotent: raw HTTP responses are immutable
(`data/raw/<source>/<scope>/<run_id>/<walk_id>/page_<n>/attempt_<k>.*`; the
root can be moved with `PRC_RAW_STORE`), the accepted-page manifests in
`data/manifests/<run_id>/` record the SHA-256 of every accepted response and
the terminal state of every walk, and `logs/extraction_<run_id>.jsonl` is the
per-attempt log. A complete walk is reused by later invocations; an
interrupted or rejected walk is closed and a new `walk_id` starts from the
first page — walks are never resumed in place. An incomplete or failed scope
writes no interim file for any dependent row and the stage exits with an
error naming those rows (D-031). Expected runtime depends on Crossref polite-pool
throughput; the F1000-platform and Copernicus scopes are the largest cursor
walks. Extraction scripts are run only locally by the maintainer; nothing in
this repository contacts an API during tests.

Crossref completion requires an empty items list or an absent `next-cursor`,
and an accepted item total matching first-page `total-results` within the
configured tolerance (D-035). A short non-empty page with a continuation
is followed and logged as a page-level `short_page` anomaly. Missing
`next-cursor` remains an anomaly and cannot override the item-total check.
Every request repeats the original query parameters with the `next-cursor`
from the immediately preceding response. The default tolerance is zero;
scope-specific overrides and their reasons are in `config/sources.yaml`.
A scope whose single cursor walk loses
records between cursor steps is listed in `pagination.windowed_scopes`
and walked per date window at tolerance 0 (D-045 option c, D-057): the
unwindowed `total-results` is probed before and after the pass, and the
scope is complete only when every window walk is complete and the window
totals sum to both probes.
Sciety follows continuation links
until exhaustion, independently of Crossref's total check (D-034).

Stages 6, 7 and 9 read only local files (interim CSVs, run manifest, register).
They derive each row's technical state from the run manifest: a row is
analysed only when every primary scope has a selected complete walk;
cross-check scopes never block a row but are required for
`cross_source_confirmed` evaluation identity. Blank cells in the tables are
never zeros — `observation_status`, `extraction_status` and
`source_observability_status` say why a cell is blank. A class or all-rows
cell is blank only when a member row in range
carries `unknown_scope`, `pending_run` or `selector_no_match`, or its scope
is not complete; `not_applicable` and `observed_zero` members never block
the sum, and the `blocking_rows` column names the blocking row (D-038,
D-061). Members with partial coverage are counted and named in
`lower_bound_rows`; Sciety rows whose group is absent from the index are
left out and named in `excluded_rows`; such a cell is a lower bound
(`coverage = partial_coverage`, D-061). The only all-row total is the
deduplicated `unique_works_all_rows_year.csv`; its per-row attribution is
`unique_works_all_rows_by_row_year.csv`.

Copernicus attribution uses any of three signals: `is-preprint-of`, a
verified journal title, or an incoming Crossref peer-review `is-review-of`.
The peer-review stage refreshes per-record `attribution_basis` from complete
selected walks. Unattributed preprints stay in interim with `included=false`
and `exclusion_reason=no_journal_attribution`; attributed records still need
final eligibility checks. Affected years carry `partial_known_scope` in
`coverage_matrix`, independently of `partial_year` (D-032).
A first-public-posting row whose eligibility event names `posted-content`
(eLife Reviewed Preprints, Access Microbiology) admits a work only through a
posted-content record; journal-article-only stems are excluded as
`no_posting_record`, and `register_summary.csv` counts the eligible range
only (`n_works_outside_eligible_range`; D-060). ResearchHub was
reassessed (D-089) and is in the register as the row
`researchhub_funding_proposals` (`not_machine_readable`).

## Repository layout

```
config/      platforms.yaml|csv, excluded_candidates.yaml|csv, classification_scheme.md,
             sources.yaml, run.yaml, audit_allowlist.yaml
docs/        analysis_plan.md, data_dictionary.md, decisions.md, limitations.md,
             register_construction.md (how the candidate list was assembled),
             zenodo_description.md (description text for the archive record),
             search_log.csv and candidate_log.csv (the search for register
             candidates and its outcomes), axis2_reading_log.csv (one line
             per quote read from the pages of the register rows),
             reviews/ (responses to the external review and the internal
             pre-submission review, 2026-11-05; response to the internal
             review of 2026-12-02)
src/         run_pipeline.py; common/ (config, register, identifiers, log, dates,
             http, raw_store, manifest, walk, interim, eligibility, aggregates,
             correspondence, preprint_pairs, cross_row_pairs, run_state,
             windows, windowed_walk),
             extract/ (selectors, crossref_common, crossref_works,
             crossref_peer_reviews, sciety_evaluations, joss_catalogue,
             wikiversity_reviewed, openalex_diagnostics),
             normalise/ (clean_and_normalise, sciety_integrity), analyse/
             (build_aggregates), report/ (make_reports)
tools/       audit_text.py (repository text audit), check_register_prefixes.py
             (owner-prefix and member check of the register against Crossref),
             check_walk_shape.py (post-run cursor-walk shape check against the
             walk manifests and the local raw store; Sciety index coverage),
             append_dq_rows.py (inserts preset rows into the data-quality log),
             build_release_archive.py (builds the release archive and its
             checksums), check_f1000_early_years.py, datacite_probe.py and
             datacite_offline_check.py (checks cited in docs/decisions.md)
tests/       pytest suite and fixtures
data/        raw/ (outside Git), interim/ (outside Git), processed/, manifests/
             (walk manifests per run; probes/ with the single probe files
             that docs/decisions.md cites by name and checksum), probes/
             (one folder per check with all that the check produced: its
             script where one was kept, request log, stored responses and
             derived tables)
reports/     tables/, figures/, CHECKSUMS.txt
logs/        extraction_<run_id>.jsonl (outside Git)
(root)       README.md, CITATION.cff, LICENSE, LICENSE-DATA, datapackage.json
             (machine-readable schema of the CSV tables), pyproject.toml,
             requirements.txt, requirements-lock.txt
```

## Data availability

The repository tracks configuration, documentation, the data-quality log,
the page manifests, the published tables and figures and `reports/CHECKSUMS.txt`
(D-056). Harvested records are not tracked: for each run they are deposited
as a release archive. Release 1.7.0 deposits the snapshot of
`run_20261201_01` validated by the reproduction check S13 (the stages from
the stored responses to the tables and figures are repeated offline and
every file is compared by checksum; data baseline 26fe2d2) as
`prc-platform-dataset_run_20261201_01_v1.7.0.zip` (104,505,801 bytes): 804
payload files — `data/interim/*` (101 CSV files plus `.gitkeep`),
`data/processed/records_*.csv`, `works_included.csv`,
`normalisation_summary.json`, `analysis_manifest.json` (48 files) and a copy
of `data/manifests/run_20261201_01/` (654 files) — plus `SHA256SUMS.txt`
with the digest of each file (805 ZIP members). The same sums and the sum of
the archive itself are in
`reports/release_archive_run_20261201_01_v1.7.0.sha256`. Archive SHA-256:
`59e2949c3cecf002365f04d22cf60c3a837a1ef7ec2959a19fbe5c22ca961ee1`.
The data-quality log is kept in the repository only.
The archive is no longer identical to the one deposited for this run
on 2026-12-04
([10.5281/zenodo.24815426](https://doi.org/10.5281/zenodo.24815426)) and to
the archive of 2026-12-07
([10.5281/zenodo.24916446](https://doi.org/10.5281/zenodo.24916446)),
which remain available. The stored responses and the requests are
unchanged: no harvest was made, and the 654 manifest files are the same.
The records and the counts of one row differ: `pci_recommendations` was
read again from the stored responses after the correction of its selector
(D-049, note of 2026-12-31), which changes two interim files, the record
file of the row, `works_included.csv`, `normalisation_summary.json`,
`analysis_manifest.json` and `SHA256SUMS.txt`; the other 798 members are
identical, byte for byte. Outside the archive, the status of one series
differs: the register and the tables publish `metaror` as a lower bound
(D-064, note of 2026-12-31).
Zenodo DOI of this archive:
[10.5281/zenodo.25795446](https://doi.org/10.5281/zenodo.25795446);
all versions of the
dataset: [10.5281/zenodo.23812672](https://doi.org/10.5281/zenodo.23812672).
The archive was built by `tools/build_release_archive.py` against the S13
evidence of 26fe2d2: snapshot and evidence hashes checked before and after
the build, the ZIP re-extracted and every payload hash verified.

The archives of the preceding runs remain available and unchanged:
`run_20261102_01` under
[10.5281/zenodo.24015301](https://doi.org/10.5281/zenodo.24015301) (its
first deposit, of 2026-11-02, under
[10.5281/zenodo.23891928](https://doi.org/10.5281/zenodo.23891928)) and
`run_20261027_01` under
[10.5281/zenodo.23812673](https://doi.org/10.5281/zenodo.23812673). How
the two archives of `run_20261102_01` differ is recorded in the note of
2026-11-06 to D-056 in `docs/decisions.md`.

## Licensing

- `LICENSE` — MIT License; applies to the code in `src/`, `tools/` and
  `tests/`, to the scripts kept under `data/probes/` and to
  `pyproject.toml`, `requirements.txt` and `requirements-lock.txt`.
- `LICENSE-DATA` — Creative Commons Attribution 4.0 International (CC BY 4.0);
  applies to `config/`, `data/processed/`, `data/manifests/`, `reports/`
  and `docs/`, to the probe outputs under `data/probes/` and to
  `README.md`, `CITATION.cff` and `datapackage.json`.
- The probe outputs under `data/probes/` hold metadata read from the
  sources that each probe names; CC BY 4.0 applies to the compilation,
  not to the source metadata as such.
- Raw HTTP responses under `data/raw/` are not part of the repository; when
  shared, they carry the source terms recorded in `config/sources.yaml`
  (Crossref REST API, Sciety, JOSS catalogue, Wikiversity, Wikidata,
  OpenAlex).
- The interim and record files in the release archive are derived from
  Crossref metadata (CC0 / no restriction, per `config/sources.yaml`),
  from Sciety docmap identifiers, dates and URLs, from JOSS catalogue
  entries (DOI, title, dates, state) and from Wikiversity page titles,
  Wikidata item ids and DOIs; CC BY 4.0 applies to the
  compilation and to the derived fields, not to the source metadata as
  such (`docs/zenodo_description.md` carries the same statement for the
  archive record).

## Citation

Citation metadata is in `CITATION.cff`. Source code and documentation:
<https://github.com/essentia2020/prc-platform-dataset>; the release
archive of each run is on Zenodo (see Data availability). The dataset is a supplement to the seminar presentation listed there under
`references` (`isSupplementTo`; seminar page with the recording:
<https://www.universiteitleiden.nl/en/events/2026/09/crossing-the-chasm-the-publish-review-curate-model-and-the-future-of-peer-review>);
the dataset DOI 10.5281/zenodo.25795446 and the release date
2026-12-31 of the 1.7.0 archive are recorded in `CITATION.cff`.

## Authorship and tooling

The analytical code in src/, tools/ and tests/ was written with the
assistance of Perplexity. During the verification of the register, some of
the public pages of the services were retrieved and read with Perplexity
Computer; the other pages were saved and read by the researcher. Automated
reading was stopped where the terms of a service or its robots.txt file do
not permit it. Parts of the documentation were proofread with Perplexity
and reviewed by the researcher. All design, classification and
data-handling decisions recorded in docs/decisions.md were taken by the
researcher, who reviewed the code and its outputs and bears final
responsibility for the integrity of the data. Every value entered in the
register was checked by the researcher against the page recorded as
evidence.

## Related publications

The PRC definition follows Corker, Waltman and Coates (2024).

## Limitations

Counts describe the machine-readable part of the PRC landscape as
reconstructed from a recorded retrieval: Crossref sees only deposited DOIs
and `peer-review` records, Sciety only groups that joined it, deposition
practice changes over time, and counting events differ by row. SciPost counts
final articles; Copernicus counts discussion-preprint entry into public
discussion for individually verified journals. Full statement:
[Limitations](docs/limitations.md).

## Future work

1. Validation of the classification scheme and of the platform list with
   the expert community (preprint-review and open-peer-review practitioners;
   for example the ASAPbio, Sciety, PCI, eLife and PREreview teams).
2. Verification of the extracted counts directly with the platforms
   (per-platform data confirmation).
3. OpenAlex as a diagnostic source (D-066). Two of the three permitted
   uses run as the `openalex_diagnostics` stage: the per-row volume check
   (every item with counts whose `data_source` is `crossref` or `both`;
   one `openalex_volume_check` row each) and the Gates Open
   Research–VeriXiv pair signal on the D-041 residual (one
   `openalex_pair_signal` row). `run_20261201_01` left 35 rows of the
   first kind and one of the second; both leave rows in the data-quality
   log only. Two of the 35, `biophysics_colab` and
   `rapid_reviews_infectious_diseases`, are counted from Sciety with
   Crossref as the cross-check; their works are resolved by `work_doi`,
   the works of the other rows by the DOI of the counting record. Still open: source-level yearly counts (deferred
   because the OpenAlex source of a merged Copernicus record is the final
   article, D-066 follow-up 2), and the topic, country and citation
   enrichment for the article, which is done outside the release pipeline
   on the CWTS OpenAlex dump and will be recorded by one preset
   data-quality row naming the snapshot. OpenAlex never enters a record
   file, table or figure.
4. Extension of the platform register with additional attributes describing
   outputs and review-transparency features of each platform.
5. Review of the Gates Open Research / VeriXiv pairs after the first
   complete run: the pairing itself is implemented (D-041, `preprint_pair`
   on the VeriXiv row; `is-preprint-of` on the VeriXiv record,
   `has-preprint` on the Gates Open Research version-1 record, either side
   suffices; one line per pair in `cross_platform_overlap.csv` with the
   side(s) observed in `correspondence_basis`); the share of pairs asserted
   from one side only and the OpenAlex residual signal (D-066) are to be
   reported in the limitations.
6. Access Microbiology coverage start: resolved by `run_20261102_01` 
  (D-017, D-060); the start is re-derived from every complete run, and a run 
  without qualifying events would return the row to `unknown_scope`.
7. Generalised preprint–article pairing: implemented (D-092). The 106
   cross-row pairs of `run_20261201_01` (104 of them with a work of eLife
   Reviewed Preprints) are counted once in the deduplicated tables; each
   pair has one line in `cross_platform_overlap.csv`, with the other
   identifier in `paired_work_id`. Row series are unchanged.
8. Three indicator families instead of one group sum: public posting,
   public evaluation and curation outputs measured separately per series,
   so that group comparisons no longer add posting, evaluation and
   final-article events along a classification axis (external review
   2026-11; see `docs/limitations.md`, "Group tables sum series with
   different counting events").
9. Denominators for adoption claims: a stated reference population (all
   series, series active in a year, series with one value of
   `evaluation_outcome`, or works
   of a discipline) before any statement about PRC adoption, with a
   sensitivity check separating longstanding discussion journals from
   evaluation services launched after 2019 (external review 2026-11).
