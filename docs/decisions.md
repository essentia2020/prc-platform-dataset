# Decision log — PRC Platform Dataset 1.7.0

Numbered record of every design, classification and process decision. 
Each entry states the date, the question, the options considered, the 
decision, the evidence URL(s) and who decided. Every entry, D-001 through 
D-109 and Q-1 through Q-5, carries decided_by: researcher. D-027 through
D-031 document preparation choices; D-032 through D-035 record the decisions 
on extraction, 2026-10-20, and govern their implementation; D-036 through D-041 
record the decisions on normalisation, analysis and reporting, 2026-10-20; D-042 
records the decision on repository history, 2026-10-20; D-043 and D-044 record 
the decisions of 2026-10-26 on two register rows whose Crossref records changed 
owner or primary identifier; D-045 records the decision of 2026-10-26 on 
Crossref walk completion and per-scope tolerance; D-046 through D-054 record the 
decisions of 2026-10-27 on the structural findings of run_20261026_01 (withdrawn 
review records, owner prefixes and the selector_no_match guard, evaluation records 
deposited under work types, companion items, VeriXiv, seven provisional 
F1000-infrastructure rows, repeated-slash DOIs, the Rapid Reviews cross-check); 
D-055 and D-056 record the decisions of 2026-10-27 on the audit boundary for harvested 
text and on keeping harvested records outside the repository; D-058 records the decision 
of 2026-10-28 on verifying Sciety index coverage per run; D-060 through D-062 record 
the decisions of 2026-10-28 to 2026-10-31 on the posting-record gate, group cells as 
lower bounds and the Gates Open Research data_status (D-059 was merged into D-061); 
D-063 through D-065 record the decisions of 2026-10-31 on Crossref peer-review records 
as the primary source for The Unjournal, MetaROR and Review Commons. D-066 records the 
decision of 2026-11-02 on the three permitted uses of OpenAlex. D-067 through D-075 
record the decisions of 2026-11-05 on the external review of 2026-11 and the internal 
pre-submission review, 2026-11-05 (both F1000Research DOI forms; cross-row preprint 
and version pairs; two observed decision and disclosure fields; MetaROR on the 
configuration axis; provisional flags cleared; the JMIRx Bio row and the PRC Alliance 
pending candidates; evaluation event dates and the tie-break; one relation line per 
review and target; criterion 1 and the Review Commons workflow history); dated notes 
of 2026-11-05 are appended to D-007 and D-011. Confidence and 
decision status are independent: a decided classification may retain medium or low 
confidence without being provisional.
D-076 records the 2026-11-05 approval in
principle of notice identification and its implementation of 2026-11-21.
D-077 and D-078 record the decisions of 2026-11-14 on DataCite as a
source through row-declared repository selectors and on the Octopus
counting rule; Octopus stays `register_only` until the extraction is
implemented.
D-079 through D-089 record the decisions of 2026-11-15 on the eight pending
candidates of D-072, the re-verification of the twelve earlier exclusions,
automated evaluation outputs and the `evaluation_mode` field, the journals
hosted on Episciences, two candidates found through the Early Evidence Base
filter, and Preprint Club; D-090 and D-091 record the decisions of
2026-11-16 on the findings of an independent review of those decisions and
of its completion audit.
Dated notes of 2026-11-15, 2026-11-16 and 2026-11-23 are appended to D-013,
D-016, D-026, D-028, D-033, D-069, D-072, D-078, Q-3 and Q-5; they record
what D-079 through D-091 change in those entries.
D-092 through D-099 record the decisions of 2026-11-21 to 2026-11-23 on
cross-row pairs, the search protocol, the six candidates deferred to this
release, the UCL Open: Environment row, the boundaries of the ScienceOpen
and SciPost rows, the status `resolved` of the data-quality log and
editorial texts in the Copernicus row.
D-100 through D-103 record the decisions of 2026-11-24 to 2026-11-27 on
the evidence required of a candidate, on results of evaluation read
without payment, on the candidate log and on the seven rows entered from
it.
D-104 records the decisions of 2026-11-28 on the catalogue of published
papers of the Journal of Open Source Software as the source of the `joss`
row.
D-105 records the decisions of 2026-11-28 and 2026-11-29 on the list of
reviewed works on Wikiversity as the source of the `wikijournal` row.
D-106 records the decision of 2026-12-01 on Crossref peer-review records
as the source of the `peerref` row; dated notes of 2026-12-01 are
appended to D-058, D-092, D-093 and Q-5.
D-107 records the decision of 2026-12-02 on the field
`machine_readable_source` of the excluded candidates; dated notes of
2026-12-02 are appended to D-033 and D-092.
D-108 and D-109 record the decisions of 2026-12-27 on recording the workflow
configuration as two features, with the column `prc_configuration`
withdrawn, and on the test for `publishes_work`.
Decision entries in this log are identified by decision number, date and subject.

---

## D-001: Qeios: two register rows with separate classifications

- **Date:** 2026-10-19
- **Decided by:** researcher
- **Question:** How should Qeios be represented, given that it hosts works
  under its own DOI prefix and also registers public reviews of works hosted
  elsewhere?
- **Options considered:** (a) one row for the organisation; (b) two rows,
  one per counting event, linked by `organisation_id`; (c) hosted works only.
- **Decision:** (b). Two register rows with separate classifications:

| Field | `qeios_hosted_works` | `qeios_external_works` |
|---|---|---|
| `organisation_id` | qeios | qeios |
| `prc_role` | integrated_platform | review_service |
| Axis 1 `initiation_class` | `author_initiated`, confidence `medium` | `community_initiated`, confidence `medium` |
| Axis 2 `prc_configuration` | `approval_threshold`, confidence `medium` | `review_or_curation_service`, confidence `high` |
| `counting_event` | first public posting of a hosted work that has ≥1 deposited public review | earliest public Qeios review of a work hosted outside 10.32388 |
| `status` / coverage | `active`; `partial_coverage` (deposition discontinuity after 2024) | `dormant` (registration of external reviews largely ceased after 2022); `partial_coverage` |
| `evidence_url` | https://www.qeios.com/publishing-policy ; https://www.qeios.com/about ; https://www.qeios.com/plans | https://www.qeios.com/publishing-policy plus the Crossref `is-review-of` targets themselves |

- **Rationale:** For hosted works, evaluation is triggered by the authors'
  act of posting on the platform; the platform then invites reviewers
  (including automated invitation) and admits volunteered reviews, which is
  the same structure as other author-submission platforms, so spontaneous
  reviewers do not make the class `mixed`. The optional Version-of-Record
  step requires at least four reviews with average ratings above a defined
  threshold, which places the hosted series in `approval_threshold`; the
  `configuration_note` states that the step is optional and author-triggered
  and that the Version of Record may be published by its authors. For
  external works, the reviewed articles and preprints were never submitted
  to the platform and were selected by the platform or its reviewers; the
  selection mechanism is not documented on the current website, hence
  confidence `medium` and `model_since` noting the 2021–2022 concentration.
  A hosted work is included only when its first public posting and at least
  one qualifying public review are dated on or before `analysis_cutoff_date`
  and present in the completed retrieval. The two rows are never summed;
  `cross_platform_overlap.csv` must show zero overlap between them by
  construction (pipeline test).
- **Evidence:** https://www.qeios.com/publishing-policy ;
  https://www.qeios.com/about ; https://www.qeios.com/plans

## D-002: SciPost: `author_initiated` (high) / `hybrid_public_discussion` (high)

- **Date:** 2026-10-19
- **Decided by:** researcher
- **Question:** How is SciPost classified on both axes, and what is its
  counting event?
- **Options considered:** (a) `core_publish_first` (public refereeing of a
  posted submission); (b) `hybrid_public_discussion` (public refereeing
  followed by a binding editorial decision); (c) comparator (conventional
  journal).
- **Decision:** `author_initiated` (high) on axis 1;
  `hybrid_public_discussion` (high) on axis 2.
- **Rationale:** After an Editor-in-charge is assigned, a public Submission
  Page is opened for invited and contributed reports, comments and author
  replies; the Editorial College then takes a binding publish-or-reject
  decision by vote. Public discussion followed by a conventional editorial
  decision is the defining test of `hybrid_public_discussion`. The
  `configuration_note` records the differences from Copernicus: the
  Submission Page may be removed from public view after rejection or
  withdrawal unless the authors ask to keep it, and the editorial
  recommendation itself is not public. Consequently the `counting_event` is
  publication of the work (Crossref `journal-article` under 10.21468,
  excluding `10.21468/scipost.report.*`): rejected submissions are not
  deposited, so the series measures published works that underwent public
  refereeing, not all submissions. Evidence fields:
  `public_review_reports = true`, `reviewer_identity_disclosed = optional`,
  `public_author_response = true`, `summary_assessment = false`,
  `approval_status_public = false`. Authors' ability to suggest or exclude
  referees is a variation of author submission and does not
  create a second entry route.
- **Evidence:** https://scipost.org/submissions/editorial_procedure ;
  https://scipost.org/submissions/editorial_workflow ;
  https://scipost.org/EdCol_by-laws

## D-003: Licensing split

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** Which licences apply to code and to data, and with which
  directory scopes?
- **Options considered:** (a) MIT for code, CC BY 4.0 for data with the
  directory scopes below; (b) a single licence for everything; (c) CC0 for
  data.
- **Decision:** (a). `LICENSE` = MIT, scope `src/`, `tools/`, `tests/`.
  `LICENSE-DATA` = CC BY 4.0, scope `config/`, `data/processed/`,
  `reports/`, `docs/`. README has a "Licensing" section naming both files
  and their directory scopes; `data/raw/` responses carry the source terms
  recorded in `config/sources.yaml`.
- **Evidence:** https://opensource.org/license/mit ;
  https://creativecommons.org/licenses/by/4.0/

## D-004: Repository-history audit

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** Is the repository new (history audit from the first commit)
  or pre-existing (history rewrite or a documented starting revision)?
- **Options considered:** (a) new repository, audit covers every commit
  from the initial commit; (b) pre-existing repository with history rewrite;
  (c) pre-existing repository with a documented starting revision.
- **Decision:** (a). The repository is new. `tools/audit_text.py --history`
  covers all commits from the initial commit; no starting-revision
  limitation is documented. History rewriting remains prohibited without
  explicit user approval.
- **Evidence:** not applicable (process decision).

## D-005: Raw-response storage

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** Are immutable raw responses tracked in Git, stored with
  Git LFS, or kept outside the repository with checksums tracked?
- **Options considered:** (a) outside the repository, checksums tracked;
  (b) Git LFS; (c) tracked in Git.
- **Decision:** (a). `data/raw/` is excluded from Git. Both manifests — the
  run-level `data/manifests/<run_id>.json` and the accepted-page
  `data/manifests/<run_id>/<walk_id>.manifest.jsonl` — are tracked. Each
  manifest records the SHA-256 of every accepted
  `page_<n>/attempt_<k>.response.json.gz`; `reports/CHECKSUMS.txt`
  references the manifests rather than duplicating hashes.
  `tests/test_manifest_checksums_match.py` verifies bytes against the
  manifests when a local raw store is present (`PRC_RAW_STORE`); otherwise it
  skips with an explicit "raw store absent" message and never passes
  silently. The raw-response archive is deposited as a separate Zenodo
  record linked to the release.
- **Evidence:** not applicable (process decision).

## D-006: Zenodo concept record

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** Will release 1.4.0 use a new Zenodo concept record or
  become a version of an existing concept record?
- **Options considered:** (a) new concept record, no related-identifier
  link to any other dataset record; (b) reuse of an existing concept record.
- **Decision:** (a). New concept record; no related-identifier link to any
  other dataset record. `CITATION.cff` contains no placeholder text: the
  `doi` field is omitted until the DOI is reserved in the
  Zenodo draft and inserted before release freeze. One related identifier is
  added to the Zenodo metadata and to `CITATION.cff:references`: the
  conference presentation registered under R3 in
  `config/audit_allowlist.yaml`, relation `isSupplementTo`. The presentation
  is outside the repository audit and its content is not quoted.
- **Evidence:** https://doi.org/10.5281/zenodo.22787722
- **Note 2026-11-03:** the related work is a seminar presentation (CWTS Research
  Seminars, Peer Review Week 2026, 18 September 2026; seminar page with the
  recording: https://www.universiteitleiden.nl/en/events/2026/09/crossing-the-chasm-the-publish-review-curate-model-and-the-future-of-peer-review).
  The dataset's README and CITATION.cff say "seminar presentation"; the R3
  allow-list string, the Zenodo record 22787722 and the `isSupplementTo`
  link are unchanged.

## D-007: Project structure

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** Is the proposed repository layout approved?
- **Options considered:** the proposed tree; amendments listed below.
- **Decision:** Approved with amendments: `src/common/log.py` (not
  `logging.py`); tracked `data/manifests/`; `.gitignore` excludes
  `data/raw/`, `data/interim/`, `logs/` (keeping `.gitkeep`),
  `.audit_tokens.txt` and `*.audit_tokens*`; `LICENSE-DATA` at the root;
  `--tokens` overrides `PRC_AUDIT_TOKENS` and the audit fails if both are set
  and differ; `tests/test_audit_self_clean.py` fails on a missing, empty or
  zero-token token file; `tests/test_platforms_csv_in_sync.py`,
  `tests/test_audit_self_clean.py` and
  `tests/test_manifest_checksums_match.py` are part of the test listing.
- **Evidence:** not applicable (process decision).
- **Note 2026-11-05 (internal pre-submission review, 2026-11-05, item S4):**
  the three token-dependent tests in `tests/test_audit_self_clean.py` are
  skipped with the reason "maintainer-only: PRC_AUDIT_TOKENS not set" when
  the variable is absent, so that a public clone runs the suite without a
  token file; with the variable set, a missing, empty or zero-token file
  still fails. `tests/test_decision_log_consistency.py` now pins the current
  `CITATION.cff` contract (`repository-code` present; `doi` absent until the
  release freeze, D-006). `tools/audit_text.py` is unchanged.

## D-008: Audit tokens (R1) and voice rule (R4)

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** How are R1 tokens matched, and which process words belong
  to R1 or R4?
- **Options considered:** substring matching; word-boundary matching;
  moving tool-related words to R4.
- **Decision:** R1 matches on regular expressions with word boundaries by
  default; multi-word tokens use `\s+`; all-caps abbreviations are
  case-sensitive, all other tokens case-insensitive. At adoption, the names
  of the five decision reviews and the wording describing how decisions are
  collected were not included in the local token list, because they were
  required vocabulary of this log. Tool
  names and tool-role words are R4 patterns, not R1 tokens. The token file
  is authored and kept locally outside the repository; its content is never
  echoed in any repository file or report.
- **Evidence:** not applicable (process decision).

## D-009: Limitations as a separate file

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** Are limitations kept in `docs/limitations.md` or folded
  into README?
- **Options considered:** (a) separate file with a short README section
  linking to it; (b) README only.
- **Decision:** (a). `docs/limitations.md` is kept; README contains a short
  "Limitations" section that links to it, not a copy.
- **Evidence:** not applicable (process decision).

## D-010: One field for the data source

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** The register-row event map and the register description
  used two names for the same field.
- **Options considered:** keep both; harmonise to one.
- **Decision:** One field, `data_source` (`crossref` / `sciety` / `both` /
  `none`), used everywhere: `config/platforms.yaml`, the data dictionary and
  the register-row event map.
- **Evidence:** not applicable (schema decision).

## D-011: Permitted citations

- **Date:** 2026-10-20 (user ruling)
- **Decided by:** researcher
- **Question:** Which conceptual sources may be cited, where, and in which
  voice?
- **Options considered:** one source only (PRC definition); two sources
  (PRC definition plus workflow-configuration axis).
- **Decision:** Both. The first source is the sole source for the PRC
  definition (README "Definition", `config/classification_scheme.md`). The
  second is the conceptual source for the workflow-configuration axis; it is
  the dataset author's own article and is cited in README "Related
  publications" and in `config/classification_scheme.md` (axis 2 rationale)
  in first-person or neutral voice only — never as third-person
  self-reference; one positive R4 fixture covers this pattern. Both are
  registered in `config/audit_allowlist.yaml` under R3 with exact
  bibliographic strings and are listed in `CITATION.cff:references`
  (together with the presentation of D-006). Author name, ORCID and
  affiliation are legitimate in `CITATION.cff` and are not R1 tokens.
- **Evidence:** see `config/audit_allowlist.yaml` (R3 entries).
- **Note 2026-11-05:** permitted context extended to
  `docs/register_construction.md`, a methodological document of the same
  kind as `config/classification_scheme.md` (two literal spans: the full
  citation and the short form used in the same paragraph).
- Note of 2026-12-30: since D-108 the second source is cited as background
  on the PRC model and its variants; it is not the source of the two
  workflow features.

---

## Decisions, 2026-10-20: platform classification

All entries below record decisions, 2026-10-20. Approval of a method is distinct from
completion of its evidence checks; outstanding checks are stated explicitly.

## D-012: F1000-platform stems: which rows, and splitting of merged sites

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Which F1000-platform stems form register rows, and are
  the renamed sites (Health Open Research, formerly AMRC Open Research;
  Open Research Africa, formerly AAS Open Research) kept as one row each or
  split by DOI stem?
- **Options considered:** (a) one row per currently operating site, with
  DOI-stem patterns covering the former stems (proposed); (b) one row per
  historical stem; (c) a single F1000-platform row.
- **Decision:** (a). One row per current site, with former DOI stems covered
  by `doi_pattern`; site-renaming history belongs in `model_note`.
  Rows: F1000Research, Wellcome Open Research, Gates
  Open Research, Open Research Europe, HRB Open Research, NIHR Open Research,
  Health Open Research, Open Research Africa, Routledge Open Research
  (`medium`, own site not parsed), MedEd Publish (separate counting rule),
  Emerald Open Research (`closed`). Stem patterns are in
  `doi_pattern` and `extraction_selector.crossref.doi_regex`. D-013 specifies
  the separate Gates and VeriXiv series.
- **Evidence:** https://f1000research.com/about ;
  https://www.f1000.com/resources-for-researchers/where-to-publish-your-research/f1000-publishing-venues/

## D-013: Gates Open Research: model change (VeriXiv) in 2024

- **Date:** 2026-10-20
- **Status:** decided; deposit verification remains open for VeriXiv
- decided_by: researcher
- **Question:** Since August 2024 new submissions are first posted as
  preprints on VeriXiv and published on Gates Open Research after passing
  peer review. Does the row keep `approval_threshold` with `model_since =
  2024` and a provisional coverage note, or is a second row needed for the
  VeriXiv stage?
- **Options considered:** (a) one row, configuration unchanged, note and
  `provisional: true` until the first local run shows where the first
  public posting is registered (proposed); (b) second row for VeriXiv
  preprints; (c) close the series at 2024.
- **Decision:** (b). Two series share `organisation_id: gates_f1000`:
  `gates_open_research` has configuration `approval_threshold`, counts v1
  publication, and ends in 2024; `verixiv` counts first preprint posting
  conditional on at least one public review and has `model_since: 2024`.
  VeriXiv remains provisional until Crossref peer-review deposits are
  confirmed by the local run. Both the posting and the qualifying review
  must be dated on or before the cutoff and present in the completed
  retrieval. Non-zero Version-of-Record/preprint overlap between the two
  rows is expected and reported, not a pipeline error. Work identity across
  their distinct DOIs requires explicit correspondence, never a title-only
  match. The zero-intersection test remains specific to the two Qeios rows.
- **Evidence:** https://gatesopenresearch.org/about
- **Note, 2026-11-16:** the provisional status retained here ended with
  D-071 (2026-11-05).

## D-014: Emerald Open Research: closure year

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** The platform site no longer lists approval statuses and the
  content is re-hosted on Emerald Insight as volume 1 (2023); the closure
  date is not stated on the platform site.
- **Options considered:** (a) `status = closed`, `coverage_end_year =
  2023`, `configuration_confidence = medium` (proposed); (b) wait for the
  first local run and set the end year from the last `issued` date.
- **Decision:** (a). `status: closed`, `coverage_end_year: 2023`.
  Retain `configuration_confidence: medium`; clear `provisional`.
- **Evidence:** https://emeraldopenresearch.com/about ;
  https://www.emerald.com/insight/publication/issn/2631-3952

## D-015: Copernicus interactive public peer review: journal list and counting event

- **Date:** 2026-10-20
- **Status:** decided; journal-level verification remains to be completed
- decided_by: researcher
- **Question:** (i) Which Copernicus journals operate interactive public
  peer review (all EGU journals use EGUsphere from 1 January 2025; earlier,
  journal-specific discussion forums)? (ii) Is the counting event the final
  article (`issued`) or the discussion preprint?
- **Options considered:** (i) journals showing a "Preprints" forum on the
  publisher's journal index (proposed) versus a hand-verified list per
  journal; (ii) final article (comparable with SciPost; proposed) versus
  discussion preprint (captures rejected submissions, but the preprint DOI
  stems differ by journal and era).
- **Decision:** Use a hand-verified journal list with an `evidence_url` for
  each journal: interactive review is journal-specific. Count the discussion
  preprint at entry into public discussion, not the final article.
  `configuration_note` must distinguish this from SciPost's final-article
  rule. A generic publisher index is not evidence of interactive review for
  every journal. Discussion preprints may remain observable after rejection;
  no blanket rejected-submission invisibility claim applies to this series.
  Verify journal-specific discussion DOI patterns and EGUsphere journal
  attribution before enabling quantification. Stand-alone EGUsphere records
  without evidence of entry into the selected journal workflows are not
  automatically included.
- **Evidence:** https://publications.copernicus.org/services/public_peer_review.html ;
  https://www.egusphere.net/about/faqs.html

## D-016: JMIRx Med: `mixed` / `core_publish_first` (both medium)

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Editors prospect medRxiv preprints and authors may
  self-nominate; reports are published only with the accepted article.
- **Options considered:** axis 1 `mixed` (proposed) or `author_initiated`
  (if prospecting is marginal); axis 2 `hybrid_public_discussion` (proposed)
  or exclusion as a comparator (if the publicly posted preprint is not
  considered the platform's own publish step).
- **Decision:** `mixed` (medium) on axis 1; `core_publish_first` (medium)
  on axis 2; `prc_role: overlay_journal`. No public discussion precedes the
  decision. Clear `provisional`. This is an explicit row-specific ruling,
  not a claim that an editorial decision is absent; the approved derived
  binding-decision mapping remains a configuration-derived variable.
  The final-article counting event is unchanged by this classification ruling.
- **Evidence:** https://support.jmir.org/hc/en-us/articles/360034752692-What-is-JMIRx ;
  https://xmed.jmir.org/
- **Note, 2026-11-16:** the axis 2 ruling is repeated for the Episciences
  row by D-082, which is `author_initiated` on axis 1. The precedent is the
  configuration ruling only; each such ruling is made per row.

## D-017: Access Microbiology: configuration and `model_since`

- **Date:** 2026-10-20
- **Status:** decided; coverage start resolved in run_20261102_01 (2022, see below).
- decided_by: researcher
- **Question:** Preprint posted before review, reports and decision
  published with DOIs after a conventional accept decision; the start year of
  the open-research-platform model could not be confirmed on the Society's
  site.
- **Options considered:** `hybrid_public_discussion` (proposed, medium)
  versus `core_publish_first`; `coverage_start_year = 2023` versus the first
  year observed in the local run.
- **Decision:** `hybrid_public_discussion` (medium). Clear `provisional`;
  take the series start year from the completed local run, not from 2023.
  Until then `model_since` and `coverage_start_year` are unset. Resolve the
  observed start from qualifying preprint events, not the journal's launch
  year or registration timestamps; do not infer unobserved zeros.
- **Evidence:** https://sciety.org/groups/access-microbiology/about ;
  https://www.microbiologyresearch.org/content/journal/acmi/about
- **Resolved 2026-11-02 (run_20261102_01):** the first posted-content posting
  year is 2022 (DQ-run_20261102_01-025; 850 unique works to the cutoff, none
  outside the eligible range); 2019–2021 are `not_applicable` (pre-model
  articles and abstracts, D-060), not observed zeros. `model_since` and
  `coverage_start_year` stay null under `coverage_start_policy`
  `first_qualifying_event_year_from_completed_run`: every complete run
  re-derives the start and records it in the data-quality log, so a register
  value would duplicate it. The register is amended only if a later run
  resolves a different year.

## D-018: PREreview: `community_initiated` (medium) versus `mixed`

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Any researcher may review any preprint, and a documented
  "request a PREreview" route is open to anyone including authors; a request
  does not commission a review.
- **Options considered:** (a) `community_initiated`, medium (proposed:
  reviewers still self-select); (b) `mixed`.
- **Decision:** (a). `community_initiated` (medium); retain
  `review_or_curation_service` and clear `provisional`.
- **Evidence:** https://prereview.org/request-a-prereview

## D-019: Biophysics Colab: `mixed` (low)

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Curators consider preprints in scope and engage reviewers
  with the authors' consent; authors may also approach the service. The share
  of each route is undocumented.
- **Options considered:** (a) `mixed`, low (proposed); (b)
  `community_initiated` with consent noted; (c) `author_initiated`.
- **Decision:** (a). `mixed` (low); retain `review_or_curation_service`.
  Low confidence records evidence uncertainty, not a pending classification
  ruling; `provisional: false`.
- **Evidence:** https://www.sciencecolab.org/biophysics-colab

## D-020: Life Science Editors Foundation and Life Science Editors: inclusion and class

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Both Sciety groups publish signed editorial assessments of
  preprints; the foundation reviews work of scientists from under-represented
  groups, the company's assessments may be a paid author service. The
  foundation's own site could not be read; the company has no documented
  workflow page.
- **Options considered:** (a) keep both rows as `mixed` (low),
  `provisional: true` (proposed); (b) foundation only; (c) move the company
  to `config/excluded_candidates.yaml` (criterion 3).
- **Decision:** (a). Keep both rows as `mixed` (low) and
  `review_or_curation_service` (medium). Apply Q-3: clear `provisional`
  because the inclusion and classification ruling is now made. Retain the
  evidence limitations in the notes.
- **Evidence:** https://sciety.org/groups/life-science-editors-foundation/about ;
  https://www.lifescienceeditors.org/foundation ;
  https://sciety.org/groups/life-science-editors/about
- Note of 2026-12-28: this entry covers the rows `life_science_editors`
  and `life_science_editors_foundation`.

## D-021: The Unjournal: `mixed` (medium)

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** The service identifies and solicits research and also
  accepts author submissions through documented forms.
- **Options considered:** (a) `mixed`, medium (proposed); (b)
  `community_initiated`.
- **Decision:** (a). `mixed` (medium); retain `review_or_curation_service`.
  `provisional: false`.
- **Evidence:** https://www.unjournal.org/about

## D-022: ASAPbio crowd review rows: status and overlap with PREreview

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Crowd reviews (2021–2024) were posted on PREreview and
  appear as separate Sciety groups (English-language crowd; SciELO
  Portuguese-language crowd). Are both rows kept, with `status = dormant`,
  and the overlap with the PREreview row reported?
- **Options considered:** (a) two rows, `community_initiated` (medium),
  overlap reported in `cross_platform_overlap.csv` (proposed); (b) one row;
  (c) fold into PREreview.
- **Decision:** (a). Keep two dormant series with `community_initiated`
  (medium). Report their overlap with PREreview in
  `cross_platform_overlap.csv`; do not treat shared evaluations as an error.
  Clear `provisional`.
- **Evidence:** https://asapbio.org/crowd-preprint-review
- Note of 2026-12-28: this entry covers the rows `asapbio_crowd_review`
  and `asapbio_scielo_crowd_review`.

## D-023: Arcadia Science: operating status

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** The starting hypothesis was that the service ceased in
  2025; the Sciety group shows evaluation activity through October 2026.
- **Options considered:** (a) `status = active`, as observed (proposed);
  (b) `dormant`.
- **Decision:** (a). `status: active`. Record in `model_note` that the
  "ceased 2025" hypothesis is refuted: only the publishing venue moved in
  December 2025. This dated correction is recorded as a user ruling, 2026-10-20; it
  must not be converted into a service-closure date.
- **Evidence:** https://sciety.org/groups/arcadia-science ;
  https://research.arcadiascience.com/

## D-024: PeerRef: dormant service

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Authors request journal-independent review; the latest
  Sciety activity is dated 2023 and the service site shows no new activity.
- **Options considered:** (a) `status = dormant`, `partial_coverage`,
  open series (proposed); (b) `closed` with `coverage_end_year = 2023`.
- **Decision:** (a). `status: dormant`, `data_status: partial_coverage`,
  and an open series (`coverage_end_year: null`); not a 2023 closure.
- **Evidence:** https://www.peerref.com/ ; https://sciety.org/groups/peerref

## D-025: MetaROR: data source

- **Date:** 2026-10-20
- **Status:** decided; superseded by D-064 (Crossref selector confirmed by probe of 2026-10-31)
- decided_by: researcher
- **Question:** MetaROR publishes reviews and curation statements via
  Sciety; whether it also deposits Crossref peer-review records is unknown.
- **Options considered:** (a) `data_source = sciety` (proposed); (b)
  `both`, to be confirmed in the first local run.
- **Decision:** (a). `data_source: sciety` until the local run provides
  evidence supporting an additional Crossref selector.
- **Evidence:** https://metaror.org/about/ ; https://metaror.org/how-it-works/

## D-026: Excluded candidates and pending verifications

- **Date:** 2026-10-20
- **Status:** decided; pending candidate checks remain required
- decided_by: researcher
- **Question:** ScreenIT (automated screening), GigaScience, GigaByte and
  PeerJ (pre-publication review with published reports) are proposed as
  exclusions; the candidates named in `docs/limitations.md` (ScienceOpen,
  EMBO Early Evidence Base, PubPeer, ResearchHub, hypothes.is journal clubs,
  Episciences, Peeriodicals, Octopus, Researchers.One, Sinai Immunology
  Review Project, preprint comment sections) are recorded with
  `verification_status: pending` or `not_verifiable`.
- **Options considered:** (a) accept the exclusions and complete the
  pending verifications before approving the extraction scripts, adding `register_only` rows
  where criteria 1–3 are met (proposed); (b) leave the pending candidates as
  limitations only.
- **Decision:** (a). Accept the exclusions of ScreenIT, GigaScience,
  GigaByte and PeerJ. Complete the pending candidate verifications before
  approving the extraction scripts. Add `register_only` rows for candidates satisfying criteria
  1–3 without an adequate permitted-source selector; do not treat absence
  of machine-readable records as a substantive exclusion criterion.
- **Evidence:** `config/excluded_candidates.yaml` (per-candidate URLs).
- **Note, 2026-11-15:** the pending checks named here are complete (D-028,
  D-081). The exclusion of ScreenIT is reversed by D-079; the Sinai project
  is a register row; Researchers.One is excluded under criterion 2 (D-081,
  D-090); hypothes.is and Episciences as a platform are excluded under
  criterion 2, verified; the record for preprint comment sections names
  openRxiv as operator.

## Q-1: Analysis cutoff

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Which analysis cutoff should be used?
- **Options considered:** 2026-09-30; 2025-12-31; another specified date.
- **Decision:** Keep `analysis_cutoff_date: 2026-09-30`. Label 2026 as
  `year_to_date`, set `partial_year: true`, and identify the exact cutoff
  in analytical output metadata.
- **Evidence:** not applicable (analysis parameter).

## Q-2: Repository URL and DOI

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** When should the public repository URL be added?
- **Options considered:** now; when the DOI is reserved, before release freeze.
- **Decision:** Add the repository URL together with the
  reserved DOI before release freeze. Omit these fields until their real values are available;
  no placeholders in `CITATION.cff`.
- **Evidence:** not applicable (release metadata decision).
- **Amended 2026-11-02:** the repository was published before the release
  freeze (D-056 note below), so `repository-code` is added to
  `CITATION.cff` now; the `doi` field still waits for the reserved DOI.

## Q-3: Provisional flag

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Does confidence below high imply a provisional classification?
- **Options considered:** confidence-driven provisional status; explicit
  unresolved-ruling status.
- **Decision:** Clear `provisional` on ruling. Medium confidence alone never
  sets `provisional`; retained low or medium confidence documents uncertainty.
  D-013 explicitly retains VeriXiv's provisional status pending deposit
  confirmation. Coverage and selector readiness are separate from
  classification confidence and must not be concealed by clearing a flag.
- **Evidence:** not applicable (classification governance).
- **Note, 2026-11-16:** a conditional ruling keeps the flag until the stated
  check is made (D-091, item 9; first applied in D-082). Medium or low
  confidence alone still never sets it. The VeriXiv flag kept by D-013 was
  cleared by D-071.

## D-027: Copernicus: hand-verified journal list and discussion-preprint selectors

- **Date:** 2026-10-20
- **Status:** decided; confirmed by user ruling, 2026-10-20
- decided_by: researcher
- **Question:** Which Copernicus journals operate interactive public peer
  review, and how are their discussion preprints selected (D-015)?
- **Method:** every journal listed on the publisher's journal index was
  checked on its own `peer_review/` page; the DOI stems on each journal's
  preprint listing page were recorded as descriptive evidence.
- **Result:** 29 journals verified as operating interactive public peer
  review (each with `evidence_url`, `verified_on` and two
  `journal_specific_doi_regex` entries); 10 journals verified as
  conventional review and listed under
  `journals_not_using_interactive_review` with their own evidence URL.
  Three DOI regimes exist: `<stem>d-<volume>-<page>-<year>` (former
  Discussions journals, 2001 onwards), `<stem>-<year>-<number>` (journal
  discussion forums) and `egusphere-<year>-<number>` (EGUsphere; all EGU
  journals from 2025-01-01, several journals earlier; journals of other
  owners keep their own stems).
- **Options considered:** (a) `register_only` until every regime can be
  attributed; (b) `quantified` with the journal-specific regimes attributed
  by DOI and an explicit EGUsphere attribution rule whose carrying field is
  confirmed in the local run; (c) count every EGUsphere preprint.
- **Decision:** (b). `register_status: quantified`, `data_status:
  machine_readable`, `selector_status: verified_journal_list`. EGUsphere also
  hosts stand-alone preprints without journal relation (community comments
  only), so an EGUsphere preprint counts only when its Crossref record is
  attributed to a verified journal (`relation.is-preprint-of` resolving to
  a verified-journal article, or the journal title in `container-title` /
  `group-title`); unattributed EGUsphere preprints are reported per year in
  the quality log (DQ-010) and never counted. (c) is rejected because it
  would count works that never entered interactive review. The attributed
  series is a lower bound in the EGUsphere regime; D-032 governs attribution
  and also accepts an incoming Crossref peer-review relation as evidence.
- **Evidence:**
  https://publications.copernicus.org/services/public_peer_review.html;
  https://www.egusphere.net/about/faqs.html; per-journal URLs in
  `config/platforms.yaml`.

## D-028: Disposition of the pending candidates (D-026)

- **Date:** 2026-10-20
- **Status:** decided; confirmed by user ruling, 2026-10-20
- decided_by: researcher
- **Question:** Which of the pending candidates satisfy inclusion criteria
  1–3 on their own websites?
- **Decision:**
  - ScienceOpen — criteria 1–3 met (post-publication public reviews of
    indexed works by named members; author-invited reviews also exist):
    new row `scienceopen_reviews`, `register_only`, `data_source: none`
    until Crossref review deposits are confirmed in a later pass.
  - Octopus — criteria 1–3 met (publish-first record with a public Peer
    Review publication type); DOIs are minted through DataCite, outside the
    permitted sources: new row `octopus`, `register_only`.
  - Peeriodicals — criteria 1–3 met (editor-selected existing works,
    solicited public reviews, published decisions; collections updated in
    2025): new row `peeriodicals`, `register_only`; previously marked
    `not_verifiable`, now verified.
  - ResearchHub — excluded, criterion 3: the platform's own pages describe
    two different workflows on the verification date (preprint-first open
    paid review versus a registered-reports journal reviewing funding
    proposals); re-assess when the documentation stabilises.
  - PubPeer — excluded, criterion 2 (user commenting, no structured output
    attributable to the service, no identifiers).
  - EMBO Early Evidence Base — excluded, criterion 2 (aggregator of
    evaluations produced by other register rows).
  - Episciences — `not_verifiable` in this pass (documentation site did not
    respond; about page silent on the review sequence).
  - Sinai Immunology Review Project — `not_verifiable` (domain does not
    resolve).
  - hypothes.is journal clubs, Researchers.One and preprint comment
    sections remain as recorded in D-026.
- **Evidence:** per-candidate URLs in `config/excluded_candidates.yaml` and
  `config/platforms.yaml`.
- **Note, 2026-11-15:** superseded for ResearchHub (D-089) and for the Sinai
  project and Researchers.One (D-081); amended for Episciences (D-081, D-082)
  and hypothes.is (D-081). No record of this entry remains `not_verifiable`.

## D-029: Sciety retrieval: per-publisher index and group identity

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** How is each Sciety group retrieved and recognised?
- **Options considered:** (a) one full-index walk filtered locally; (b) one
  paginated walk per group with the documented
  `index?publisheraccount=<group page URL>` filter, verified locally
  against the docmap `publisher.account.id`.
- **Decision:** (b). The group page URL (`https://sciety.org/groups/<slug>`)
  is the scope key; the group id shown on each group page is stored as
  `group_id` so that docmaps are accepted under either account form.
  Publisher-account mismatches hard-fail normalisation under D-034.
  The slug of the Rapid Reviews\Infectious Diseases group is
  `rapid-reviews-covid-19` (the former slug returns 404) and was corrected.
- **Evidence:** https://sciety.org/docmaps/v1/ (endpoint documentation);
  group pages linked from `config/platforms.yaml`.

## D-030: Crossref retrieval scopes and interim attribution

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** How are Crossref walks organised for rows sharing a prefix?
- **Decision:** One cursor walk per scope `works__<prefix>__<type>`; rows
  are split from a shared scope by their DOI regex (never by bare prefix).
  Peer-review scopes include the separate review prefixes declared by rows
  (`review_doi_prefix`, for example 10.21956 for the F1000 family). A review
  record is attributed to a row by its targets (`is-review-of` DOI matching
  the row's work selector), by an explicit `review_doi_regex`, by
  `container-title`, or — for `qeios_external_works` — by targets outside
  the row prefix. Review records claimed by no row are kept in
  `crossref_peer_reviews__unattributed__<prefix>.csv`; a fourth target flag
  `missing` marks records without any `is-review-of` relation. Rows with a
  pending selector (VeriXiv) are not extracted until the selector is
  confirmed.
- **Evidence:** `src/extract/selectors.py`; `docs/data_dictionary.md` §4.

## D-031: Walk life cycle, manifests and selection

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Decision:** Every attempt (accepted or rejected) is stored before the
  next request; files are opened in exclusive-create mode so no raw file is
  ever overwritten. Walk manifests are append-only JSONL named
  `<source>__<scope>__<walk_id>.manifest.jsonl` under
  `data/manifests/<run_id>/`; a definitive 4xx (other than 429) after page
  1, or a source payload reporting an unusable cursor, closes the walk as
  `incomplete_restarted` and a new walk starts from the initial cursor (at
  most three restarts per invocation); an exhausted attempt budget closes
  the walk as `failed`. A walk left `in_progress` by an interrupted process
  is closed as `incomplete_restarted` at the next invocation, never resumed.
  Crossref completion requires terminal page evidence and the first-page
  total check (D-035); Sciety follows the separate continuation rule
  (D-034). Only complete
  walks are flattened; an interim file for a row is written only when none
  of the row's scopes is blocked, and the stage exits with an error naming
  the blocked rows. HTTP 429 and 5xx are retried with the configured
  backoff, honouring `Retry-After` and the `X-Rate-Limit-*` headers.
- **Evidence:** `src/common/{http,raw_store,manifest,walk}.py`; tests in
  `tests/test_raw_store_and_walks.py`.

## Implementation note: location of the eligibility and cell conventions

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Decision:** The cutoff rule, the event map and tie-break, the
  four-valued evaluation identity, the parent-resolution check, the
  configuration-derived `binding_publication_decision` and the cell
  conventions (blank versus zero, `not_observable` priority, partial year,
  additivity) are implemented once in `src/common/eligibility.py` and
  `src/common/aggregates.py` so that the boundary tests exercise the exact
  functions later used by `src/analyse/`.
- **Evidence:** `tests/test_eligibility_rules.py`,
  `tests/test_aggregate_conventions.py`, `tests/test_dates_cutoff.py`.

## D-032: Copernicus attribution and coverage

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Which signals attribute an EGUsphere preprint (C-1)?
- **Options:** attributed lower-bound series; all EGUsphere preprints;
  register-only fallback.
- **Decision:** attributed lower-bound series. Any of `is-preprint-of` to a
  verified journal article, a verified journal title in the record, or a
  Crossref peer-review record with `is-review-of` targeting the preprint is
  sufficient. Store all matching signals in `attribution_basis` per record.
  Pre-EGUsphere discussion DOIs are attributed by DOI pattern. Unattributed
  preprints remain in interim with `included=false` and
  `exclusion_reason=no_journal_attribution`.
- **Coverage:** `coverage_matrix` marks affected years `partial_known_scope`
  with the lower-bound limitation. The separate `partial_year` field
  retains the cutoff-year flag. Use the register-only fallback only if none
  of the three signals appears in the completed local run.
- **Implementation:** rebuild attribution after both works and review scopes
  complete; record signals, selected walks and yearly unattributed totals in
  the run manifest. An attributed interim record has blank `included`
  pending final cutoff and eligibility checks, not an automatic inclusion.
- **Authority:** C-1 ruling (user ruling, 2026-10-20); controls the attribution rule
  in D-027. The code-location note is retained without a decision number so
  D-032 through D-035 correspond to C-1 through C-4; Git history is unchanged.
- Note 2026-11-05 (repair): the implementation line above was only half
  applied. `refresh_journal_attribution`, which joins the `is-review-of`
  targets of the selected peer-review walks to the EGUsphere work records,
  ran at the end of the peer-review stage only; the works stage wrote the
  preliminary bases (`doi_pattern`, `is_preprint_of`, `journal_title`) and
  left them. The interim rebuild from the stored walks of run_20261102_01 at
  84a7a67 (D-050 companion regex) ran the works stage alone, so every
  `peer_review_is_review_of` value of the row was lost: in the deposited 1.4.0
  interim the signal stood on 13,378 of 67,837 work records (9,600 together
  with `is_preprint_of`, 90 with `is_preprint_of` and `journal_title`, 38 with
  `journal_title`, 3,650 alone); in the rebuilt interim it stood on none, and
  the 3,650 records attributed by review evidence alone became
  `no_journal_attribution`. Of these, 3,547 had been counted to the cutoff
  (2022: 92, 2023: 180, 2024: 268, 2025: 590, 2026: 2,417) and 103 were already
  excluded as `future_event`; `unique_works_to_cutoff` of the row fell from
  67,054 to 63,507. The Copernicus yearly series at both `9269f60` and
  `c0fd61f` on `origin/main` was wrong for 2022–2026. Both commits were
  publicly available for several hours before the repair. This was an
  implementation error in the interim rebuild associated with 84a7a67,
  not a change to the attribution or eligibility rules. The
  peer-review interim was untouched (111,803 evaluation records, 79,631
  distinct `is-review-of` targets before and after) and the run manifest kept
  `peer_review_is_review_of` among `signals_observed`; the loss was confined
  to `crossref_works__copernicus_interactive_public_peer_review.csv` and the
  processed files derived from it. Repair: `refresh_journal_attribution` now
  runs at the end of both Crossref stages and joins the review evidence
  whenever the selected review walks of the run are complete; when they are
  not (a works-only run before the peer-review stage) it leaves the row as
  written and logs `journal_attribution_deferred`, and each completed join
  logs `journal_attribution_refreshed` with the signals observed. A regression
  test runs the peer-review stage, re-runs the works stage against the stored
  walks and asserts that the interim and the manifest entry are unchanged and
  that no request was made. The tables are regenerated locally by re-running
  the peer-review stage against the complete walks of run_20261102_01 under
  `PRC_MAX_REQUESTS=0` (every walk is reused; a first request would stop the
  stage) followed by normalise, analyse, openalex_diagnostics and report; the expected row value is 67,054, and any other value is
  accounted for work by work before the release freeze.
- Note 2026-11-05 (replay-check specification correction): the external
  D-032 checker and command sheet incorrectly required four values in
  `journal_attribution_refreshed.signals_observed`. That field, like
  `attribution.<row_id>.signals_observed` in the run manifest, is the union
  of attribution bases observed on EGUsphere records only. For the accepted
  replay of run_20261102_01 the exact expected values are `is_preprint_of`,
  `journal_title`, and `peer_review_is_review_of`. `doi_pattern` remains a
  valid per-record `attribution_basis` for pre-EGUsphere discussion DOIs;
  it is not an EGUsphere signal and must not be added to this event to make
  the checker pass. The checker expectation is corrected, not the
  attribution rule, event semantics, interim data or processed outputs.
  Regression tests cover both cases: all three EGUsphere signals alongside
  a pre-EGUsphere DOI-pattern record, and a DOI-pattern-only population
  with an empty EGUsphere signal set. The total 67,054, snapshot
  `2026-11-05T09:55:03Z`, deposit-identical interim hash, zero-request
  checks and all other replay gates remain unchanged.
  The regenerated outputs were pushed as 7011dac before the corrected
  command sheet arrived; 9affb3c subsequently applied the explicit
  public-error disclosure without changing those outputs. Production S13
  is bound to `9affb3c97af4eb2d8612242d392278485cfd148e`; this docs/test
  follow-up does not silently advance that baseline.

## D-033: Candidate dispositions and ResearchHub reassessment

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Confirm the candidate dispositions (C-2)?
- **Options:** accept D-028; change individual candidate dispositions.
- **Decision:** accept D-028. ResearchHub remains excluded and carries
  `reassess_by: documentation_stabilised_before_release_freeze` in `config/excluded_candidates.yaml`; expose
  the optional scheduling field in the CSV export.
- **Authority:** C-2 ruling (user ruling, 2026-10-20).
- **Note, 2026-11-15:** ResearchHub is reassessed and becomes a register row
  (D-089); its record and its `reassess_by` value are removed. State of the
  file on 2026-11-23: The field is kept and is filled for 2 record(s):
  `coscience`, `embo_press`.
- **Note of 2026-12-02:** the field is filled for 6 records: `embo_press`,
  `coscience`, `fteval`, `jxprag`, `movement_sport_sciences` and
  `compositionality`. The last four are `pending`; the value names the
  observation on which the candidate is assessed again.

## D-034: Sciety pagination and publisher integrity

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Group-filtered walk or full-index walk (C-3)?
- **Decision:** paginated walk per group using
  `publisheraccount=<group URL>`. Record the decoded query parameters,
  including that parameter, in every request sidecar. Preserve it across
  continuation pages. At the normalisation boundary, any docmap with an
  absent or different publisher account causes a hard failure, including
  docmaps without evaluation outputs; silent dropping is forbidden.
  Configured UUID and slug URLs identifying the same group are equivalent.
- **Fallback:** full-index retrieval with explicit group partitioning;
  never silently change retrieval scope after a filtered response fails.
- **Completion:** separate from Crossref. Validate every `articles` array,
  follow configured continuation links until absent/null, and require no
  unresolved `has_more` indicator. Empty pages with a continuation do not
  terminate the walk. Malformed or conflicting continuation values, endpoint
  or group changes and repeated continuation URLs fail. Continuation-field
  paths are configuration assumptions to confirm during the local run.
- **Authority:** C-3 ruling (user ruling, 2026-10-20); governs D-029.

## D-035: Crossref completion and restart budget

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Completion and restart conditions (C-4)?
- **Options:** three restarts per invocation; manual restart after each
  rejected cursor.
- **Decision:** retain the three-restart budget and immutable walk ids.
  Complete only when a page returns fewer items than requested `rows`
  (including an empty following page) AND the accepted-page item total
  equals the first page's `total-results`. An empty first page is complete
  only when `total-results == 0`. Any nonzero tolerance must be configured
  with a reason and recorded in the manifest; default tolerance is zero.
  Missing `next-cursor` is an anomaly, never completion evidence by itself.
- **Manifest:** record the rule, terminal evidence, first-page total,
  accepted item total, difference, tolerance and reason. Preserve page-level
  anomalies. Total mismatches withhold the scope and dependent rows.
- **Configuration test:** assert no `sort` with cursor pagination; runtime
  URL construction rejects that combination as well.
- **Authority:** C-4 ruling (user ruling, 2026-10-20); governs D-031. Sciety completion
  is defined independently in D-034.

---

## Decisions, 2026-10-20: normalisation, analysis and reporting

## D-036: Requirement of a qualifying evaluation is read from the register

- **Date:** 2026-10-20
- **Status:** decided (user ruling, 2026-10-20: option (c) accepted)
- decided_by: researcher
- **Question:** How does the analysis know that a posting-counted row also
  needs at least one qualifying public evaluation on or before the cutoff
  (Qeios hosted works; VeriXiv once quantified)?
- **Options:** (a) a hard-coded list of row ids in the analysis module;
  (b) a new boolean register field; (c) derive the requirement from the
  existing `eligibility_events` text with a fixed pattern and a test that
  pins the derived set.
- **Decision:** (c). `requires_evaluation()` matches `at least one
  [qualifying] [public] review|evaluation` in `eligibility_events`; rows
  counted by `earliest_qualifying_evaluation` never need the extra gate.
  `tests/test_binding_decision_consistent.py` pins the derived set to
  exactly `{qeios_hosted_works, verixiv}` by set equality and size, so any
  change to the set — additions included — fails the test until the register
  edit is reviewed and the pin is updated deliberately.
- **Authority:** instruction §9.2 (register-row event map); user ruling, 2026-10-20.

## D-037: Cross-check scopes never block a row

- **Date:** 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Does an incomplete `role: cross_check` scope (for example
  Sciety for eLife, Crossref for Rapid Reviews) withhold the row's counts?
- **Options:** (a) every scope of a row blocks; (b) only primary (counting)
  scopes block; cross-check scopes are reported separately.
- **Decision:** (b). `src/common/run_state.py` derives `extraction_status`
  from primary scopes only; the state of cross-check scopes is written to
  `analysis_manifest.json` and `normalisation_summary.json`. A cross-check
  scope that is not complete confirms nothing: evaluation identity stays
  `doi_confirmed` or `source_only`, never `cross_source_confirmed`.
- **Authority:** instruction §9.4, §9.6, §9.7.
- Note of 2026-12-28: stated directly. The count of a row is taken from its
  primary scopes only. A cross-check scope, complete or not, adds no work to
  a count and removes none; it bears only on the identity status of an
  evaluation. `docs/data_dictionary.md` says the same of blocking ("a
  cross-check never blocks a count").

## D-038: Group cells, blocking statuses and deduplication by earliest event

- **Date:** 2026-10-20
- **Status:** decided; amended by D-061 (group cells: `partial_coverage` 
  members no longer blank a group cell, they are counted and named in 
  `lower_bound_rows`); amended by D-017 (resolved 2026-11-02: the Access 
  Microbiology start is re-derived by every complete run and is not written 
  to the register as `model_since` / `coverage_start_year`).
- decided_by: researcher
- **Question:** How are class and configuration cells formed when a member
  row cannot contribute, and to which row is a work shared by several rows
  attributed in the deduplicated tables?
- **Options:** (a) sum the available rows and footnote the gap; (b) blank
  the group cell when a member row blocks it; attribute a shared work to the
  row holding its earliest counting event.
- **Decision:** (b), amended. A group cell is blank only if a member row
  whose eligible range covers the year carries `unknown_scope` or
  `pending_run` (source observability) or `partial_coverage` (coverage) for
  that year, or if that member's extraction is not complete (an incomplete
  or failed scope never contributes to any output, §9.4). `not_applicable`
  and `observed_zero` members never block the sum. Every group table carries
  a `blocking_rows` column (`row_id:status; …`) and its Markdown twin lists
  each blank cell with the blocking row and status as a footnote.
  Deduplicated tables attribute a shared work to the row holding its
  earliest counting event (ties: earlier interval start, then `row_id`); the
  all-rows table also publishes the per-class attribution used by Figure 3.
  Access Microbiology: until the first local run its years from launch
  onwards are `pending_run`, not `unknown_scope`; after a complete run the
  observed first counting year becomes `model_since` / the coverage start
  (to be written into the register, with the run recorded in the
  data-quality log) and earlier years become `not_applicable`. A complete
  run without any qualifying event leaves the row `unknown_scope`.
- **Tests:** `tests/test_total_equals_sum_of_years.py` (sum rule, blocking
  vocabulary, `not_applicable` members never blank a group,
  `partial_coverage` member blanks and is named in the footnote).
- **Authority:** instruction §6, §8.3, §9.4; user ruling, 2026-10-20.

## D-039: Vocabulary additions, including the transient `pending_run`

- **Date:** 2026-10-20
- **Status:** decided (user ruling, 2026-10-20: accepted, `pending_run` added)
- decided_by: researcher
- **Question:** What do `extraction_status` and `source_observability_status`
  say for register-only rows, for a complete scope whose coverage start is
  unresolved, and for a run-deferred coverage start before the first run?
- **Decision:** `extraction_status = not_applicable` for rows without any
  primary scope; `source_observability_status = unknown_scope` for complete
  scopes with an unresolved start and `pending_run` before the first
  complete run of such a row; `observation_status` keeps `register_only` and
  `not_applicable` as distinct values. Figure 4 draws `register_only` as its
  own category. `pending_run` is transient: the release test
  `tests/test_release_no_pending_run.py` asserts that it is absent from every
  file under `reports/tables/`.
- **Authority:** instruction §8.3, §9.4; docs/data_dictionary.md §6;
  user ruling, 2026-10-20.

## D-040: Data-quality log — single file, preset rows immutable, run rows identified

- **Date:** 2026-10-20
- **Status:** decided (user ruling, 2026-10-20: accepted with amendments)
- decided_by: researcher
- **Question:** How do observed counts reach `data_quality_log.csv`?
- **Decision:** one file. Preset rows (`origin = preset`) are never
  overwritten by a run. The analysis stage appends one row per observed
  (`row_id`, `issue_type`) with `origin = run`, the `run_id`, the selected
  `walk_id`(s) of the row's primary scopes, `status = observed` and
  `issue_id = DQ-<run_id>-<nnn>`; rows of the same `run_id` are replaced on
  re-run, rows of other runs are kept. Measured issue types:
  `placeholder_relation`, `withdrawn_record`, `missing_event_date`,
  `ambiguous_cutoff_date`, `retrospective_deposit`, Copernicus
  `partial_source_coverage`, and `other` for a coverage start resolved from
  the run. OpenAlex-based diagnostics (Q-4 / D-041) may only appear here.
- **Tests:** `tests/test_data_quality_log_single_file.py`.
- **Authority:** instruction §5.1, §8.10; user ruling, 2026-10-20.

## D-041: Overlap correspondence basis and the Gates / VeriXiv pair

- **Date:** 2026-10-20
- **Status:** applied 2026-11-02 (user ruling, 2026-10-20 on Q-4: option a;
  implemented after VeriXiv deposit confirmation, D-051, and before
  release freeze; run_20261102_01 onwards)
- decided_by: researcher
- **Question:** On what basis does `cross_platform_overlap.csv` establish
  that two rows count the same work?
- **Decision:** `canonical_work_id` equality now, recorded in the
  `correspondence_basis` column. After VeriXiv deposit confirmation and before 
  release freeze the Gates Open Research /
  VeriXiv pairs are resolved from both sides — `is-preprint-of` on the
  VeriXiv record and `has-preprint` on the Gates Open Research record —
  because reciprocal relations were partially missing from the Crossref REST
  API between November 2025 and March 2026; a pair established from either
  side counts, and the side(s) observed are recorded in
  `correspondence_basis`. OpenAlex may be used only as a diagnostic in the
  data-quality log, never as a source for `cross_platform_overlap.csv`.
- **Implementation (2026-11-02):** pairs come from Crossref relations only:
- `is-preprint-of` on the VeriXiv posted-content record and `has-preprint`
  on the Gates Open Research version-1 record. A pair asserted by either
  side counts; `correspondence_basis` records the sides observed
  (`is_preprint_of`, `has_preprint`, `is_preprint_of+has_preprint`). The
  paired work takes the article's canonical identifier on both rows and
  its evaluation relations follow it, so the preprint keeps its qualifying
  review. Row series are unchanged; the deduplicated tables count the pair
  once, on the row of its earliest counting event (while VeriXiv is
  provisional it is outside those tables, so the pair sits with the Gates
  Open Research row there); `cross_platform_overlap.csv` carries one line
  per pair. Targets outside either row's DOI pattern, non-DOI targets and
  records related to several counterparts (conflicts, logged) never pair;
  titles never pair. Declared in `extraction_selector.crossref.preprint_pair`
  on the VeriXiv row; built in `src/common/preprint_pairs.py` from
  `relation_json` of both rows' interim work records. The residual (no
  relation from either side) is the input of the OpenAlex pair signal of
  D-066, which never establishes a pair and in run_20261102_01 found none
  on the residual.
- **Evidence:** `tests/test_preprint_pairs.py` (7 tests: one side each,
  both sides, no relation with identical titles, conflict, foreign and
  non-version-1 targets); `normalisation_summary.json` → `preprint_pairs`
  (n_pairs, by_basis, n_conflicts).
- **Authority:** D-013; docs/data_dictionary.md §6; user ruling, 2026-10-20.

## D-042: Repository history starts at the first published commit

- **Date**: 2026-10-20
- **Status:** decided
- decided_by: researcher
- **Question:** Does the published repository history include the preparatory working commits made before the first local data run?
- **Options considered:** (a) publish the full working history; (b) start the published history at one consolidated initial commit and keep the working history in a private archive.
- **Decision:** b. The published history begins at the initial commit. The preparatory working history is not published and is retained outside the repository. This complements D-004: the history audit covers every published commit from the initial commit onward.
- **Evidence:** not applicable (process decision).

## D-043: MedEdPublish: records under the former prefix are retrieved through the owner prefix

- **Date:** 2026-10-26
- **Status:** decided
- decided_by: researcher
- **Question:** Works posted on the AMEE platform (2016 to November 2021) carry DOIs under 10.15694, and a Crossref query filtered by prefix 10.15694 returns no records. Are these years observable, and how is the row configured?
- **Options considered:** (a) register_only for the row; (b) coverage_start_year 2021; (c) no coverage change, because the Crossref prefix filter selects by current owner and the 10.15694 records are already retrieved within the 10.12688 scope.
- **Decision:** c. The local run holds 1,573 records under 10.15694/ within the completed works__10.12688 scopes, issued 2013–2021 (2016:166, 2017:227, 2018:302, 2019:258, 2020:332, 2021:194), and the ISSN 2312-7996 count of 2,127 is consistent with these plus the 10.12688/mep.* records. launch_year, model_since and coverage_start_year remain 2016; the 94 records of 2013–2015 predate the publish-first open-review model (2016 relaunch) and are not_applicable. The 10.15694 prefix scope is removed from the row's extraction selector as always empty; the DOI regex is unchanged. data_status is reviewed: posting records are complete for 2016 onward, so partial_coverage is replaced by machine_readable unless a reason other than the absence of AMEE-era review records is documented; the absence of review records 2016–2021 stays in the data-quality log and limitations.
- **Evidence:** https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-filters/ (prefix = DOI owner prefix); https://www.crossref.org/blog/what-can-often-change-but-always-stays-the-same/ (DOIs keep their prefix after title transfer); https://mededpublish.org/articles/11-1 (2016 relaunch, transfer to F1000 in November 2021); local interim counts and ISSN count as stated.

## D-044: Emerald Open Research: quantified through an ISSN-based scope

- **Date:** 2026-10-26
- **Status:** decided; implementation of the version-correspondence rule for the 10.12688 launch record pending.
- decided_by: researcher
- **Question:** The platform's DOIs under 10.35241 are aliased in Crossref to primaries under 10.1108/EOR-*, registered in 2024 after re-hosting on Emerald Insight. Do the primaries preserve the original publication dates, and can the row be quantified?
- **Options considered:** (a) register_only, data_status not_machine_readable; (b) quantify through the 10.1108 primaries retrieved by ISSN, with the issued date as counting event.
- **Decision:** Decision: b. A request for an aliased 10.35241 DOI returns the 10.1108 primary; the primary keeps the original dates (example 10.1108/eor-03-2023-0018, issued 2022-11-03, created 2024-01-17; created is diagnostic only). The ISSN 2631-3952 query returns 154 records: 151 journal-article (issued 2019:19, 2020:53, 2021:30, 2022:32, 2023:17) and 3 title-level journal records, excluded by type. The row is quantified through an ISSN-based scope (issn:2631-3952, type journal-article) with selector 10.1108/eor-; coverage 2019–2023, status closed (D-014), data_status machine_readable. Counting event: the earliest issued date among the work's retrieved records (§5.1 rule); other records of the work carry record_flag later_version. One work has two records: 10.12688/emeraldopenres.13140.1 (issued 2019-06-07, relation.new_version → 10.35241/emeraldopenres.13140.2, which Crossref resolves to 10.1108/eor-03-2023-0005, issued 2019-12-09). It is counted once, at 2019-06-07, with canonical_work_id 10.1108/eor-03-2023-0005 and correspondence_basis version_stem+alias+relation; the row holds 150 unique works. For every other primary no other record is retrievable, so its own issued date is the counting event. Because a primary carries the issued date of the last original version, a work whose versions span calendar years is counted in the later year; titles carry no version tag, so the share of such works is not recoverable — recorded as a date_semantics row in the data-quality log. The title-duplicate check returned exactly one pair, the 13140 case above; no unresolved pairs remain.

 
- **Evidence:** https://community.crossref.org/t/adding-redirects-for-aliased-dois-in-the-rest-api/13138 (aliased DOI resolves to the prime record); https://www.emerald.com/eor (closure); https://api.crossref.org/works/10.35241/emeraldopenres.14791.1 and https://api.crossref.org/works?filter=issn:2631-3952&rows=0 (results as stated, retrieved 2026-10-26); https://api.crossref.org/works/10.12688/emeraldopenres.13140.1; https://api.crossref.org/works/10.35241/emeraldopenres.13140.2 (resolves to 10.1108/eor-03-2023-0005).

## D-045: Crossref completion: terminal evidence and per-scope total tolerance

- **Date:** 2026-10-26
- **Status:** decided
- decided_by: researcher
- **Question:** The first local run closed five scopes as failed. Three ended on a short non-empty page far below total-results with the total stable (10.1099 journal-article at pages 13 and 29 of 72; 10.2196 journal-article at page 20 of 44; 10.1162 journal-article at page 31 of 57). Two ended with a small total mismatch while total-results moved during the walk (10.12688 journal-article: −21 of 30,184; 10.5194 posted-content: +4 of 238,421). How are the two situations handled under D-035?
- **Options considered:** (a) treat a short page as terminal and raise the tolerance for every scope; (b) a short non-empty page is not terminal — follow next-cursor until an empty items list or an absent next-cursor — and set tolerances only for scopes whose total-results demonstrably moved; (c) split large scopes into created-date windows.
- **Decision:** b. This makes the "including an empty following page" clause of D-035 explicit and is not a change of rule. Terminal evidence is an empty items list or an absent next-cursor; short pages are recorded as page-level anomalies and counted in short_pages. Every cursor request repeats the full query with the next-cursor of the immediately preceding page. total_tolerance stays 0 by default; config/sources.yaml carries total_tolerance_overrides for works__10.12688__journal-article (50) and works__10.5194__posted-content (25), each with a reason stating that the result set is not stable during multi-minute cursor walks on the current Crossref REST API; tests/test_request_rejection.py pins exactly this set of overrides and requires a non-empty reason. The three short-page scopes completed on re-walk with delta 0 (71,761; 56,184; 43,236 records). Option c is kept in reserve for scopes that fail the total check repeatedly.
- **Evidence:** walk_end lines in data/manifests/run_20261026_01 for the five scopes named; https://community.crossref.org/t/changes-to-cursors-filtering-and-sorting-in-the-rest-api/16246 (cursor behaviour since 24 August 2026); https://www.crossref.org/documentation/retrieve-metadata/rest-api/tips-for-using-the-crossref-rest-api/ (no next-cursor at the end of a result set).

## D-046: Emerald Open Research review records withdrawn at source
**Context:** run_20261026_01 found 150 works and 0 evaluation records for
`emerald_open_research`. The known review handle
10.21956/emeraldopenres.14208.r26506 now carries HS_ALIAS to
10.1108/EOR-03-2023-0005 (set 2025-11-19), the article's own primary DOI;
Crossref REST returns 404, `issn:2631-3952,type:peer-review` = 0, DataCite
404, and none of the 22,612 10.21956 review records carries the
`emeraldopenres` stem. 
**Decision:** the evaluation count of the row is 0 by
observation and the row carries the preset `no_review_records` entry
(DQ-013). The alias is not resolved as `has-review`: that would equate an
evaluation identifier with a work identifier. No additional scope is
declared. Limitations name the case beside MedEd Publish; the analysis-plan
rule on Emerald review attribution is qualified accordingly.

## D-047: NIHR Open Research owner prefix 10.3310; selector_no_match guard
**Context:** the row selected 10.12688/nihropenres; 10.12688/nihropenres.14023.1
returns 404. NIHR Open Research is registered under 10.3310 (ISSN 2633-4402:
522 journal-articles, 956 peer-review records), a prefix shared with the
NIHR Journals Library (3,513 journal-articles). The run published
`observed_zero` for 2021–2026 and `unique_works_to_cutoff = 0`. 
**Decision:**
(a) the selector moves to 10.3310 with a stem regex for works and reviews,
scopes `works__10.3310__journal-article` and `works__10.3310__peer-review`;
(b) a quantified row whose selector matches zero records across all its
complete scopes yields `not_observable` with
`source_observability_status = selector_no_match` and a data-quality entry,
never `observed_zero`; the row blocks every group it belongs to. The zeros
of run_20261026_01 for this row are not observations and are not committed.
Open Research Europe showed the same condition (0 work records) and is
covered by D-048.

## D-048: Review and work scopes by owner prefix: F1000Research 10.5256, Open Research Europe 10.68336 
**Context:** F1000Research review records are
deposited under 10.5256 (member 2560; 30,184 records) and were not walked.
Open Research Europe records — works 10.12688/openreseurope.* and reviews
10.21956/openreseurope.* — are owned by prefix 10.68336 (member 13904;
2,596 journal-articles, 5,198 peer-review records) and are invisible to the
10.12688 / 10.21956 owner-prefix walks; the run produced 0 works and 0
reviews for the row. 
**Decision:** the Crossref `prefix` filter selects by
current owner, not by DOI string; every row declares the owner prefixes
that hold its records. F1000Research adds `review_doi_prefix 10.5256`;
Open Research Europe uses `prefix 10.68336` for works and reviews. Review
attribution remains relation-based. The equality of 30,184 (10.5256
peer-review) and 30,184 (10.12688 journal-article in the run; 30,185 live
on 2026-10-27) is a coincidence of two unrelated populations. Rows with
ownership split across prefixes (Digital Twin, Cobot: part of the 10.21956
review records owned by 10.1080) declare every owning prefix with a stem
regex.

**Note 2026-12-02:** in run_20261201_01 three review records of Open
Research Europe (10.21956/openreseurope.25473.r74397, .r76610 and .r76614,
created 2026-10-30) are owned by member 2560 under 10.21956, while member
13904 owns 5,211 under 10.68336. The row now declares both owner prefixes
for reviews (`review_doi_prefix` 10.68336 and 10.21956); works stay under
10.68336. See DQ-027.

## D-049: Peer Community In evaluation records are journal-article records
**Context:** the 10.24072 peer-review walk is complete with 0 items.
PCI deposits recommendations, reviewer reports and decisions as
`journal-article` records in "Peer Community in …" containers
(10.24072/pci.<community>.<id>, .revNN, .dN, .arN); 3,725 of 4,374 carry
`is-review-of`. 
**Decision:** recommendation records selected by
`evaluation_doi_regex ^10\.24072/pci\.[a-z]+\.\d+$` are the row's
evaluation records; the works are their external targets. Reviewer
reports, decisions and Peer Community Journal articles are neither works
nor evaluations of the row. Evaluation records deposited under a work type
are a general selector facility (`evaluation_record_types`,
`evaluation_doi_regex`).

Note of 2026-12-31: the internal review of 2026-12-31 found that the
selector kept a recommendation only when every valid target of its
`is-review-of` relations lay outside 10.24072. Of the 1,428 recommendation
records of run_20261201_01, 569 name an article of Peer Community Journal
(10.24072/pcjournal.<n>; 572 such targets) next to the external work and
were dropped; 858 were kept. Since commit `199244b` one valid external
target is enough; a target under 10.24072 creates no work and is not
written to the interim file of the row. The run was read again from the
stored responses; no request was sent. Recommendation records by year of
issue, before and after: 2016: 14 and 14; 2017: 24 and 27; 2018: 23 and
29; 2019: 47 and 62; 2020: 61 and 87; 2021: 41 and 85; 2022: 36 and 105;
2023: 127 and 244; 2024: 161 and 283; 2025: 114 and 248; 2026: 210 and
243, 50 of them after the cutoff in both; in all 858 and 1,427. One
record, 10.24072/pci.evolbiol.100019, has no `is-review-of` relation and
stays unattributed. Works of the series, before and after: 2017: 23 and
26; 2018: 22 and 28; 2019: 45 and 60; 2020: 59 and 82; 2021: 40 and 83;
2022: 35 and 103; 2023: 123 and 240; 2024: 159 and 281; 2025: 115 and 249;
2026 to the cutoff: 160 and 193; in all 781 and 1,345. The 14 works of
2016 lie before the eligible range and the 50 works dated after the cutoff
are excluded, as before. The decision is unchanged.

## D-050: JMIRx Med: no review records; companion items excluded
**Context:** `prefix:10.2196,type:peer-review` is complete with 0 items. Of the
622 journal-article records under ISSN 2563-6316, 316 are titled "Peer
Review of …" and 104 "Authors' Response to Peer Reviews of …"; the run
counted 618 works where the article population is about 202. 
**Decision:** the
row declares `no_review_records` (DQ-014) and no peer-review scope;
work-type records matching `companion_title_regex` are excluded as
`companion_item` and logged as `companion_record`. Final-article counting
is unchanged (D-016).

- Note 2026-11-05: the companion regex of both JMIRx rows was generalised to the two title prefixes, `^(Peer Review\b|Author(s|[’']s|s[’'])? Responses? to )`. The previous form matched only "Peer Review of" and "Authors' Response to Peer Reviews of"; JMIRx Med also deposits "Peer Review for", "Peer Review “…”", "Author Response to", "Author’s Response(s) to Peer Review Reports for/on", "Authors’ Response to the Peer Review of" and "Author’s Response to a Commentary on". The gap was noticed on JMIRx Bio (10.2196/72764, D-072) and then measured on JMIRx Med: 50 companion items of run_20261102_01 had been counted as works (2020: 2, 2021: 13, 2022: 6, 2023: 3, 2024: 5, 2025: 17, 2026: 4); unique_works_to_cutoff of jmirx_med falls from 201 to 151, and jmirx_bio counts 14 works and 38 companions. Companion items are flagged at extraction (crossref_common), so the interim files were rebuilt from the stored walks without new requests. In a YAML double-quoted string, `\b` is parsed as a backspace, which made the first branch fail silently; `\\b` preserves the regex word boundary. Three of the 151 counted JMIRx Med works remain known companion-derived records: 10.2196/57116 (the deposited title misspells "Response" as "Reponse") and 10.2196/29878 and 10.2196/29879 ("Correction: Author(s)' Response(s) …"); these residuals are not encoded in the regex. Recorded as DQ-020.
- Note 2026-11-05 (repair): the rebuild of the interim files from the stored walks mentioned in the note above ran the works stage only. On the Copernicus row this dropped the review-evidence attribution and 3,547 counted works; the mechanism, the figures and the repair are recorded under D-032 (note of the same date). The JMIRx figures of the note above are unaffected: the refresh concerns the only row with journal attribution rules (Copernicus), and the companion flag of the JMIRx rows is set at extraction.

- Note 2026-11-05 (follow-up R6): both JMIRx fixtures now include
  "Peer Review for" and "Author Response to" title forms, retained as
  companion records without entering work counts. Direct tests load the
  expression through the register loader for both rows and cover the eight
  observed title families, apostrophe and plural variants, the three
  unmatched residuals above, ordinary titles, and the YAML word boundary.
  This adds regression coverage only; neither the regex nor the exclusion
  rule changes.

## D-051: VeriXiv deposit confirmed; selector enabled; D-041 scheduled
**Context:** run_20261026_01 found 314 unique 10.21956/verixiv.* review records
targeting 185 unique 10.12688/verixiv.*.n preprints, all valid, reviews
issued 2024–2026; the preprints are `posted-content` without
container-title and `works__10.12688__posted-content` is complete (922
items). 
**Decision:** D-013's condition is met. `pending_deposit_confirmation`
is lifted; the row is `quantified`, `machine_readable`, with a
stem-regex-only selector over `posted-content` and `peer-review`;
`provisional: true` remains until the first VeriXiv flattening. Review
stems differ from preprint stems, so attribution is relation-based. D-041
(Gates Open Research / VeriXiv correspondence) is scheduled before the
release freeze.

## D-052: Seven F1000-infrastructure venues enter the register as provisional rows
**Context:** 927 unattributed 10.21956 reviews target
stems absent from the register (stomiedintrelat 360, nuclscitechnolopenres
206, digitaltwin 125, molpsychol 95, materialsopenres 53, cobot 50,
bioethopenres 38); their works are in the complete 10.12688 walk,
unassigned. 
**Decision:** Stosunki Międzynarodowe – International Relations,
Nuclear Science and Technology Open Research, Digital Twin, Molecular
Psychology, Materials Open Research, Cobot and Bioethics Open Research are
added as `author_initiated` / `approval_threshold` rows with
`provisional: true`, stem regex selectors, declared review prefixes and
sample DOIs. Digital Twin is closed as a platform (2021–2025) and
continues as a conventional Taylor & Francis journal under 10.1080, which
is outside the row; because part of its records changed owner, it is
selected by ISSN scope. Venues not on the F1000 venues page (Digital Twin,
Molecular Psychology, Materials Open Research, Cobot) carry status fields
marked for confirmation. The rows leave provisional status at their first
flattening or move to `excluded_candidates` if criteria 1–3 fail on
inspection.
Statuses confirmed: three active (Stosunki Międzynarodowe, Nuclear Science and Technology OR, Bioethics OR), one closed (Digital Twin, 2021–2025), three dormant (Molecular Psychology — last new submission 2025-01-27; Cobot — 2024-11-18; Materials Open Research — 2024-06-03).

## D-053: Repeated slashes in deposited DOIs 
**Context:** three MedEd
Publish reviews 10.21956//mep.18871.r26923–r26925 target
10.15694//mep.2021.000035.1; both strings carry a double slash in
Crossref. `target_flag` was empty and the article was absent from the
interim; one 2021 work was missing. 
**Decision:** the validator flags runs of
slashes (`repeated_slash`); canonical identifiers use the collapsed form
while `source_record_id`, `work_id`, `doi_original` and `target_id_raw`
keep the deposited string; the condition is logged as `malformed_doi`
(DQ-015) and is non-blocking.

## D-054: Rapid Reviews cross-check selects reviews by DOI regex and external target
**Context:** the register prefix check found that the venue
deposits peer-review records 10.1162/2e3983f5.<hash> with `is-review-of`
→ external preprints and no container-title, while the same reports also
appear as journal-article records in "Rapid Reviews COVID-19". A
container-title selector cannot be tested on a bare target DOI; the former
prefix fallback would have claimed the review and decision records of
every other MIT Press journal (e.g. 10.1162/qss.a.493/v3/review1) and
rejected the venue's own. 
**Decision:** `record_types: [peer-review]`,
`review_doi_regex ^10\.1162/2e3983f5\.`, `target_filter: external`;
container-title selectors never fall back to a prefix test on target DOIs.
The Crossref role of the row stays `cross_check`; Sciety remains primary.

## D-055 — Audit scope excludes harvested text

- **Date:** 2026-10-27
- **Status:** decided
- decided_by: researcher
- **Question:** On the populated tree `tools/audit_text.py` reported 3,725 hits
  (R1=192, R2=2,063, R3=3, R4=1,467), all inside
  `data/processed/records_*.csv`, in titles and abstracts of harvested works;
  zero hits elsewhere; the run took 9.9 minutes. How is harvested third-party
  text treated by the audit?
- **Options considered:** (a) allow-list the affected spans; (b) a path-level
  boundary excluding harvested files; (c) leave the audit as is.
- **Decision:** b. Harvested content is third-party text that cannot be edited and
  is not the repository's own voice. `is_text_candidate` skips
  `data/processed/records_*.csv` and `data/manifests/*` (`SKIP_GLOBS`), for the
  working-tree and the history scan alike; this is a path-level boundary of
  the same kind as `data/raw` and `data/interim`, not an exemption. R1 has no
  exemptions; the private token list is reviewed so that it carries
  identifiers only, not dictionary words.
- **Evidence:** audit log of 2026-10-27 (3,725 hits before the change, 0 after);
  commit dbb648e.

## D-056: Harvested records leave the repository; a release archive per run
- **Context:** `data/processed/records_*.csv`, `works_included.csv`,
`analysis_manifest.json` and `normalisation_summary.json` were never
tracked; `git add -A` after the structural fixes would have committed them.
They are third-party content of tens of megabytes per run, not the
repository's own text, and D-005 already keeps raw responses outside Git.
- **Decision:** tracked: `config/`, `docs/`, `data/processed/data_quality_log.csv`
(presets and run rows), `data/manifests/` (page digests), `reports/tables/`,
`reports/figures/`, the checksums file. Release archive, one per run,
deposited on Zenodo and linked to the release: `data/processed/records_*.csv`,
`works_included.csv`, `normalisation_summary.json`, `analysis_manifest.json`,
`data/interim/*` and a copy of `data/manifests/<run_id>/`; the archive DOI
and the SHA-256 of every file go into README (Data availability) and the
checksums file. `.gitignore` lists the four processed-layer families. No
history rewrite is involved (D-004, D-042): the files were never committed.
- Repository published 2026-11-02 at
  https://github.com/essentia2020/prc-platform-dataset; HEAD at
  publication d0b4806. Release archive of `run_20261102_01` under
  10.5281/zenodo.23891928 (`isSupplementTo` the repository, resource type
  Software). Branch ruleset on `main`: no force pushes, no deletions,
  linear history.
- Clarification 2026-11-06 (snapshots and extensions): a run id can span
  documented extensions (D-057 precedent; D-072 on 2026-11-05), so the
  release version, the baseline commit and the archive hash together
  identify a particular snapshot, not the run id alone. The 1.4.0 archive
  (deposit recorded in 4a9c1d4 on 2026-11-02; documented code baseline
  d0b4806) predates the JMIRx Bio extension of `run_20261102_01` under
  D-072 and therefore does not contain `crossref_works__jmirx_bio.csv`.
  Its interim layer holds 96 CSV files plus `.gitkeep`; three CSVs are
  header-only carryovers from `run_20261027_01` with no data records and
  no output binding in the selected `run_20261102_01` replay:
  `crossref_peer_reviews__jmirx_med.csv` and
  `crossref_peer_reviews__unattributed__10.2196.csv` (D-050 removes the
  JMIR peer-review scope; none is selected in this run) and
  `crossref_works__rapid_reviews_infectious_diseases.csv` (Sciety is the
  primary source, Crossref peer-review records are a cross-check; the row
  has no Crossref works output binding). S13 validated the extended
  baseline at 9affb3c from the stored walks, rebuilding the 94 run-owned
  interim files and verifying the three carryovers against the committed
  archive checksum manifest; it did not extract the published ZIP as
  replay input. The 1.4.0 archive alone is insufficient to reproduce that
  extended baseline. The planned 1.5.0 archive is built from the
  S13-validated snapshot (JMIRx Bio interim, manifests, current processed
  outputs) with its inventory and hashes verified before the separately
  approved upload; no interim Zenodo version is created for this, and the
  original 1.4.0 deposit remains unchanged. The decision above is
  unchanged.
- Note 2026-11-06 (1.5.0 archive built, verified and bound to a reserved
  DOI): `prc-platform-dataset_run_20261102_01_v1.5.0.zip` was built locally
  by `tools/build_release_archive.py` (53164d2; tool SHA-256
  af98ecc6113241ddb1306623bf6fbb58ff0620720287a89723e2d83c86d1f799) from
  the main checkout with `--data-commit 9affb3c…` and the S13 evidence
  bundle `prc-s13-evidence-9affb3c-v1.3` as the inventory of record.
  Result PASS: 636 payload files (interim 98 including `.gitkeep`,
  processed 45, manifests 493), 637 ZIP members, 102,104,909 bytes, SHA-256
  `da814ac04d985971bf1e6e77191cd3e84d60a5659a38a0bed04fac1e9aa01dbe`; 677
  distinct source hashes verified unchanged before and after the build;
  every extracted payload hash verified; the data-quality log is a
  protected input and stays in Git only. Inventory against the 2026-11-02
  deposit (record 23891928): 605 files identical, 5 added (D-072), 26
  changed (D-067, D-050, D-074, D-066, D-071, D-072), 0 removed; the
  record-file line deltas reconcile exactly with D-074 (−118,448 over 19
  files) and D-067 (+545). Zenodo: a new-version draft (record 24015301)
  was created from record 23891928 within concept 10.5281/zenodo.23812672
  and its version DOI 10.5281/zenodo.24015301 reserved on 2026-11-06; no
  file uploaded, nothing published, the 2026-11-02 record untouched. The
  external checksum file
  `reports/release_archive_run_20261102_01_v1.5.0.sha256` carries two
  header lines (`# archive:`, `# zenodo_doi:`); its DOI header was
  `pending` at build time and was set to the reserved DOI at S2 — only that
  line changed (file SHA-256 6902ed3b… → 01b94b3c…); the ZIP and the S1
  verification report `S1-archive-verification-v1.5.0.json` (kept outside
  Git, still recording `pending`) are unchanged. Audit policy at S2:
  `CURRENT_RELEASE` is 1.5.0; R2-detected occurrences of the superseded
  deposit's version pass only through exact file-scoped allow-list literals
  or, in `docs/release_notes.md`, inside that version's own `## <version>`
  section (the separately defined release-notes section rule); the history scan
  judges each revision by its own `pyproject.toml` version and allow-list,
  read as data, and reports five acknowledged findings of record (a
  lineage word in the 278c356 commit message; four R3 citations in
  f39664c:`docs/register_construction.md` that predate their allow-list
  entries). The decision above is unchanged.
- Note 2026-12-04 (archive of `run_20261201_01` built, verified and bound
  to a reserved DOI): the archive
  `prc-platform-dataset_run_20261201_01_v1.6.0.zip` was built by
  `tools/build_release_archive.py` from the snapshot that S13 validated at
  106e4bd (101 interim files and 90 downstream files identical, no network
  request, protected inputs unchanged). 804 payload files (interim 102
  including `.gitkeep`, processed 48, manifests 654), 805 ZIP members,
  104,424,834 bytes, SHA-256
  `f3e85b9e0d29f4aff3c9cdef75431e68c80b311544b083e66e4f4c277f7603ff`; 845
  distinct source hashes verified unchanged before and after the build;
  every extracted payload hash verified; the data-quality log is a
  protected input and stays in Git only. Zenodo: a new-version draft
  within concept 10.5281/zenodo.23812672 was created and its version DOI
  10.5281/zenodo.24815426 reserved on 2026-12-04, before the build, so
  the external checksum file
  `reports/release_archive_run_20261201_01_v1.6.0.sha256` carries the DOI
  in its header from the start. The verification report
  `S1-archive-verification-v1.6.0.json` is kept outside Git. The records
  of `run_20261102_01` and `run_20261027_01` are untouched. The history
  scan reports the same five acknowledged findings of record. The decision
  above is unchanged.
- Note 2026-12-07 (archive of release 1.6.1): the release corrects
  documentation only. The archive
  `prc-platform-dataset_run_20261201_01_v1.6.1.zip` was built by
  `tools/build_release_archive.py` from the same snapshot and the same S13
  evidence of 106e4bd. It is identical, byte for byte, to the archive of
  2026-12-04: 804 payload files, 805 ZIP members, 104,424,834 bytes,
  SHA-256
  `f3e85b9e0d29f4aff3c9cdef75431e68c80b311544b083e66e4f4c277f7603ff`. S13
  was repeated on 1f2ab10 on 2026-12-07 with the interim files of the
  snapshot as reference: PASS (101 interim files and 90 downstream files
  identical, no network request). Zenodo: a new-version draft within
  concept 10.5281/zenodo.23812672 was created and its version DOI
  10.5281/zenodo.24916446 reserved on 2026-12-07, before the build; the
  external checksum file
  `reports/release_archive_run_20261201_01_v1.6.1.sha256` (SHA-256
  `9e49f4aa3e5c2dde7964765f33ac674c1e7c49be836d5e78a2599a79ab76c1f8`)
  carries the DOI in its header. The record 10.5281/zenodo.24815426
  remains available and unchanged. The verification report
  `S1-archive-verification-v1.6.1.json` is kept outside Git.
- Note 2026-12-31 (DOI of the 1.7.0 archive): the archive
  `prc-platform-dataset_run_20261201_01_v1.7.0.zip` was built on 2026-12-29
  by `tools/build_release_archive.py` from the same snapshot and the same
  S13 evidence of 106e4bd. It is identical, byte for byte, to the archives
  of 2026-12-04 and 2026-12-07: 804 payload files, 805 ZIP members,
  104,424,834 bytes, SHA-256
  `f3e85b9e0d29f4aff3c9cdef75431e68c80b311544b083e66e4f4c277f7603ff`. Zenodo:
  the version DOI 10.5281/zenodo.25795446 is reserved on the draft within
  concept 10.5281/zenodo.23812672; the release date is 2026-12-31. The
  external checksum file
  `reports/release_archive_run_20261201_01_v1.7.0.sha256` carried
  `# zenodo_doi: pending` at build time and was set to the reserved DOI on
  2026-12-31; only that line changed (file SHA-256 da3aac32… → 633efa8c…).
  The ZIP and the verification report
  `S1-archive-verification-v1.7.0.json` (kept outside Git, still recording
  `pending`) are unchanged. The records 10.5281/zenodo.24815426 and
  10.5281/zenodo.24916446 remain available. The decision above is
  unchanged.
- Note 2026-12-31 (history scan): the history scan of 2026-12-30
  reports nine findings: the five of record named above and four more, two
  R2 hits in 9cb84a1 (a score in a register note, reworded in ab1cf19) and
  two R3 hits in the 7c2543e commit message (name and year of a work that
  CITATION.cff lists). No R1 finding. The history is not rewritten.
- Note 2026-12-31 (archive of 1.7.0 built again): after the correction of
  the series of `pci_recommendations` (D-049, note of 2026-12-31) the
  archive `prc-platform-dataset_run_20261201_01_v1.7.0.zip` was built again
  by `tools/build_release_archive.py` from the snapshot that S13 validated
  at 26fe2d2 (101 interim files and 84 downstream files identical, no
  network request, protected inputs unchanged). 804 payload files (interim
  102 including `.gitkeep`, processed 48, manifests 654), 805 ZIP members,
  104,505,801 bytes, SHA-256
  `59e2949c3cecf002365f04d22cf60c3a837a1ef7ec2959a19fbe5c22ca961ee1`. Seven
  members differ from the archive of 2026-12-29: two interim files, the
  record file of the row, `works_included.csv`,
  `normalisation_summary.json`, `analysis_manifest.json` and
  `SHA256SUMS.txt`; the 654 manifest files are the same. The words
  "identical, byte for byte" of the note on the DOI of the 1.7.0 archive
  no longer apply. The external checksum file
  `reports/release_archive_run_20261201_01_v1.7.0.sha256` carries the
  reserved DOI in its header. The verification report
  `S1-archive-verification-v1.7.0.json` is kept outside Git. The decision
  above is unchanged.

## D-057: Windowed retrieval for `works__10.5256__peer-review` (D-045 option c)
Two shape-consistent walks of this scope on 2026-10-27 (31 non-empty pages and an
empty terminal page, no repeated cursor) accepted 30,166 and 29,992 of 30,197
records; `total-results` was stable in the first walk and moved within
[29,370; 30,197] in the second. The cursor decodes to a (timestamp, DOI) keyset,
and a yearly created-date probe sums to the unwindowed total with difference 0,
so the deficit is cursor-step loss on replica or index inconsistency, not deposit
or deletion during the walk. A tolerance (option a/b, 25 proposed) would accept
an arbitrary loss and is rejected. The scope is retrieved as date windows
instead: one cursor walk per window at tolerance 0, the unwindowed total probed
before and after the pass, and the scope complete only when every window walk is
complete and the window totals sum to both probes. Windows are issued-date
calendar quarters from 2012Q3 through the cutoff quarter with an open guard on
each side (59 windows, largest 1,426 records, two pages); created dates were
rejected because 26,752 of the records are created in 2025 and 3,445 in 2026.
The pass is recorded as one composite walk of the scope (page lines renumbered,
window provenance per line, window set and probes in the completion block) plus
one walk per window sub-scope, and judged by `check_walk_shape` with composite
rules (windows complete, partition deltas 0, no DOI on two pages across windows).
`windowed_scopes` and `total_tolerance_overrides` are mutually exclusive per
scope. `run_20261026_01` is extended, not replaced: cutoff, register and policy
are unchanged; the per-scope `software` record in the run manifest documents the
commit of each extension.
- Extended 2026-11-02 (run_20261102_01): `works__10.5194__peer-review`
  (delta −39 of 212,958) and `works__10.7554__peer-review` (delta −30 of
  84,395 against a tolerance of 25) both closed with a stable total-results,
  the cursor-step loss of this decision, and are retrieved from this run on
  as monthly issued-date windows (quarters were projected at 5,400–6,700
  and 3,200–4,700 records; the 131 and 179 monthly windows walked in this
  run hold at most 2,618 and 1,758 records, at most three non-empty pages
  each). The D-045 override for `works__10.7554__peer-review` is withdrawn: its stated cause,
  deposition during the walk, is not what the walk observed; two overrides
  remain (`works__10.12688__journal-article`, `works__10.5194__posted-content`).
  `works__10.21956__peer-review` (delta +1, total-results 22,652 → 22,653)
  is a deposition during the walk and is re-walked without a rule change.

## D-058: Source coverage of a Sciety group is verified per run; an absent group is `source_not_covering`, never a zero

- **Date:** 2026-10-28
- **Status:** decided; amended by D-061 (group cells). Source follow-up open:
  e-mail to connect@sciety.org of 2026-10-28 (unanswered on 2026-10-31) and sciety/sciety#4254 of 2026-10-31, narrowed the same day to PeerRef after Crossref routes were confirmed for MetaROR (D-064), The Unjournal (D-063) and Review Commons (D-065).
- decided_by: researcher
- **Question:** How is an empty per-group Sciety response distinguished from a group the docmaps index does not carry?
- **Options:** (a) treat as observed zero; (b) treat as `selector_no_match` (D-047); (c) verify against the unfiltered index per run and record `source_not_covering`.
- **Decision:** (c). The Sciety docmaps index lists only the groups Sciety has enabled for
docmaps, group by group (sciety/sciety#2161, #1088); eleven groups on
2026-10-28. An empty per-group response is therefore ambiguous. Each run
retrieves the unfiltered index once (scope `index__all`, stored
immutably, SHA-256 per page in the run manifest) and records for every
group scope whether the group is present and with how many docmaps
(`index_coverage`). A quantified row whose primary scopes are all Sciety
groups absent from that snapshot publishes no count: cells
`not_observable` with `source_observability_status=source_not_covering`,
group sums blocked, one data-quality row naming the snapshot. The
condition describes the source, not the platform and not the selector; a
group present in the index that yields zero items keeps
`selector_no_match` (D-047). When the index walk is incomplete, coverage
is `unverified` and D-047 applies unchanged. Alternative primary sources
for such rows are register decisions, not analysis defaults. Rule 6 of
`tools/check_walk_shape.py` reports the same condition per walk.
- **Follow-up (2026-10-31):** Crossref probes of 2026-10-31 showed that two of
  the four absent groups register their evaluations with Crossref: MetaROR
  under prefix 10.70744 (277 peer-review records, each with is-review-of,
  issued 2024-11-20 to 2026-10-15) and The Unjournal under
  10.21428/d28e8e57 (42 peer-review records with is-review-of; 13
  journal-article records without a relation). Their source question moves to
  the register (D-063 proposal; D-025 to be revised). Review Commons registers its reports under 10.15252 (EMBO Press, member 79; 5,629 peer-review records, each with is-review-of) and moves to D-065. PeerRef alone has no admissible alternative source; the condition persists until Sciety enables docmaps for the group. The request is tracked in sciety/sciety#4254, opened on 2026-10-31 and narrowed to PeerRef the same day; by the precedent of sciety/sciety#2161 (2023-03-24) enabling a group is an allowlist change.
  A reply or closure of the issue is recorded here as the status of the
  source, not as a change of any row's classification.
- **Evidence:** run_20261027_01; index snapshot 2026-10-28 ~05:10 UTC, 5,398 docmaps, 11 groups, SHA-256 a9eba43264284203fe0d0605ec22ab927a490ab281cc330a1ab19f599bc3ed77; sciety/sciety#2161, #1088. Affected rows: `metaror`, `review_commons`, `peerref`, `the_unjournal`.   sciety/sciety#2161, #1088; sciety/sciety#4254 (opened 2026-10-31);
  Crossref probes 2026-10-31 (members 9621, 51568 and 79; prefixes 10.21428,
  10.70744, 10.15252).
- **Authority:** instruction §9.4, §9.6; D-037, D-047.
- **Note of 2026-12-01 (PeerRef):** the sentence above that PeerRef
  has no admissible alternative source is superseded by D-106. The
  service registers its referee reports with Crossref under prefix
  10.58505, and the row `peerref` is counted from those records since
  run `run_20261201_01`. The group is still absent from the docmaps
  index; the row keeps the group as a cross-check, and no row of that
  run carries `source_not_covering`. The rule of this entry is
  unchanged. sciety/sciety#4254 stays the status of the source.

## D-059: merged into D-061, not implemented separately.
Its mechanism (per-row attribution table, `svg.hashsalt`, limitation sentence) is implemented under D-061 for every group table and Figures 2, 3, 6, with one `count` column published as the lower bound and `rows_not_observable` split into `blocking_rows` and `excluded_rows`.

## D-060: Posting-record gate, alternative selector signals, eligible-range totals

Date: 2026-10-28
Status: applied
decided_by: researcher

### Context
In run_20261027_01 two first-public-posting rows counted the wrong population. eLife (`unique_works_to_cutoff` 20,877, `first_year_with_data` 2012): 16,075 journal-article-only stems are pre-model articles, not Reviewed Preprints; 4,864 stems have a posted-content record. Access Microbiology (2,268 works from 2019): the conjunctive `doi_regex` + `container_titles` selector dropped all 1,797 posted-content records (empty container-title) and admitted 1,299 conference abstracts; the D-017 run-derived start (2019) came from abstracts and pre-model articles. `register_summary` and the deduplicated group series also counted included works dated outside their rows' eligible range, while the row cells correctly carried `not_applicable`.

### Decision
(1) A first-public-posting row whose `eligibility_events` text names the record type `posted-content` admits a work only through a posted-content record; journal-article records of the same stem are later versions and never supply the counting date; a work without a posted-content record is excluded as `no_posting_record`. The rule is read from the register, never keyed on a row id; it currently gates `elife_reviewed_preprints` and `access_microbiology`. (2) For work records `doi_regex` and `container_titles` are alternative signals, as for review records; with `prefix`/`issn` alone the container-title remains the required discriminator. Access Microbiology selects by `^10\.1099/acmi\.0\.\d+(\.v\d+)?$` alone (abstracts excluded; a container-title would readmit them), `sample_work_doi` `10.1099/acmi.0.000460.v1`. (3) `register_summary.first_year_with_data`, `last_year_with_data`, `unique_works_to_cutoff`, the deduplicated group series and the overlap table cover each row's eligible range only; included works outside it are reported in `n_works_outside_eligible_range` and `works_included.in_eligible_range`. (4) eLife `coverage_start_year` and `model_since` = 2022: six Reviewed Preprint postings dated 2022 precede the January 2023 launch (pilot); the 2023 boundary is refuted by the run. Access Microbiology keeps `first_qualifying_event_year_from_completed_run`, now resolved from posted-content records only.

### Consequences
eLife ≈ 4.9k works 2022–2026 instead of 20,877; Access Microbiology ≤ 880 works from the first preprint year; early all-row and class dedup cells lose works counted outside their rows' ranges; the D-017 start is re-derived in the re-run. Rows whose `first_year_with_data` preceded the start for date reasons only (PREreview, Qeios hosted works, MedEdPublish, PCI) are unaffected in their cells; their register start years remain open register questions.
The descriptive `doi_pattern` of `access_microbiology` was tightened to `^10\.1099/acmi\.0\.\d+` in the same hunk (accepted 2026-10-30). Test `test_data_quality_row_names_the_snapshot` now filters the single-file data-quality log by the fixture `run_id` (D-040 keeps rows of other runs, so the test was sensitive to the working-tree log).

## D-061: Group cells as lower bounds; source_not_covering excluded, partial_coverage counted

- **Date:** 2026-10-30
- **Status:** applied
- decided_by: researcher
- **Context:** Finding 1 of the run_20261027_01 review: every all-rows cell 2017–2026 and most class cells were blank because `partial_coverage` members (D-038) and `source_not_covering` members (D-058) blocked the sum, although both states are known properties of the sources that no further run resolves. Two defects accompanied it: the cutoff year replaced a row's `partial_coverage` by `year_to_date` (so the 2026 group cells opened while 2025 stayed blank), and the offline fixture copied run rows of the repository data-quality log.
- **Decision:**
  - A group cell is blank only for states the pipeline can and must resolve before release: `unknown_scope`, `pending_run`, `selector_no_match`, extraction `incomplete` or `failed` (`blocking_rows`).
  - `partial_coverage` is treated exactly like `partial_known_scope`: the member is counted and named in `lower_bound_rows`; the cell is a lower bound. Amends D-038.
  - `source_not_covering` rows keep `register_status quantified` and their own cells stay `not_observable` with the D-058 note; the group cell is published without the row and names it in `excluded_rows`. Amends D-058.
  - Group `coverage`: `complete` / `year_to_date` when both lists are empty; `partial_known_scope` when that is the only lower-bound status present and nothing is excluded; otherwise `partial_coverage`. A row cell keeps its coverage status in the cutoff year; `partial_year` and `year_label` carry the year-to-date fact. The offline fixture is seeded with preset data-quality rows only.
- **Rejected:** moving the four absent Sciety rows to `register_only` (their quantified status and D-058 cells are correct); alternative sources for them in this release (Q-5).
- **Consequences:** all cells of `unique_works_all_rows_year` 2017–2026 and of the author_initiated and community_initiated class series open as lower bounds; `mixed` 2023–2026 opens without The Unjournal; `community_initiated` 2026 keeps its count and becomes `partial_coverage`. Figures 2, 3, 6 draw lower-bound cells with a dotted hatch and name the rows. New `unique_works_all_rows_by_row_year.csv`. No re-extraction.

## D-062: Gates Open Research `data_status` corrected to `machine_readable`

- **Date:** 2026-10-31
- **Status:** applied
- decided_by: researcher
- **Context:** `config/platforms.yaml` carried `data_status: partial_coverage` for `gates_open_research` without a recorded reason: D-013 defines the series boundary (v1 series to 2024) and its counting events, not a coverage gap; no decision, register note or data-quality row names one. Under D-061 the flag alone made the `author_initiated` and `approval_threshold` cells of 2017–2018 lower bounds. The 2017–2024 v1 series is complete in Crossref (508 works in run_20261027_01).
- **Decision:** `data_status: machine_readable`. The series boundary stays in `model_note` (D-013). A `partial_coverage` flag requires a recorded reason in the register or the data-quality log.
- **Consequences:** `author_initiated` and `approval_threshold` 2017–2018 become `complete`; the row leaves `lower_bound_rows` for 2017–2024. The 53 works outside the eligible range remain an open register question (series boundary), unrelated to coverage.

## D-063: The Unjournal — Crossref peer-review records are the primary source

- **Date:** 2026-10-31
- **Status:** proposed; applied at the next extraction
- decided_by: researcher
- **Question:** The Sciety group is absent from the docmaps index (D-058),
  so the row published no count in run_20261027_01. The Unjournal
  deposits its evaluations through PubPub under the shared prefix
  10.21428, stem d28e8e57, as peer-review records with is-review-of to
  external works (NBER, SSRN, AEA and others). Can Crossref carry the row?
- **Options considered:** (a) wait for the index; (b) data_source both
  with the Sciety scope as a second primary; (c) Crossref primary with
  Sciety as cross-check.
- **Decision:** (c), encoded as data_source both, extraction_selector
  crossref.role primary, sciety.role cross_check (the register's
  convention for a Crossref-primary row with a Sciety cross-check, as
  for eLife, PCI and Access Microbiology). Selector: prefix 10.21428,
  type peer-review, review_doi_regex ^10\.21428/d28e8e57\., target_filter
  external. On a shared prefix the declared review_doi_regex together
  with target_filter external is the selector; a bare prefix never is
  (D-054 lineage).   Counting event unchanged: earliest_qualifying_evaluation
  on issued. data_status partial_coverage: only evaluations deposited as
  Crossref peer-review records with is-review-of are observable (42 of
  106 records under the stem on 2026-10-31); evaluation summaries and
  manager reports deposited as journal-article records without a relation
  are outside the walk and are not counted, and evaluations published
  without a Crossref record are missed, so the series and the group cells
  it enters are lower bounds (D-061, DQ-016). coverage_start_year 2023.
  An ISSN-based scope is not possible: ISSN 3071-2173 is absent from every
  record, including the title-level record of the series. The Sciety
  scope stays as cross-check and never blocks the row (D-037).
- **Evidence:** api.crossref.org/members/9621;
  https://sciety.org/groups/the-unjournal; https://www.unjournal.org/about;
  probe of 2026-10-31 (prefix 10.21428, stem d28e8e57, 16 pages of
  14,048 prefix records): 106 records = 42 peer-review, 49 component,
  13 journal-article, 1 posted-content, 1 journal (title-level record
  10.21428/d28e8e57, created 2023-03-16, no ISSN); all 42 peer-review
  carry is-review-of -> 36 distinct external targets (10.3386: 28,
  10.2139: 7, 10.1257: 6, 10.1038/10.1080/10.3200: 1 each; by year
  2023:17 2024:12 2025:11 2026:2); 13 journal-article records without
  relation; ISSN 3071-2173 in 0 records;
  data/manifests/probes/unjournal_probe_2026-10-31.json;
  data/manifests/probes/crossref_probes_2026-10-31.txt. Request to the
  service for is-review-of on summaries and for the ISSN sent 2026-10-31.
- Reply received 2026-10-31 (co-director of the service): the 13 journal-article
  records are 10 author responses and 3 evaluation summaries; the service 
  confirms 42 peer-review records, 36 distinct targets and the missing ISSN,
  agrees that evaluation summaries should carry is-review-of, and has an open
  ISSN request with PubPub (knowledgefutures/pubpub#3483); the route for
  updating existing deposits is unconfirmed. Author responses never add a work
  (as for Review Commons, D-065); only the 3 summaries are uncounted
  evaluations. The service asked for the dataset link and the counting rules;
  both were sent to The Unjournal on 2026-11-02, after repository publication.

## D-064: MetaROR — Crossref peer-review records are the primary source

- **Date:** 2026-10-31
- **Status:** proposed; applied at the next extraction
- decided_by: researcher
- **Question:** D-025 kept data_source sciety until a local run supported
  a Crossref selector. The probe of 2026-10-31 found 277 peer-review
  records under 10.70744, each with is-review-of to an external preprint,
  continuous from 2024-11-20; the Sciety group is absent from the docmaps
  index and inactive since November 2024.
- **Options considered:** (a) keep sciety and wait for the index;
  (b) data_source both with the Sciety scope as a second primary;
  (c) Crossref primary with Sciety as cross-check.
- **Decision:** (c), encoded as data_source both with
  extraction_selector.crossref.role primary and sciety.role cross_check;
  data_source crossref alone would remove the Sciety scope from the run.
  Selector: prefix 10.70744, type peer-review, review_doi_regex
  ^10\.70744/metaror\., external targets. Counting event unchanged
  (earliest_qualifying_evaluation on issued); data_status
  machine_readable; no partial_coverage; coverage_start_year 2024.
  Targets under 10.70744/metaror.placeholder are flagged
  placeholder_target, excluded from the work universe, counted in the
  data-quality log (placeholder_relation) and named in limitations: the
  reviewed manuscripts with DataCite-registered DOIs (arXiv, OSF) are
  absent from the series. The Sciety scope stays as cross-check and never
  blocks the row (D-037). Supersedes D-025.
- **Evidence:** api.crossref.org/members/51568;
  api.crossref.org/works?filter=prefix:10.70744 (278 on 2026-10-31:
  277 peer-review, 1 posted-content);
  https://metaror.org/set-of-metaror-manuscripts-with-a-datacite-doi/;
  https://sciety.org/groups/metaror; data/manifests/probes/crossref_probes_2026-10-31.txt.
- Note of 2026-12-31: in run_20261201_01 the 287 review records of the row
  belong to 79 manuscripts (DOI stem 10.70744/metaror.<n>). For 34 of them
  (125 records) every is-review-of relation points to the placeholder DOI
  10.70744/metaror.placeholder01; these manuscripts cannot be identified
  and are absent from the series. By the year of their earliest record:
  2024: 1, 2025: 10, 2026 to the cutoff: 21, after the cutoff: 2. The
  series (3, 17, 21; 41 works to the cutoff) is therefore a lower bound in
  all three years, and the row carries data_status partial_coverage. The
  words "no partial_coverage" of the decision no longer apply. No estimate
  of the true number of works is published. Found by the internal review
  of 2026-12-31.

## D-065: Review Commons — Crossref peer-review records are the primary source

- **Date:** 2026-10-31
- **Status:** proposed; applied at the next extraction
- decided_by: researcher
- **Question:** The Sciety group is absent from the docmaps index (D-058).
  A probe of 2026-10-31 found 5,629 peer-review records under 10.15252
  (EMBO Press, member 79), stem rc., every sampled record with is-review-of
  to a bioRxiv or medRxiv preprint, issued 2020–2026.
- **Options considered:** (a) wait for the index; (b) EEB docmaps as a
  third source; (c) Crossref primary with Sciety as cross-check.
- **Decision:** (c), encoded as data_source both, crossref primary, sciety
  cross_check. Selector prefix 10.15252, type peer-review, review_doi_regex
  ^10\.15252/rc\., external targets, sample 10.15252/rc.2023168736. Counting
  event unchanged. data_status machine_readable, no partial_coverage,
  coverage_start_year 2020; 2019 is not_applicable. issued is the
  publication date of the report package at transfer, not the date of
  review; recorded in configuration_note and limitations. Author responses
  (has-reply, same stem and type) never add a work. EEB is not admitted as
  a source: its range pages mix journal-publication docmaps with service
  docmaps (390 Review Commons docmaps for 2022–2023 against 2,020 Crossref
  report records, consistent at manuscript level; 9 PeerRef docmaps
  against roughly 35 works on the Sciety group page), and its terms of use
  are not stated. It may serve as a diagnostic only.
- **Evidence:** api.crossref.org/works?filter=prefix:10.15252,type:peer-review
  (5,629 on 2026-10-31; by year 2020:312 2021:519 2022:912 2023:1108
  2024:998 2025:1018 2026:762); api.crossref.org/members/79;
  api.crossref.org/works/10.15252/rc.2023168736;
  data/manifests/probes/crossref_probes_2026-10-31.txt;
  data/manifests/probes/reviewcommons_sample200_2026-10-31.json
  (SHA-256 7B22A6F4…76A7, data/manifests/probes/SHA256SUMS);
  data/manifests/probes/eeb_slugs_2022-2023.txt.

## D-066: OpenAlex: three permitted functions

- **Date:** 2026-11-02
- **Status:** decided; (a) and (b) applied as stage `openalex_diagnostics`,
  run_20261102_01 onwards
- decided_by: researcher
- **Question:** Which uses of OpenAlex are permitted, and where do their
  results appear?
- **Options considered:** (a) OpenAlex as a diagnostic only, results confined
  to the data-quality log (D-040, D-041); (b) OpenAlex as a secondary
  counting source for rows the two permitted sources do not cover (Q-5);
  (c) no OpenAlex use before release.
- **Decision:** a. Exactly three functions. Each diagnostic result is one row
  in `data_quality_log.csv`; nothing from OpenAlex enters `records_*.csv`,
  `works_included.csv`, any table or figure.
  - (a) Volume check. For every quantified Crossref row, the included works 
    of the run are resolved in OpenAlex by the DOI of their counting record 
    (counting_record_id; version suffix included — OpenAlex has no record for 
    a version-stripped stem) and counted per row and counting year; where
    `config/sources.yaml` lists an OpenAlex source id for the row
    (`openalex.source_ids`), the source's yearly work count is retrieved
    as well. The deltas against the row series are recorded as one run row
    per row (`issue_type: openalex_volume_check`, `status: observed`,
    `n_records_affected` = works not found in OpenAlex; 0 is a valid
    observation). A delta is a diagnostic: it never corrects a series, a
    coverage status or a register field.
  - (b) Gates Open Research / VeriXiv pair signal. For every included
    VeriXiv preprint and Gates Open Research v1 article that carries no
    Crossref correspondence after D-041 (empty `correspondence_basis`),
    the DOIs resolved under (a) are compared; when a preprint and an
    article map to one OpenAlex work id, the fact is recorded as one run
    row on the Gates Open Research row (`issue_type: openalex_pair_signal`,
    `n_records_affected` = number of such pairs; both residual sizes and
    the DOI pairs in `description`). The pair is not added to
    `cross_platform_overlap.csv`; `correspondence_basis` keeps the Crossref
    values only.
  - (c) Enrichment for the article (topics, countries, citations) is done
    outside the release pipeline on the CWTS OpenAlex dump, carries its own
    snapshot date and is not part of the 1.4.0 outputs. One preset row
    (`issue_type: other`, `status: template`, inserted with
    `tools/append_dq_rows.py`) names the snapshot date and the dump
    location once the enrichment is run; no run row exists for it, because
    no `run_id` applies.
- **Implemented 2026-11-02 (run_20261102_01).** Code 78e64cd (lookup by 
  counting-record DOI), 668b95a (--force-new-walk reaches the stage). 
  The first pass of the stage (walks w01) resolved the canonical stems 
  from work_doi and found nothing for every row with versioned DOIs; 
  its rows were discarded, the walks stay in the manifests as the trace. 
  Results come from walks w02.
  - **Findings.**
    - (a) Volume check, 32 rows. F1000-type rows resolve almost completely: 
      Wellcome Open Research 6 of 4 067 not found, Open Research Europe 3 
      of 1 577, F1000Research 33 of 11 964; publication year agrees with the 
      counting year in 99.9% of the found works. Rows counted on versioned 
      DOIs resolve partially: Access Microbiology 563 of 850 not found, eLife 
      reviewed preprints 209 of 4 043 — OpenAlex carries one record per work, 
      not per version. Copernicus: 67 054 DOIs requested, 9 835 found, 57 219 
      not found; OpenAlex answered with 66 783 distinct works, 56 948 of them 
      under a different primary DOI (the record of the merged final article, 
      10.5194/acp-…; 95 of 100 on the first page), so 271 DOIs have no record 
      at all and the remaining 56 948 are merges, not gaps; the 9 835 found 
      are discussion papers without a published article. A volume 
      check for Copernicus needs the source-year counts, i.e. OpenAlex source 
      ids of the discussion journals in openalex.source_ids. The map is still 
      empty, so no row has source counts yet.
    - (b) Pair signal on the residual of D-041: 80 VeriXiv and 509 Gates Open 
      Research works resolved, 0 pairs share an OpenAlex work id. 
      OpenAlex does not merge a VeriXiv preprint with its Gates version; 
      the residual cannot be reduced from this source.
  - **Follow-ups.** (1) Row text for rows where the walk returned near as many 
    works as DOIs requested but few matched, naming the merge; (2) fill 
    openalex.source_ids for Copernicus discussion journals, Access Microbiology and 
    eLife if a source-level check is wanted; (3) docs/limitations.md: one 
    sentence that "not found" in the OpenAlex volume check means "no record 
    under this DOI", which for versioned and merged records is expected.
    - Follow-up (1) done 2026-11-02, commit 7e57d45: the volume-check row states
      the number of distinct works returned and how many carry another primary DOI
      (run_20261102_01, requests_used 0 on the reused w02 walks). Ten rows carry
      the clause; apart from Copernicus the largest are Access Microbiology 563,
      Rapid Reviews 368, Qeios hosted works 277, eLife 209 — version merges, as
      expected.
    - Follow-up (2) deferred, 2026-11-02. Source-year counts add nothing for
      F1000-type rows (the DOI resolution already finds 99.9% with the year
      agreeing), are not comparable for Access Microbiology and eLife (the
      OpenAlex source is the whole journal, the row counts posted-content works
      only, D-060), and for Copernicus would repeat the merge problem: source_years
      filters on primary_location.source.id, and a merged record's primary location
      is the final article. A Copernicus check would need locations.source.id,
      some 40 verified source ids for 29 journals in three DOI regimes, and would
      still compare different objects. openalex.source_ids stays empty for 1.4.0;
      README "Future work" keeps the item.
    - Follow-up (3) done 2026-11-02: the sentence is in docs/limitations.md
      (Classification).

- **Access:** OpenAlex requires an API key since 2026-02-13 (`mailto` is
  ignored). The key is read from `PRC_OPENALEX_API_KEY`, never from a
  tracked file, and is sent in the `Authorization` header; the request
  sidecar records the header name only, and a test asserts that the key
  string is absent from every file under `data/raw/openalex`, the
  manifests, the logs and the processed layer. Rate 5 requests/s
  (configured; the API allows 30 with a key); cost 0.10 USD per 1 000
  list calls, within the 1 USD/day free budget for the volume at hand
  (≈150 k DOIs → ≈1 550 calls); hard cap
  `openalex.budget.max_requests_per_run: 4000`; a capped walk is closed as
  failed and yields no row. Raw responses go to
  `data/raw/openalex/<scope>/<run_id>/…` under D-031 (immutable, SHA-256
  per page in the walk manifest); the summary sits under
  `openalex_diagnostics` in the run manifest, not under `scopes`, so the
  row-state logic of D-037 never sees these scopes and a failed walk blocks
  nothing. The stage runs after `analyse` and must be run again after any
  re-run of `analyse`; complete walks are reused without requests.
- **Vocabulary:** two `issue_type` values in `docs/data_dictionary.md`
  (`openalex_volume_check`, `openalex_pair_signal`); `append_dq_rows.py`
  reads the enum from the dictionary. `config/sources.yaml` gains an
  `openalex` block (base URL, auth header, per-request cap 100, rate,
  budget, source-id map, pair rows, `role: diagnostic`, terms URL).
  README "Future work" item 3 and D-041 point to this entry.
- **Rejected:** (b) would make OpenAlex a counting source, contrary to the
  permitted-source rule of the analysis plan; (c) would leave D-041 without
  the residual check the limitations need.
- **Evidence:** `src/extract/openalex_diagnostics.py`;
  `tests/test_openalex_diagnostics.py` (11 tests);
  https://help.openalex.org/api/authentication/ ;
  https://help.openalex.org/access/pricing/ ;
  https://help.openalex.org/api/deprecations/ (read 2026-11-02).

- Note 2026-11-05 (follow-up R5): the README's individual-stage example now
  runs `normalise,analyse`, then `openalex_diagnostics`, then `report`.
  The last stage writes `reports/CHECKSUMS.txt` after the diagnostics have
  updated `data_quality_log.csv`. The pipeline's existing stage order and
  the diagnostics implementation are unchanged.
- Note 2026-11-05 (snapshot provenance): the diagnostics record was written
  through the same manifest helper as the Sciety index snapshot, and that
  helper advanced `retrieval_finished_at`; the analysis tables took their
  snapshot line from that field. In run_20261102_01 the committed tables
  therefore carried `2026-11-05T10:42:10Z` (the time the interim rebuild
  re-recorded the last Crossref scope from stored pages) while the committed
  manifest carried `2026-11-05T11:51:33Z` (the diagnostics run), and the
  stage order normalise, analyse, openalex_diagnostics, report could not
  reproduce the tables byte for byte. Two corrections: the diagnostics stage
  writes its own `recorded_at` inside `openalex_diagnostics` and never
  touches `retrieval_finished_at` (`update_run_manifest_field(...,
  retrieval=False)`); the snapshot printed by the tables is now the latest
  `completed_at` of the selected Crossref and Sciety walks together with the
  `retrieved_at` of the Sciety index snapshot (`retrieval_snapshot` in
  `src/common/manifest.py`), so it depends only on the walks the counts were
  built from. The header line reads "Snapshot: last selected Crossref/Sciety
  walk completed <timestamp>."; for run_20261102_01 it is
  `2026-11-05T09:55:03Z`, the JMIRx Bio walk of D-072. `retrieval_finished_at`
  keeps its meaning of the last write by a retrieval stage and still
  advances when a scope is re-recorded from stored pages; it is no longer
  printed. Regression tests: `tests/test_retrieval_snapshot.py` (the helper
  ignores later manifest writes; the diagnostics write leaves the field; a
  full offline run, diagnostics, and a second analyse produce identical
  tables).
- Note 2026-12-30 (volume check of run_20261201_01): the check of
  run_20261201_01 has 35 rows; 107 626 DOIs requested; 33 141 found under
  the requested DOI; 74 485 not found under it; 73 823 returned under
  another primary DOI (stated in 27 rows). The numbers are sums over the
  rows and are not deduplicated. F1000-type rows: `f1000research` 4 977 of
  12 385 not found under the requested DOI (4 965 returned under another
  primary DOI), `wellcome_open_research` 1 264 of 4 066 (1 262),
  `open_research_europe` 786 of 1 577 (785). The findings of
  run_20261102_01 in the entry stay as the record of that run. The cause of
  the difference between the two runs is not established. A work returned
  under another primary DOI counts as not found
  (`docs/data_dictionary.md`). Scope: the check covers every item with
  counts whose `data_source` is `crossref` or `both` (35 in
  run_20261201_01); two of them, `biophysics_colab` and
  `rapid_reviews_infectious_diseases`, are counted from Sciety with
  Crossref as the cross-check. The works of a row are resolved by the DOI
  of the counting record (`counting_record_id`); where that id is not a
  DOI, by the DOI of the posting record (`posting_record_id`) and then by
  `work_doi`. In the two rows the counting record is a Sciety docmap and
  the posting record is empty, so their works are resolved by `work_doi`.
  The decision above is unchanged.

## D-067: F1000Research: both DOI forms enter the row selector

- **Date:** 2026-11-05
- **Status:** applied at the local re-run (register change applied; counts
  change when normalise/analyse/report are re-run on the existing walk)
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K1 (F1000Research DOI
  forms; the row begins in 2013 although the platform published from 2012).
- **Question:** F1000Research registered its early articles under
  `10.12688/f1000research.<vol>-<num>.v<n>` and later under
  `10.12688/f1000research.<id>.<n>`. The row selector accepted the second
  form only. Are the records of the first form part of the row, and is the
  prefix `10.3410` a second source?
- **Options considered:** (a) widen the row's `doi_regex`, `doi_pattern` and
  `doi_version_pattern` so that both forms are selected and canonicalised
  on a version-free stem, recovering the records from the existing complete
  walk without re-extraction; (b) add `10.3410` as a second scope; (c) leave
  the selector unchanged and document the gap as a limitation.
- **Decision:** (a). `doi_regex` and `doi_pattern` accept
  `^10\.12688/f1000research\.(?:\d+\.\d+|\d+-\d+\.v\d+)$`;
  `doi_version_pattern` has one capture group whose value is the
  version-free stem for either form (`…f1000research.<id>` or
  `…f1000research.<vol>-<num>`), so `2-73.v1 → 2-73`, `1-10.v2 → 1-10` and
  `15931.1 → 15931` as before. `launch_year` and `coverage_start_year`
  stay 2013: the platform's own About page (retrieved 2026-11-05) states
  the publication model but no launch year, so the recorded value is kept;
  the selected walk has 72 version records issued in 2012, representing
  71 canonical works before the eligible range; those 71 works are
  reported in `register_summary.n_works_outside_eligible_range` (D-060),
  not in a cell. (b) is rejected: `10.3410` belongs to H1 Connect
  (Crossref member 4950); on 2026-11-05 its journal-article subset held
  five F1000Research-labelled records among recommendation datasets,
  alternate spellings and developer-test deposits, and none of the opened
  records carried a relation to `10.12688`; it is not a source of this row.
  (c) is rejected because the records are already in the raw store.
- **Evidence:** `f1000-early-year-reconciliation.json` at local head
  `2747feb`, supplied 2026-11-05, reports no errors. The selected complete
  walk `crossref/works__10.12688__journal-article/run_20261102_01/w01`
  has 32 accepted pages and 545 journal-article records matching
  `^10\.12688/f1000research\.\d+-\d+\.v\d+$`, with 545 distinct version
  DOIs and 422 canonical works across all years. Issued-year record counts
  are 2012: 72, 2013: 332, 2014: 127, 2015: 10, 2016: 2, 2017: 1,
  2019: 1. The 2012 subset has 72 distinct DOIs and 71 canonical works;
  the 2013 subset has 332 distinct DOIs and 296 canonical works.
  The two historical traces of run_20261026_01 report the same populations;
  w01 is failed, not complete, and w02 is complete.
  Before the selector correction, no records of this form reached
  `data/interim/crossref_works__f1000research.csv`; 588 distinct targets
  of that form among the row's evaluation relations in run_20261102_01;
  https://f1000research.com/about (retrieved 2026-11-05);
  https://api.crossref.org/prefixes/10.3410 and
  https://api.crossref.org/works?filter=prefix:10.3410,type:journal-article&rows=1000
  (retrieved 2026-11-05); `data/processed/data_quality_log.csv` row DQ-018;
  `tests/test_normalise_records.py` (canonicalisation of both forms).
- **Consequences:** after the local re-run, the f1000research cells
  2013–2019 gain works (2012 enters `n_works_outside_eligible_range`), the
  `author_initiated` and `approval_threshold` group cells and the all-rows
  tables change accordingly, and Figures 1, 2, 3, 6 and 8 are redrawn. No
  re-extraction is needed: the records are recovered from the existing
  complete walk.

- Note 2026-11-05 (follow-up R3): the data dictionary clarifies that a
  record's issued year need not be its canonical work's counting year.
  `tools/check_f1000_early_years.py` compares the 2012 and 2013 record-year
  populations with the selected counting events and reconciles raw record
  occurrences, distinct version DOIs and canonical works against the interim
  and processed files. It checks accepted-page hashes, distinguishes the
  cited historical walk from the selected complete walk and makes no requests
  or dataset changes. The 288 versus 226 record-line discrepancy remains
  unresolved pending this check against the local raw store; neither DQ-018's
  cited figure nor the observed counts is revised here.
  In the processed snapshot at 9269f60, the 226 lines issued in 2012 comprise
  72 work records and 154 evaluation records; the work records represent
  71 canonical works. Counting distinct `canonical_work_id` values across
  all record types adds the empty string as a spurious 72nd value.

- Note 2026-11-05 (DQ-018 reconciliation after local head 2747feb):
  the original Phase B Step 1/K1 ruling supplied 288 records for 2012
  and described them as a single complete-walk count. That figure was
  copied into this decision and DQ-018. The follow-up clarification
  identifies its actual basis as a pooled tally across four stored walks:
  run_20261026_01/w01 (failed), run_20261026_01/w02 (complete),
  run_20261027_01/w01 and the selected run_20261102_01/w01 (complete).
  Each contributes the same 72 version records, giving 4 × 72 = 288
  occurrences, not 288 selected-walk records or canonical works.
  The original K1 counting command is not preserved; the provenance is
  the K1 ruling and this follow-up clarification, not a filtered Crossref
  `total-results` count. The original tally also stated 2,180 records
  overall, with issued-year figures 2012: 288, 2013: 1,328, 2014: 508,
  2015: 40, 2016: 8, 2017: 4, 2019: 4; these are retained here as the
  superseded claim, not as selected-walk evidence.
  The supplied diagnostic verifies three traces directly; the added
  run_20261027_01/w01 trace and pooled DOI-multiplicity check verify the
  four-trace account on the next local diagnostic run rather than infer
  it from equal counts. The two interim/processed comparisons now use
  `source_record_id` version DOIs on the processed side, not the
  version-free `work_doi` stem. Only the diagnostic and evidence
  description change; no work count, selector, table or figure changes.

- Note 2026-11-22 (DQ-018 reconciliation completed):
  `tools/check_f1000_early_years.py` was run against the local raw store
  and reported no errors. It read four walk traces of
  `works__10.12688__journal-article`: run_20261102_01/w01 (selected,
  complete), run_20261026_01/w01 (failed), run_20261026_01/w02 (complete)
  and run_20261027_01/w01 (complete). Each holds 545 volume-number record
  lines, 545 distinct DOIs and 422 canonical works; the 2012 subset of
  each is 72 record lines, 72 distinct DOIs and 71 canonical works.
  Pooled, the 2012 subsets give 288 record lines over 72 distinct DOIs;
  every DOI occurs four times and the four DOI sets are identical. No
  2012 DOI is repeated within a walk, and the raw, interim and processed
  2012 sets agree for every trace. The four-trace account of the figure
  288 given in the note of 2026-11-05 is verified. No work count,
  selector, table or figure changes. DQ-018 is set to `resolved`.
  Evidence: `data/probes/dq018_check_20261122/dq018-check.json`
  (SHA-256 2f47899f4bf9cd334acc9adeabc93c422b0e2839ecea4f06d938c73ffc9ef539).

## D-068: Cross-row preprint and version pairs are recorded, not merged

- **Date:** 2026-11-05
- **Status:** applied (documentation and data-quality row; no change to
  tables or figures in this release)
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K3 (the same manuscript
  observed by several rows is counted more than once in the deduplicated
  tables).
- **Question:** Work records of different register rows carry
  `has-preprint`, `is-preprint-of`, `is-version-of` and `has-version`
  relations to each other. Should these relations merge the two sides into
  one work in the deduplicated tables of this release?
- **Options considered:** (a) generalise the D-041 pairing to every
  relation type and row combination before release; (b) record the size of
  the effect as a data-quality row and a limitation and defer the
  generalised pairing to the next release; (c) ignore the relations.
- **Decision:** (b). In run_20261102_01, 105 distinct canonical-identifier
  pairs are linked by `has-preprint` and/or `is-version-of` relations
  across different rows (87 pairs by `has-preprint`, 104 by
  `is-version-of`; overlapping sets; 107 row-specific occurrences), after
  excluding the VeriXiv / Gates Open Research pair that D-041 already
  records. They are counted as separate works in the deduplicated group
  tables, so the all-rows deduplicated series is overstated by at most 105
  works over 2017–2026. The pairing mechanism of D-041 stays declared per
  row and is not generalised in this release; preset row DQ-019 (`row_id:
  all`, `issue_type: other`, `status: observed`) records the count, the
  limitations list the pairs by row combination, and README "Future work"
  item 7 names the generalised pairing (extension of D-041 to
  `has-preprint` on eLife Reviewed Preprint records). (a) is rejected for
  this release because the merge rule (which relation types suffice, and
  whether a reviewed preprint and a later version are one work for every
  row) needs its own ruling and tests; (c) would leave the overstatement
  undocumented.
- **Evidence:** `data/processed/records_*.csv` of run_20261102_01
  (`relation_json` of included work records; targets resolved through the
  rows' version patterns, never through titles); row-pair breakdown in
  `docs/limitations.md` (arcadia_science/elife_reviewed_preprints 30,
  review_commons/elife_reviewed_preprints 34,
  prelights/elife_reviewed_preprints 17, prereview/elife_reviewed_preprints
  13, and eight smaller combinations); `data/processed/data_quality_log.csv`
  row DQ-019; `tools/append_dq_rows.py` accepts `row_id: all` as the data
  dictionary already allows.
- **Consequences:** none on the published tables and figures of this
  release; the limitation and DQ-019 accompany them. The generalised
  pairing, when adopted, will lower `unique_works_all_rows_year` and the
  affected class and configuration group cells by at most 105 works.

## D-069: Observed editorial features in the register

- **Date:** 2026-11-05
- **Status:** applied (register and dictionary); the two new columns of
  `evidence_features_by_platform.csv` appear at the local re-run
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K4a (the configuration axis
  conflates platforms with and without a binding editorial decision, and
  platforms that disclose reports during review with those that disclose
  them only with the accepted article).
- **Question:** `binding_publication_decision` is derived from
  `prc_configuration` (`hybrid_public_discussion` → `true`, otherwise
  `false`). Overlay journals coded `core_publish_first` do take a binding
  decision but hold no public pre-decision discussion. How should the
  register represent what is observed on the platforms' own pages without
  re-coding the configuration axis in this release?
- **Options considered:** (a) add two observed fields to every row,
  `editorial_decision_observed` (`binary`, `none`, `unknown`) and
  `review_disclosure_timing` (`during_review`, `with_acceptance`, `none`,
  `unknown`), populated from the pages already recorded in `evidence_url`
  and from `configuration_note`, with `unknown` where those do not state
  it; (b) re-code `prc_configuration` for overlay journals; (c) leave the
  derived field as the only representation.
- **Decision:** (a). The fields are populated for all 44 rows from the
  existing evidence pages and notes, without new browsing; `unknown` is
  recorded where the note does not state the feature
  (`routledge_open_research` both fields, `emerald_open_research` decision,
  `peeriodicals` timing). Reviewer-assigned approval statuses, indexing
  thresholds and author-triggered steps are not editorial decisions
  (`none`); recommend/reject decisions of PCI, the editorial votes of
  SciPost and Copernicus, the editor decisions of Access Microbiology and
  JMIRx Med and the published decisions of Peeriodicals are `binary`.
  `during_review` means that reports are public before, or independently
  of, any publication decision (including services that take no
  decision); `with_acceptance` means that reports are released only with
  an accepted version or a positive decision (PCI, JMIRx Med, Access
  Microbiology). Both columns are exported to `config/platforms.csv` and
  added to `evidence_features_by_platform.csv`; the dictionary states that
  `binding_publication_decision` is configuration-derived while
  `editorial_decision_observed` is observed, and that the two differ for
  overlay journals with a binding decision and no public pre-decision
  discussion (JMIRx Med, JMIRx Bio). (b) is deferred: it would change the
  configuration series and needs the typology discussion of the data
  paper; (c) is rejected because the reviewer's distinction is real and
  observable.
- **Evidence:** `config/platforms.yaml` (`register_meta` vocabularies
  `editorial_decision_values`, `review_disclosure_timings`; per-row values
  next to `review_has_doi`); `src/common/register.py`
  (`PLATFORM_COLUMNS`, `REQUIRED_ROW_FIELDS`, `VOCABULARY_FIELDS`);
  `src/analyse/build_aggregates.py` (`FEATURE_COLUMNS`);
  `docs/data_dictionary.md` §2.1 and §6;
  `tests/test_register_schema.py::test_observed_editorial_features_are_declared_and_in_vocabulary`.
- **Consequences:** `config/platforms.csv` has two more columns now;
  `reports/tables/evidence_features_by_platform.csv` gains the two columns
  at the local re-run. No count, group table or figure changes.
- **Note, 2026-11-23:** the eleven rows added in 1.6.0 carry both fields.
  For the Episciences row `review_disclosure_timing` is `unknown` (D-082).

## D-070: MetaROR is a review or curation service on the configuration axis

- **Date:** 2026-11-05
- **Status:** applied at the local re-run (register applied; the
  configuration group tables change when analyse/report are re-run)
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K4b (MetaROR coded
  `core_publish_first` although it hosts no works).
- **Question:** MetaROR organises open review of preprints that are posted
  on external servers and repositories and publishes review reports and an
  editorial assessment. Does it satisfy the `core_publish_first` definition
  ("the platform publishes or posts the work, organises public review and
  issues a curation output without an accept/reject decision"), or the
  `review_or_curation_service` definition ("evaluates or curates works that
  are published or posted elsewhere; it neither hosts the work nor takes a
  publication decision")?
- **Options considered:** (a) `review_or_curation_service` (high); (b) keep
  `core_publish_first` with a note; (c) a new configuration value for
  publish-first services that do not host.
- **Decision:** (a). MetaROR evaluates preprints posted on external servers
  and repositories and issues reviews and an editorial assessment without
  hosting the work or taking a publication decision; under the axis-2
  definitions in README this is `review_or_curation_service`. The earlier
  `core_publish_first` coding conflicted with the hosting requirement of
  that category. `initiation_class` (`author_initiated`, high), `prc_role`
  (`review_service`), counting event and selector are unchanged. (b) would
  keep a definition conflict in the register; (c) would change the
  configuration vocabulary in a release under review. I collaborate with
  one of the platform's founders; this decision follows from the category
  definitions and is recorded here as a conflict-of-interest note for the
  data paper.
- **Evidence:** `config/classification_scheme.md` (axis-2 definitions and
  decision rules); `config/platforms.yaml` row `metaror`
  (`configuration_note`, `publish_arrangement: external_preprint_server`);
  https://metaror.org/ (recorded in the row's `evidence_url`,
  verified 2026-10-20); D-064 (counting from Crossref peer-review records).
- **Consequences:** after the local re-run, the `metaror` series
  (2024–2026) moves from the `core_publish_first` column to the
  `review_or_curation_service` column of
  `unique_works_by_configuration_year.csv` and
  `works_by_configuration_year.csv`, and Figure 6 is redrawn; the all-rows
  totals, the class tables and the row series are unchanged. The README
  register table and `config/platforms.csv` are updated now.

## D-071: Provisional flags cleared for VeriXiv and the seven F1000-infrastructure venues

- **Date:** 2026-11-05
- **Status:** applied at the local re-run (register applied; the eight rows
  enter the deduplicated tables when analyse/report are re-run)
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K8 (eight rows carry
  `provisional: true` although extraction is complete and their counts are
  published).
- **Question:** D-051 and D-052 kept VeriXiv and the seven venues added
  from the complete 10.12688 / 10.21956 walks provisional "until their first
  flattening". All eight rows have `extraction_status: complete` and a
  nonblank `unique_works_to_cutoff` in run_20261102_01
  (`reports/tables/register_summary.csv`). Does any unresolved issue
  justify keeping them out of the deduplicated tables?
- **Options considered:** (a) clear the eight flags, re-reading each
  venue's own workflow page against criteria 1–3 of
  `config/classification_scheme.md` and recording status changes; (b) keep
  the flags until the next run; (c) clear the flags for the active venues
  only.
- **Decision:** (a). The first flattening that D-051 and D-052 asked for
  has happened (run_20261027_01 and run_20261102_01); the workflow pages
  re-read on 2026-11-05 support criteria 1–3 for every venue
  (table below). Two notes are added: `molecular_psychology` becomes
  `status: closed` with `coverage_end_year: null` ("own About page states
  the journal is closed to all submissions, retrieved 2026-11-05; closure
  date not stated; open series to the cutoff under the D-024 convention"),
  and `digital_twin` records that the continuing Taylor & Francis journal
  page describes editor screening followed by single-anonymous review,
  i.e. not the platform-period workflow (the row already ends in 2025). A
  current closure statement is not retroactive evidence against a
  historical observation series. The register validator now accepts a
  `closed` row without `coverage_end_year` only when its `model_note`
  states "closure date not stated". (b) and (c) would keep complete,
  published series out of the deduplicated tables for no recorded reason.

  | Row | Criterion 1 (public before or independently of evaluation) | Criterion 2 (public, attributable evaluation output) | Criterion 3 (own-site documented workflow) | Operating status, 2026-11-05 |
  |---|---|---|---|---|
  | `verixiv` | screened preprint with DOI precedes optional review | names, reports and author responses with the preprint | https://verixiv.org/about/how-it-works/ | active; optional open review offered |
  | `stosunki_miedzynarodowe` | DOI publication after prechecks, before invited review | reviewer names and reports with the article | https://internationalrelations-publishing.org/about | active; continuous publication, no closure notice |
  | `nuclear_science_technology_open_research` | prechecks, publication, then review | reports, names, responses public | https://nstopenresearch.org/about/how-it-works/ | active; operator webinar announcement of 2026-10-26 (https://www.ans.org/news/2026-10-26/article-8519/ans-webinar-spotlights-nstor/) |
  | `digital_twin` | platform-period workflow: publication before named public review | public named reports | https://digitaltwin1.org/about (platform period); https://www.tandfonline.com/journals/tdtw20/about-this-journal (continuation, single-anonymous) | closed 2025 (unchanged) |
  | `molecular_psychology` | publication precedes named public review | public named reports | https://molecularpsychology.org/about | closed: "This journal is now closed to all submissions"; date not stated |
  | `materials_open_research` | public DOI article before review | public named reports and responses | https://materialsopenresearch.org/about | dormant (unchanged); submission model still described |
  | `cobot` | publication after prechecks, before review | public reviewer names and reports | https://collaborative-robot.org/about | dormant (unchanged); no closure notice |
  | `bioethics_open_research` | policy: peer review takes place after publication | identities, manuscripts and reports published; approval statuses | https://bioethicsopenresearch.org/about/policies | active (unchanged) |

  All URLs retrieved 2026-11-05.
- **Evidence:** the table above; `reports/tables/register_summary.csv` of
  run_20261102_01 (`extraction_status: complete`, nonblank
  `unique_works_to_cutoff` for all eight rows); D-051 and D-052
  ("provisional until their first flattening"); `config/platforms.yaml`
  (eight `provisional: false`, `molecular_psychology` status and
  `model_note`, `digital_twin` `model_note`); `src/common/register.py`
  (validator rule for closed rows); tests
  `tests/test_decision_log_consistency.py`, `tests/test_preprint_pairs.py`,
  `tests/test_owner_prefix_scopes.py`, `tests/test_register_only_is_blank.py`
  (the provisional gate is now exercised on a copy of the register).
  The archived cross-row pair list for run_20261102_01, reconstructed by
  joining the VeriXiv and Gates Open Research rows of `works_included.csv`
  on canonical work id and checked against
  `normalisation_summary.json::preprint_pairs`, contains 55 pairs: 1 counted
  on both rows, 51 with the Gates side outside its eligible range and 3
  with the Gates side excluded as `ambiguous_cutoff_date`.
- **Consequences:** after the local re-run, all eight rows enter
  `unique_works_all_rows_year`, `unique_works_all_rows_by_row_year`, the
  class and configuration group tables and `evidence_features_by_platform`
  (binding decision no longer blank); the VeriXiv side of the 55 D-041
  pairs is now counted (one pair appears in `cross_platform_overlap`;
  the Gates side of the other 54 is outside that row's range or excluded);
  Figures 2, 3, 6 and 8 are redrawn. Row series are unchanged;
  `register_summary.provisional` becomes `false` for the eight rows and
  `status` of `molecular_psychology` becomes `closed`.

- Note 2026-11-05 (follow-up R4): the earlier reference to three pairs
  confused the synthetic D-041 fixture with the run's cross-row pair list.
  The observed split is 55 / 1 / 51 / 3 as recorded in Evidence above.
  The one overlap is `doi:10.12688/gatesopenres.16311`; the excluded
  Gates ids are `gatesopenres.16376`, `gatesopenres.16382` and
  `gatesopenres.16384`. This corrects the expected-effects description,
  not the pairing rule or any output.

## D-072: JMIRx Bio row; pending candidates from the PRC Alliance members list

- **Date:** 2026-11-05
- **Status:** applied (register, candidates, scope); the row's counts are
  applied at the local re-run, after the ISSN scope is walked
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K9 (JMIRx Bio, the second
  JMIRx overlay journal, is absent from the register) and the
  register-construction comparison with the PRC Alliance members list made
  during the internal pre-submission review, 2026-11-05.
- **Question:** (1) How is JMIRx Bio added without re-walking the shared
  10.2196 prefix of run_20261102_01? (2) What is recorded for the Alliance
  member organisations that match neither register file by organisation
  name?
- **Options considered:** (1a) a second container-title row inside the
  existing 10.2196 journal-article walk, which would require re-walking the
  whole prefix scope; (1b) a new row selected by the journal ISSN 2819-2044
  (one walk of 52 records on 2026-11-05), added to run_20261102_01 as an
  extension under the D-057 precedent; (1c) defer to the next release.
  (2a) assess all 23 unmatched members now; (2b) record the services that
  may operate an evaluation workflow as pending candidates with the
  Alliance list as evidence and defer the assessment; (2c) ignore the
  comparison.
- **Decision:** (1b) and (2b). Row `jmirx_bio` mirrors `jmirx_med`
  (organisation `jmir`, `mixed` / medium, `core_publish_first` / medium,
  `overlay_journal`, counting event `final_article`, `editorial_decision_observed`
  binary, `review_disclosure_timing` with_acceptance, D-050 companion rule
  unchanged) with `extraction_selector.crossref.issn` 2819-2044,
  `record_types` journal-article, `doi_regex` `^10\.2196/`,
  `sample_work_doi` 10.2196/53721 (a research article of 2024 with a
  `has-preprint` relation among the records opened on 2026-11-05),
  `launch_year` and `coverage_start_year` 2023 (first record issued
  2023-07-21), `provisional` false, `register_status` quantified,
  `verified_on` 2026-11-05. The scope
  `works__issn_2819-2044__journal-article` is added to the enumerated and
  pinned scopes; run_20261102_01 is extended by this one scope (cutoff,
  policy and all other scopes unchanged; the per-scope `software` record in
  the run manifest documents the extension commit, precedent D-057).
  Eight Alliance members (openRxiv, Research Ideas and Outcomes, Replication
  Research, The Scientific Review, Knowledge Commons, OpenScholar,
  DIGITAL.CSIC, Openlab Ecuador) are recorded in
  `config/excluded_candidates.yaml` with `verification_status: pending`,
  `failed_criterion: null` and the reason "identified from the PRC Alliance
  members list on 2026-11-05; assessment deferred to the next release";
  `candidate_type` and `operator` are placeholders until the assessment. The
  remaining unmatched members are funders, libraries and infrastructure
  bodies and are not candidate observation series.
  Observation for the local walk: among the 52 records opened on 2026-11-05
  one companion item is titled "Author's Response to Peer Reviews of …"
  (singular; 10.2196/72764), which the D-050 regex does not match; the
  regex is kept identical to JMIRx Med as ruled, and the local run's
  companion count will show whether an extension of D-050 is needed.
- **Evidence:** https://xbio.jmir.org/ and
  https://support.jmir.org/hc/en-us/articles/360034752692-What-is-JMIRx
  (retrieved 2026-11-05); https://api.crossref.org/works?filter=issn:2819-2044&rows=100
  (retrieved 2026-11-05: total-results 52, all journal-article under
  10.2196, container-title "JMIRx Bio", earliest issued 2023-07-21);
  https://publish-review-curate.org/members/ (retrieved 2026-11-05: 18
  member organisations represented in the register, 2 in the
  excluded-candidates file, 23 without a match by organisation name);
  `docs/register_construction.md`; `config/platforms.yaml`,
  `config/excluded_candidates.yaml`; tests `tests/test_issn_scope.py`
  (scope id, selector, mirrored fields), `tests/test_owner_prefix_scopes.py`
  (ISSN walk on the offline fixture; companions kept, not counted),
  `tests/test_register_schema.py` (pending candidates).
- **Consequences:** the register has 45 observation series of 27
  organisations (42 quantified, 3 register-only). Until the ISSN scope is
  walked locally, `jmirx_bio` has no run data: its cells in
  `works_by_row_year` are blank with `extraction_status` not complete and it
  blocks the `mixed` and `core_publish_first` group cells of 2023 onwards.
  After the local walk and re-run, `register_summary`, `works_by_row_year`,
  `works_included`, the `mixed` class and `core_publish_first` configuration
  group cells 2023–2026, the all-rows tables, `evidence_features_by_platform`,
  `cross_platform_overlap` (if any JMIRx Bio article pairs with another
  row) and Figures 1, 2, 3, 6 and 8 change; `excluded_candidates.csv`
  gains eight rows now.
- **Note, 2026-11-23:** seven of the eight pending candidates are assessed
  in D-080; Knowledge Commons stays `pending` (note of 2026-11-22 to D-080).
  The pending-set test is replaced. Whether DARIAH has joined the Alliance
  since the members list of 2026-11-05 was read is not verified; the
  comparison with the list is to be repeated.

## D-073: Evaluation event date from `issued` only; earlier interval in the tie-break

- **Date:** 2026-11-05
- **Status:** applied (code); no counting event of run_20261102_01 changes
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K10 (the Crossref evaluation
  branch fell back from `issued` to `created`, contradicting the documented
  date semantics; the tie-break for overlapping candidate intervals ordered
  same-precision records by record id, not by date).
- **Question:** (a) May `created` ever date a Crossref evaluation record?
  (b) Among candidates of the same precision whose intervals overlap a
  coarser record, which one is chosen?
- **Options considered:** (a1) keep the fallback and document it; (a2)
  `issued` only, `created` kept as a diagnostic column, undated records
  excluded with `missing_event_date`. (b1) keep the id order; (b2) insert
  the interval (start, end) into the sort key after the precision rank and
  before source, type and record id.
- **Decision:** (a2) and (b2). `created` is a registration timestamp and
  `docs/limitations.md` already declares it a provenance diagnostic; the
  code now matches that statement. The tie-break reads: finer precision;
  earlier interval; Crossref over Sciety; `posted-content` over
  `journal-article`; smallest `source_record_id` (`docs/data_dictionary.md`
  §5.2).
- **Evidence:** internal pre-submission review, 2026-11-05: in
  run_20261102_01 no Crossref evaluation record used the `created` fallback
  (0 of all evaluation records have empty `issued`), and of the 36
  `date_order_ambiguous` cases that mix year- and day-precision candidates
  none is displaced by the new key (0 displaced). Code:
  `src/normalise/clean_and_normalise.py` (`review_records`),
  `src/common/eligibility.py` (`choose_earliest`); tests
  `tests/test_eligibility_rules.py`
  (`test_tie_break_prefers_the_earlier_day_record_over_a_smaller_record_id`,
  `test_evaluation_record_without_issued_has_no_interval_and_is_missing_event_date`).
- **Consequences:** none for the published tables and figures of
  run_20261102_01 (0 fallback uses, 0 displaced cases); the rule binds
  future runs. `event_date_raw` of a Crossref evaluation record is now
  `issued` or empty.

## D-074: One Crossref relation line per (source, review record, reviewed work)

- **Date:** 2026-11-05
- **Status:** applied at the local re-run (record files)
- decided_by: researcher
- **Trigger:** internal pre-submission review, 2026-11-05, item S3 (the
  Crossref branch of the normaliser wrote one `evaluation_relation` line per
  interim line, so a review met again in another walk or page of the same
  interim repeated its relation lines; the Sciety branch yields one line
  per evaluation and target).
- **Question:** Are repeated relation lines a defect of the record files or
  a feature to retain?
- **Options considered:** (a) de-duplicate on
  (`source`, `review_record_id`, `reviewed_work_id`) in the Crossref branch
  and keep the dictionary text of `evaluation_relation` ("one (evaluation,
  reviewed work) pair") unchanged; (b) keep the repeats and document them.
- **Decision:** (a). The analysis already treats relations as a set, so the
  repeats carry no information; the record files should match the
  dictionary. The first line met for a key is kept (the pages of a walk are
  read in order).
- **Evidence:** internal pre-submission review, 2026-11-05: 118,448 excess
  relation lines across 19 row record files of run_20261102_01. Code:
  `src/normalise/clean_and_normalise.py` (`review_records`,
  `seen_relations`); tests `tests/test_normalise_records.py`
  (`test_crossref_relation_lines_are_unique_per_review_and_target`,
  `test_relation_key_is_unique_in_every_records_file` on the offline
  fixture).
- **Consequences:** after the local re-run the record files
  `data/processed/records_<row_id>.csv` shrink by 118,448 lines across 19
  rows; `n_evaluation_records`, the evaluation and work counts, every table
  and every figure are unchanged. Checksums of the record files change.

## D-075: Criterion 1 names the start of the evaluation; Review Commons workflow history

- **Date:** 2026-11-05
- **Status:** applied
- decided_by: researcher
- **Trigger:** external review 2026-11, comment K7 (criterion 1 did not
  state whether publish-first requires public availability before reviewing
  begins or only before the review results are disclosed; a single
  `model_since` with notes may not represent workflow changes, particularly
  for Review Commons).
- **Question:** What exactly does criterion 1 test, and how are dated
  workflow changes of a service recorded?
- **Options considered:** (a) criterion 1 tests public availability of the
  work before the evaluation begins, independently of any later publication
  decision; (b) criterion 1 tests public availability before the review
  results are disclosed; (c) leave the wording as it was ("before, or
  independently of, the outcome of the evaluation"). For the history: (i)
  dated changes with URLs and retrieval date in `model_note`; (ii) a new
  structured field; (iii) nothing.
- **Decision:** (a) and (i). Criterion 1 in `config/classification_scheme.md`
  now reads: the work is publicly available before the evaluation begins,
  independently of any later publication decision; the disclosure moment of
  the reports is a separate observable (`review_disclosure_timing`, D-069).
  Review Commons' `model_note` records the dated changes found on the
  service's own pages: 2021-08-01 preprint mandatory before transfer
  (reports' public posting optional), 2022-06-01 reports and author
  response posted by the service at transfer to the first affiliate
  journal, 2023-07-01 only manuscripts with a public preprint reviewed,
  2024-04-08 Development / Journal of Cell Science pilot, affiliate
  journals 17 (2021) to 28 (About page); all retrieved 2026-11-05. Before
  2023-07-01 a manuscript could enter review before its preprint was
  posted, so for 2020–2023 criterion 1 holds per work only where the
  preprint predates the review; the dataset does not test this per work and
  the series is kept whole with the note. The external review named no
  further change that is absent from the service's pages, so no entry is
  marked "reported by external review, not verified on the service's
  pages". A structured history field (ii) is deferred: one service needs
  it so far.
- **Evidence:**
  https://www.reviewcommons.org/blog/new-policies-on-preprints-and-extended-scooping-protection/,
  https://www.reviewcommons.org/blog/new-policy-review-commons-makes-preprint-peer-review-fully-transparent/,
  https://www.reviewcommons.org/authors/,
  https://www.reviewcommons.org/blog/development-and-journal-of-cell-science-expand-collaboration-with-review-commons-a-new-trial-to-support-efficient-peer-review/,
  https://www.reviewcommons.org/about/ (all retrieved 2026-11-05);
  `config/classification_scheme.md` (criterion 1); `config/platforms.yaml`
  (`review_commons.model_note`).
- **Consequences:** none for any table or figure; no row changes class,
  configuration or coverage. The wording binds future candidate
  assessments and the pending candidates of D-072.

## D-076: Notice identification

- **Date:** 2026-11-05
- **Status:** decided; applied at the local re-run
- decided_by: researcher
- **Trigger:** ruling of 2026-11-05 on the R2 measurement following internal
  pre-submission review, 2026-11-05.
- **Question:** should separate correction, corrigendum, erratum and
  retraction notices deposited as `journal-article` remain counted in
  1.5.0, or be excluded before the release freeze?
- **Options considered:** retain the counted works and document the measured
  limitation; implement a broad title-prefix exclusion now; implement a
  delimiter-qualified title pattern with a journal-article-only guard now;
  defer implementation until Crossref `update-to` / `relation` coverage
  has been measured and a metadata-first rule can be assessed.
- **Decision:** identification of separate notices is approved in principle,
  but implementation is deferred to the next minor release. The agreed
  title-based design, pending the `update-to` assessment, is the
  case-insensitive pattern
  `^(Correction|Corrigendum|Erratum|Retraction)(:|\s+(to|for)\b)`
  restricted to `journal-article` records on the 25 journal-output rows.
  Records would be retained with a `correction_notice` flag, not dropped.
  No pattern, flag, exclusion rule or counted-work change is implemented
  for this freeze.
- **Rationale:** SciPost exceeds the 0.5% threshold by 0.061523 percentage
  points; on JMIRx Med, two of the four notices are correction-to-companion
  residuals already documented under D-050. The measured net effect is
  30 works across four rows. Title matching, even with a record-type
  guard, is a heuristic with a demonstrated false-positive class.
  Crossref offers `update-to` / `relation` metadata whose coverage has
  not yet been measured on the stored walks. Introducing a heuristic now
  and replacing it with a metadata rule next release would change the same
  four series twice.
- **Consequences:** the 30 notice works remain counted in 1.5.0.
  Preset rows DQ-021 through DQ-024 record them as `issue_type=other`,
  with their DOIs and unchanged count status. The limitation and release
  note are documented; tables, figures, register configuration, extraction
  and counting code are unchanged. DQ-018's raw-record reconciliation
  remains a release-freeze blocker; this decision does not resolve it.
- **Next-release task (not undertaken now):** measure Crossref `update-to`
  / `relation` coverage for the 30 notices and across all 25 journal-output
  rows from stored walks; assess false positives, false negatives and
  notice-to-target identification; propose metadata-first identification
  with the title pattern as a fallback before implementing an exclusion.
- **Implemented 2026-11-21:** separate notices are identified, kept in the record files
  and excluded from the work count with `exclusion_reason = correction_notice`;
  `register_summary.csv` reports their number per row in `n_correction_notice_works`.
  The rule is the title pattern of this entry, extended by the forms "Retraction
  notice" and "Expression of concern", applied to `journal-article` records on the
  25 journal-output rows. On the counted works of run_20261102_01 it selects 30
  works: SciPost 23, JMIRx Med 4, F1000Research 2, Wellcome Open Research 1.
  A metadata-first rule was assessed and not adopted. The stored walks do not hold
  `update-to` (the field was not in `select`); `relation` is empty for 27 of the 30
  notices and holds only `has-preprint` for 3. A diagnostic query to Crossref on
  2026-11-21 found 25 of the 30 registered as updates (SciPost 23 of 23,
  F1000Research 2 of 2, Wellcome Open Research 0 of 1, JMIRx Med 0 of 4), so update
  metadata would miss 5 notices on two rows. `update-to` is to be added to the
  selected fields at the next extraction.
  Related rulings of the same date: the `withdrawn` rule also covers titles of the
  form "[Withdrawn] ..." (Qeios); works marked as retracted in the title stay counted
  and are reported in the data-quality log (DQ-025).

### Evidence

Measurement date: 2026-11-05. The supplied
`prc_run_20261102_01_9269f60_processed.zip` contains `works_included.csv`
and all `records_*.csv` following the local rebuild at `9269f60`.
Its SHA-256 is
`34aab8dcf633d7746d3ffa538973aa9c65e4235669a4ca6092bb9125c5eb01ed`.

The screen matches `^(Correction|Corrigendum|Erratum|Retraction)\b`,
case-insensitively, on work-record titles after trimming outer whitespace,
requiring an empty record-level exclusion reason. Candidates are joined
to works with both `included=true` and `in_eligible_range=true`, then
deduplicated by `(row_id, canonical_work_id)` and assigned the work's
`counting_year`. Denominators use all counted works under those same
conditions and agree with `register_summary.csv` at `9269f60`.
All 51 candidate titles were inspected: 30 are notices and 21 are ordinary
research works. The latter comprise 20 Copernicus papers and one
F1000Research paper about correction methods or data, not notices.

The table covers every register row whose `output_types` includes
`version_of_record`. Years omitted from a row's notice-year column are
zero within its eligible range, not observations outside that range.
Rapid Reviews: Infectious Diseases is an evaluation-only overlay row
without work-record titles for its 700 counted targets, so its notice
share is not estimable by this screen; the supplementary VeriXiv screen
finds zero matching counted works out of 135.

| Row | Counted works | Screen | Notices | Ordinary | Notice share | Notice works by counting year |
|---|---:|---:|---:|---:|---:|---|
| `elife_reviewed_preprints` | 4,815 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `f1000research` | 12,315 | 3 | 2 | 1 | 0.016240% | 2017: 1; 2018: 1 |
| `wellcome_open_research` | 4,067 | 1 | 1 | 0 | 0.024588% | 2025: 1 |
| `gates_open_research` | 508 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `open_research_europe` | 1,577 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `hrb_open_research` | 758 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `stosunki_miedzynarodowe` | 99 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `nuclear_science_technology_open_research` | 70 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `digital_twin` | 51 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `molecular_psychology` | 28 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `materials_open_research` | 22 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `cobot` | 35 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `bioethics_open_research` | 10 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `nihr_open_research` | 337 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `health_open_research` | 73 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `open_research_africa` | 263 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `routledge_open_research` | 111 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `meded_publish` | 1,365 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `emerald_open_research` | 150 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `scipost` | 4,096 | 23 | 23 | 0 | 0.561523% | 2020: 1; 2021: 2; 2022: 2; 2023: 3; 2024: 2; 2025: 4; 2026: 9 |
| `copernicus_interactive_public_peer_review` | 63,507 | 20 | 0 | 20 | 0.000000% | 0 in all eligible years |
| `jmirx_med` | 151 | 4 | 4 | 0 | 2.649007% | 2021: 2; 2024: 1; 2026: 1 |
| `jmirx_bio` | 14 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `access_microbiology` | 850 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |
| `qeios_hosted_works` | 3,603 | 0 | 0 | 0 | 0.000000% | 0 in all eligible years |

D-060 excludes all 398 eLife screening matches and all 10 Access
Microbiology matches as `no_posting_record`, even where a record's
exclusion reason is empty. They therefore contribute no counted notices.
The eLife gate requires a `posted-content` record of the same canonical
stem, not simply a journal-article date in 2023 or later.

The two F1000Research retractions are separate notices naming different
original article DOIs ([2017 notice](https://doi.org/10.12688/f1000research.11888.1),
[2018 notice](https://doi.org/10.12688/f1000research.15324.1)).
The Wellcome item is also a separate notice identifying a different
original article ([notice](https://doi.org/10.12688/wellcomeopenres.25462.1)).
The delimiter-qualified pattern still matches the ordinary Copernicus
paper "Correction for a measurement artifact of the Multi-Angle Absorption
Photometer (MAAP) at high black carbon mass concentration levels", labelled
as a research article on its [publication page](https://doi.org/10.5194/amtd-5-6553-2012).
Its matched record is `posted-content`, so the agreed record-type guard
avoids this observed false positive; it does not establish that no ordinary
journal article could have a similar title.

The complete 51-candidate evidence follows. Identical titles do not merge
distinct canonical works; in particular, the two SciPost corrections
ending `8.4.088-update-1` and `8.4.088-update-2` remain distinct.

| Row | Canonical work id | Year | Matched record type | Classification | Title |
|---|---|---:|---|---|---|
| `f1000research` | `doi:10.12688/f1000research.11888` | 2017 | journal-article | notice | RETRACTION:  How blockchain-timestamped protocols could improve the trustworthiness of medical science |
| `f1000research` | `doi:10.12688/f1000research.15324` | 2018 | journal-article | notice | RETRACTION: Optimization of conditions for the biological treatment of textile dyes using isolated soil bacteria |
| `f1000research` | `doi:10.12688/f1000research.17082` | 2018 | journal-article | ordinary_article | Correction of gene model annotations improves isoform abundance estimates: the example of ketohexokinase (Khk) |
| `wellcome_open_research` | `doi:10.12688/wellcomeopenres.25462` | 2025 | journal-article | notice | RETRACTION: The genome sequence of the horse’s hoof clam, Hippopus hippopus (Linnaeus, 1758) |
| `scipost` | `doi:10.21468/scipostphys.10.5.099-update-1` | 2025 | journal-article | notice | Correction: The folded spin-1/2 XXZ model: II. Thermodynamics and hydrodynamics with a minimal set of charges |
| `scipost` | `doi:10.21468/scipostphys.12.6.207-update-1` | 2023 | journal-article | notice | Correction: Exact hydrodynamic solution of a double domain wall melting in the spin-1/2 XXZ model |
| `scipost` | `doi:10.21468/scipostphys.13.2.013-update-1` | 2022 | journal-article | notice | Correction: Multiple relaxation times in perturbed XXZ chain |
| `scipost` | `doi:10.21468/scipostphys.13.4.088-update-1` | 2022 | journal-article | notice | Correction: Scaling at quantum phase transitions above the upper critical dimension |
| `scipost` | `doi:10.21468/scipostphys.15.1.009-update-1` | 2023 | journal-article | notice | Correction: Electronic excitations of the charged nitrogen-vacancy center in diamond obtained using time-independent variational density functional calculations |
| `scipost` | `doi:10.21468/scipostphys.15.3.088-update-1` | 2024 | journal-article | notice | Correction: Loop counting matters in SMEFT |
| `scipost` | `doi:10.21468/scipostphys.16.2.057-update-1` | 2024 | journal-article | notice | Correction: The Virasoro minimal string |
| `scipost` | `doi:10.21468/scipostphys.18.1.009-update-1` | 2026 | journal-article | notice | Correction: Excitonic Bloch equations from first principles |
| `scipost` | `doi:10.21468/scipostphys.18.3.078-update-1` | 2026 | journal-article | notice | Correction: Single-boson exchange formulation of the Schwinger-Dyson equation and its application to the functional renormalization group |
| `scipost` | `doi:10.21468/scipostphys.18.3.083-update-1` | 2025 | journal-article | notice | Correction: On the origin of species thermodynamics and the black hole - tower correspondence |
| `scipost` | `doi:10.21468/scipostphys.20.2.047-update-1` | 2026 | journal-article | notice | Correction: On-demand analogue spacetime in superconducting networks: Grey holes, dynamical instability and exceptional points |
| `scipost` | `doi:10.21468/scipostphys.20.3.090-update-1` | 2026 | journal-article | notice | Correction: Spin-orbital magnetism in moiré Wigner molecules |
| `scipost` | `doi:10.21468/scipostphys.20.6.152-update-1` | 2026 | journal-article | notice | Correction: BCOV on the large Hilbert space |
| `scipost` | `doi:10.21468/scipostphys.8.4.060-update-1` | 2020 | journal-article | notice | Correction: Asymptotic temperature of a lossy condensate |
| `scipost` | `doi:10.21468/scipostphys.8.6.082-update-1` | 2021 | journal-article | notice | Correction: Ferromagnetism of LaCoO$_3$ films |
| `scipost` | `doi:10.21468/scipostphyscodeb.35-update-1` | 2025 | journal-article | notice | Correction: QArray: A GPU-accelerated constant capacitance model simulator for large quantum dot arrays |
| `scipost` | `doi:10.21468/scipostphyscore.4.2.010-update-1` | 2025 | journal-article | notice | Correction: The Folded Spin-1/2 XXZ Model: I. Diagonalisation, Jamming, and Ground State Properties |
| `scipost` | `doi:10.21468/scipostphyscore.6.1.012-update-1` | 2023 | journal-article | notice | Correction: Composite-boson formalism applied to strongly bound fermion pairs in a one-dimensional trap |
| `scipost` | `doi:10.21468/scipostphyscore.8.4.088-update-1` | 2026 | journal-article | notice | Correction: Classification of topological insulators and superconductors with multiple order-two point group symmetries |
| `scipost` | `doi:10.21468/scipostphyscore.8.4.088-update-2` | 2026 | journal-article | notice | Correction: Classification of topological insulators and superconductors with multiple order-two point group symmetries |
| `scipost` | `doi:10.21468/scipostphyslectnotes.106-update-1` | 2026 | journal-article | notice | Correction: Lecture notes on large deviations in non-equilibrium diffusive systems |
| `scipost` | `doi:10.21468/scipostphyslectnotes.24-update-1` | 2021 | journal-article | notice | Correction: Phase transitions in the early universe |
| `scipost` | `doi:10.21468/scipostphyslectnotes.82-update-1` | 2026 | journal-article | notice | Correction: The quantum Ising chain for beginners |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amt-2018-18` | 2018 | posted-content | ordinary_article | Correction of CCI cloud data over the Swiss Alps using ground-based radiation measurements |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amt-2020-293` | 2020 | posted-content | ordinary_article | Correction of a lunar irradiance model for aerosol optical depth retrieval and comparison with star photometer |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amt-2021-171` | 2021 | posted-content | ordinary_article | Correction of wind bias for the lidar on-board Aeolus using telescope temperatures |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amtd-4-7337-2011` | 2011 | posted-content | ordinary_article | Correction technique for raman water vapor lidar signal dependent bias and suitability for water vapor trend monitoring in the upper troposphere |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amtd-5-3611-2012` | 2012 | posted-content | ordinary_article | Correction of static pressure on a research aircraft in accelerated flight using differential pressure measurements |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amtd-5-6553-2012` | 2012 | posted-content | ordinary_article | Correction for a measurement artifact of the Multi-Angle Absorption Photometer (MAAP) at high black carbon mass concentration levels |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amtd-7-8521-2014` | 2014 | posted-content | ordinary_article | Correction of raindrop size distributions measured by Parsivel disdrometers, using a two-dimensional-video-disdrometer as a reference |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/amtd-8-6395-2015` | 2015 | posted-content | ordinary_article | Correction of water vapor absorption for aerosol remote sensing with ceilometers |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/egusphere-2023-1862` | 2023 | posted-content | ordinary_article | Correction of stratospheric age-of-air derived from SF                   <sub>6</sub>                   for the effect of chemical sinks |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/egusphere-2023-2356` | 2023 | posted-content | ordinary_article | Correction of temperature and relative humidity biases in ERA5 by bivariate quantile mapping: Implications for contrail classification |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/egusphere-2025-4954` | 2025 | posted-content | ordinary_article | Correction and Calibration Protocol for Isotope Data via CRDS: A Study Case for N                   <sub>2</sub>                   O and Other Isotope Systems |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/essd-2025-796` | 2026 | posted-content | ordinary_article | Correction of the Observatoire Haute Provence electrochemical concentration cell (ECC) ozonesonde 1991–2023 data record |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/gmd-2024-185` | 2024 | posted-content | ordinary_article | Correction of Air-Sea Heat Fluxes in the NEMO Ocean General Circulation Model Using Neural Networks |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/gmdd-6-2551-2013` | 2013 | posted-content | ordinary_article | Correction of approximation errors with Random Forests applied to modelling of aerosol first indirect effect |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/hessd-11-9027-2014` | 2014 | posted-content | ordinary_article | Correction of systematic model forcing bias of CLM using assimilation of cosmic-ray neutrons and land surface temperature: a study in the Heihe catchment, China |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/hessd-12-5749-2015` | 2015 | posted-content | ordinary_article | Correction of real-time satellite precipitation with satellite soil moisture observations |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/hessd-7-9067-2010` | 2010 | posted-content | ordinary_article | Correction of upstream flow and hydraulic state with data assimilation in the context of flood forecasting |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/mr-2021-64` | 2021 | posted-content | ordinary_article | Correction of field instabilities in biomolecular solid-state NMR by simultaneous acquisition of a frequency reference |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/tcd-9-2709-2015` | 2015 | posted-content | ordinary_article | Correction of albedo measurements due to unknown geometry |
| `copernicus_interactive_public_peer_review` | `doi:10.5194/wes-2023-11` | 2023 | posted-content | ordinary_article | Correction of motion influence for nacelle based lidar systems on floating wind turbines |
| `jmirx_med` | `doi:10.2196/109921` | 2026 | journal-article | notice | Retraction: Comparison Between Male and Female Survivors of Sexual Abuse and Assault in Relation to Age at Admission to Therapy, Age of Onset, and Age at Last Sexual Assault: Retrospective Observational Study |
| `jmirx_med` | `doi:10.2196/29878` | 2021 | journal-article | notice | Correction: Authors’ Response to Peer Reviews of “Impact of COVID-19 Testing Strategies and Lockdowns on Disease Management Across Europe, South America, and the United States: Analysis Using Skew-Normal Distributions” |
| `jmirx_med` | `doi:10.2196/29879` | 2021 | journal-article | notice | Correction: Author’s Responses to Peer Reviews of “Forecasting the COVID-19 Pandemic in Saudi Arabia Using a Modified Singular Spectrum Analysis Approach: Model Development and Data Analysis” |
| `jmirx_med` | `doi:10.2196/64958` | 2024 | journal-article | notice | Correction: Human Brucellosis in Iraq: Spatiotemporal Data Analysis From 2007-2018 |

- Note 2026-11-22: the raw-record reconciliation of DQ-018, named above as a
  release-freeze blocker, was completed on 2026-11-22; see the note of that
  date to D-067.

## Q-4: Cross-DOI work correspondence for Gates Open Research / VeriXiv

- **Date:** 2026-10-20
- **Status:** method decided by user ruling, 2026-10-20 (option (a), both sides);
  implementation pending until the VeriXiv
  review deposit is confirmed; resolved before release freeze — see D-041
- decided_by: researcher
- **Question:** Which relation types and which source (Crossref `relation`
  on the article, on the preprint, or both) establish the correspondence,
  and is the overlap reported per work pair or per year?
- **Options:** (a) `is-preprint-of`/`has-preprint` resolved from both
  records, pair level; (b) additionally OpenAlex linkage; (c) defer until
  the VeriXiv selector is confirmed.
- **Ruling:** (a). OpenAlex only as a diagnostic in the data-quality log.

## Q-5: alternative sources for Sciety groups absent from the docmaps index

- **Date:** 2026-10-30
- **Status:** resolved; PeerRef is counted from Crossref since 2026-12-01
  (D-106)
- decided_by: researcher
- **Question:** MetaROR, Review Commons, PeerRef and The Unjournal list evaluations on their Sciety group pages and own sites, but are absent from the docmaps index. Which admissible source, if any, would carry them, and under what register entry?
- **Decision so far:** none in 1.4.0. The rows stay `quantified` / `source_not_covering`; group cells exclude and name them (D-061).   Update 2026-10-31: Crossref selectors are available for MetaROR and The
  Unjournal (D-058 follow-up, D-063); Review Commons and PeerRef depend on
  sciety/sciety#4254.
- Update 2026-10-31: Crossref selectors adopted for The Unjournal (D-063), MetaROR (D-064) and Review Commons (D-065), all applied at the next extraction. PeerRef remains source_not_covering and depends on sciety/sciety#4254; a direct request to the service follows if Sciety declines.
- **Note, 2026-11-15:** the Early Evidence Base is a possible diagnostic
  source for PeerRef; the probe is deferred.
- **Note of 2026-12-01:** PeerRef is counted from its Crossref
  peer-review records (D-106); the question is closed for the four
  services. The probe of the Early Evidence Base was not made.

## D-077 DataCite admitted as a source through row-declared repository selectors only

- Date: 2026-11-14
- Status: decided (source admission only; no row is quantified by this decision)
- decided_by: researcher
- Question: Octopus mints its DOIs through DataCite and has been register_only
  because DataCite was outside the permitted sources (D-028). Under what
  condition, if any, may DataCite be used?
- Options considered: (a) admit DataCite as a general third source, including
  discovery of services by resource type or relation type; (b) admit it only
  through a selector declared on a register row that names a DataCite
  repository identifier; (c) keep two sources and leave Octopus register_only.
- Decision: (b). A register row may declare a DataCite selector that names one
  repository (client) identifier. Records are retrieved by that identifier
  only. Resource type, relation type, publisher name, title and URL may filter
  records inside the retrieved repository; they never select records across
  repositories, never discover candidate services and never attribute records
  to a row. A service whose records sit in a general-purpose repository shared
  with unrelated depositors cannot be quantified from DataCite under this
  decision. Unit of count, treatment of peer-review records, versions and the
  counting event of any DataCite row are set by separate decisions.
- Evidence: read-only probe of 2026-11-14, 13 requests, all HTTP 200
  (data/probes/datacite_probe_20261114T084105Z/summary.json;
  tools/datacite_probe.py). Repository upnf.octopus (provider Jisc, prefix
  10.57874) holds 11,094 records; the publisher query "Octopus" returns
  11,101, i.e. 7 records of other repositories. Relation type Reviews:
  41,882 records, of which 29,927 belong to one library repository.
  Resource type PeerReview: 36,188 records, of which 25,054 are in Zenodo.
  The four review prefixes declared in the register (10.21956, 10.5256,
  10.68336, 10.3310) return 0 DataCite records.
- Consequences: no count, table or figure changes. Octopus stays
  register_only until the row-specific decisions are taken and the
  extraction is implemented and tested. Statements naming two permitted
  sources are amended when the first DataCite row is quantified. The status
  of OpenAlex as a diagnostic source is unchanged.

## D-078: Octopus counts reviewed publication families, dated by the DataCite `created` timestamp

- **Date:** 2026-11-14
- **Status:** decided; extraction not implemented; `octopus` stays
  `register_only`
- decided_by: researcher
- **Question:** Under D-077 the Octopus repository can be read from
  DataCite. What is a work, which event counts it, how are the DOIs of
  successive editions treated, which relation names the reviewed work,
  and which field dates the event when no record carries an `Issued`
  date?
- **Options considered:** unit: (a) every DOI; (b) every publication
  family; (c) families with at least one public review. Event: (d) first
  public posting of the family, with the evaluation requirement of D-036,
  as for `qeios_hosted_works` (D-001); (e) the earliest review. Date:
  (f) the DataCite `created` timestamp; (g) `publicationYear`; (h) D-073
  applied unchanged, which excludes every record. Reviewed work: (i) the
  `Reviews` relation only; (j) `Reviews`, and `Continues` for a review
  family that carries no `Reviews` relation.
- **Decision:** (c), (d), (f) and (j).
  1. A work is a publication family: a record without an `IsVersionOf`
     relation (a container or a standalone record). Records with
     `IsVersionOf` are editions of their container and are never counted
     separately.
  2. An evaluation record is a review family (resource type general
     `PeerReview`). Its reviewed work is the family of the target of its
     `Reviews` relation. A review family that carries no `Reviews`
     relation on any of its records takes the target of its `Continues`
     relation instead. In both cases the target must be a record of the
     repository; a review with neither relation creates no work. `Continues`
     is never read on a review family that has a `Reviews` relation, nor on
     any record that is not a review. The number of works identified
     through `Continues` is reported at every run.
  3. Counting event: first public posting of a family that has at least
     one review; posting and review are both dated on or before
     `analysis_cutoff_date`. The row joins the set derived under D-036
     when the register row is written.
  4. Posting and review are dated by the UTC date of the `created`
     timestamp of the family record. This is an exception to D-073 limited
     to DataCite rows whose records carry no `Issued` date; D-073 is
     unchanged for Crossref records.
  5. The number of families without a review is recorded in this decision
     only. It enters no register row, series, table or figure.
- **Rationale:** reviews are optional on the platform: a publication is
  posted without assessment and a review is a separate, voluntary
  publication type, so a posted family without a review is not an
  evaluated work. `qeios_hosted_works` already counts a hosted work only
  when it has a public review (D-001). No record carries an `Issued` date.
  `publicationYear` has year precision, so the cutoff cannot be applied
  inside the cutoff year, and it differs from the year of `created` for
  18 of 611 containers. `created` has day precision
  for every record; it is a registration timestamp, which is why the
  exception is stated and limited. 3 of the
  11 review families carry `Continues` and no `Reviews`
  relation; with option (i) their reviewed works would be lost. All
  3 were read on the platform on 2026-11-14 and each
  `Continues` target is the publication the review assesses, so the
  relation is admitted for review families only.
- **Evidence:** https://www.octopus.ac/author-guide ;
  https://www.octopus.ac/octopus-aims ; offline check of the complete
  walk (`tools/datacite_offline_check.py`;
  `data/probes/datacite_probe_20261114T103951Z/octopus_offline_check.json`): 11,094 records =
  9,745 standalone, 611 containers and 738
  editions; every edition names exactly one container and every version
  and review relation target lies inside the repository. Families created
  on or before 2026-09-30: 10,325 (9,979 of type PROBLEM,
  335 of the six other research types, 10 reviews,
  1 other); 31 families were created after that date.
  Review families: 11, of which 10 created on or
  before 2026-09-30; 8 name their target by `Reviews`,
  3 by `Continues` and 0 by neither; none
  carries both. Review families read on the platform (2026-11-14):
  10.57874/j8bh-ed11 reviews 10.57874/dgr5-ma73;
  10.57874/v5jw-aa78 reviews 10.57874/w5jk-cn56;
  10.57874/xtsb-xs05 reviews 10.57874/nmvx-c419.
  Reviewed families: 10, of which 9 meet point 3
  at 2026-09-30 (6 identified by `Reviews`,
  3 by `Continues` only).
- **Consequences:** no count, table or figure changes. Still to do before
  the row can be quantified: the register row with its DataCite selector
  and `eligibility_events`, the extraction and normalisation code with
  tests, the deliberate update of the set pinned under D-036, and the
  date-semantics paragraph of `docs/limitations.md`.
- **Note 2026-11-14 (wrapper records and bulk-loaded records):** two
  additions to the counting rule.
  (i) Wrapper records over external objects ("Pearls") are not works of
  the row. None is present among the 11,094 records of the repository
  as retrieved on 2026-11-14; the check is repeated at every extraction.
  (ii) A family is bulk-loaded, and is not counted as a work even when a
  review of it exists, if its first creator meets any of three
  conditions: the creator name is `Octopus, Science`; the name ends in
  `(GB)` or `(UK)`; or `nameType` is `Organizational`. Such records were
  not submitted by an author: the platform was pre-populated with
  research problems in 2022 (5,379 records under `Octopus, Science`,
  created in July and December 2022), and research questions of UK
  public bodies were loaded in September and November 2024 (1,995
  records ending in `(UK)`; 1,996 with `nameType` `Organizational`).
  `nameType` alone is not sufficient: the 2022 records and the `(GB)`
  records carry `Personal`. Reviews of bulk-loaded families remain
  evaluation records and add nothing to the count.
  Every extraction lists first creators with 20 or more records that
  meet none of the three conditions, for manual inspection.
  Effect on 2026-11-14: of the nine reviewed families dated on or before
  the cutoff, five remain; three families of public bodies and
  `10.57874/w5jk-cn56` are excluded. Of the three works identified
  through `Continues` only, two (`10.57874/dgr5-ma73` and
  `10.57874/w5jk-cn56`) are bulk-loaded; of the five remaining works,
  four are identified by `Reviews` and one (`10.57874/nmvx-c419`) by
  `Continues`. Point 2 is unchanged. The two 2024 loads are not linked
  as versions (`IsNewVersionOf` absent on all 1,995 `(UK)` records);
  whether they duplicate each other in content is not established.
  Still to do, in addition to the list under Consequences: the
  bulk-load test on the first creator and the listing of first creators
  with 20 or more records that meet none of the three conditions.
- **Evidence (note):** https://www.octopus.ac/blog/introducing-pearls ;
  https://www.ukrn.org/2023/09/15/octopus_blog/ ;
  `data/probes/datacite_probe_20261114T103951Z/`
- **Note, 2026-11-16:** the `data_source` vocabulary has no value for
  DataCite. It is extended when the `octopus` row is written and quantified,
  together with the statements naming two permitted sources (D-077,
  Consequences); nothing changes in 1.6.0.

## D-079: Automated evaluation outputs satisfy criterion 2; `evaluation_mode`

- **Date:** 2026-11-15
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** ScreenIT was excluded under D-026 because its outputs are
  produced by automated screening tools. QED Science publishes a catalogue of
  preprints selected by an automated score. Does a public output produced
  without human reviewers satisfy criterion 2, and how are such series kept
  apart from human evaluation in the counts?
- **Options considered:** (a) keep automated outputs outside the register;
  (b) admit them when the output is public and attributable to the service,
  mark them with a new field and report them outside the class totals;
  (c) admit them without distinction.
- **Decision:** (b). A public evaluation or curation output attributable to
  the service satisfies criterion 2 whether or not human reviewers produced
  it. A new register field `evaluation_mode` takes the values `human` and
  `automated`; all 45 existing rows are `human`. Rows with
  `evaluation_mode: automated` are shown separately and enter neither the
  class totals nor the grand total. The exclusion of ScreenIT under D-026 is
  reversed. In release 1.6.0 the two automated rows (ScreenIT; the QED
  Science catalogue "The 1%") are `register_only`.
  Outcome for ScreenIT (2026-11-20): the row is `dormant` with
  `launch_year`, `model_since` and `coverage_start_year` 2020 and
  `coverage_end_year` 2022. The Sciety catalogue showed 24,814 evaluations
  on 2026-11-19; the earliest evaluation found in the group feed is dated
  2020-05-06 and the latest 2022-06-05 (3 of 2,361 feed pages did not
  open). The end year is the year of the latest evaluation, after the
  `ncrc` row; no statement of the group about a suspension was found.
  `data_source` is `none` and the group slug is recorded in
  `sciety_group_slug`: the validator requires a nested Sciety selector for
  `data_source: sciety`, and that selector would schedule the group for
  extraction.
- **Consequences:** `register_meta` and `src/common/register.py` declare the
  vocabulary before any row uses it;
  `src/analyse/build_aggregates.py` excludes automated rows where the
  headline tables are formed, not where group members are collected, so
  that an automated row cannot take over the earlier attribution of a
  work; `docs/data_dictionary.md` and
  `docs/analysis_plan.md` state the rule.
- **Evidence:** https://sciety.org/groups/screenit/about;
  https://the-one-percent.qedscience.com/ (both retrieved 2026-11-15);
  https://sciety.org/groups (2026-11-19);
  https://sciety.org/articles/activity/10.1007/s11071-020-05946-3;
  https://sciety.org/articles/activity/10.5664/jcsm.10422;
  https://pmc.ncbi.nlm.nih.gov/articles/PMC9620783/ (2026-11-19 and
  2026-11-20).

## D-080: Assessment of the eight pending candidates of D-072

- **Date:** 2026-11-15; CoScience amended 2026-11-16 (D-090)
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** D-072 recorded eight PRC Alliance members as pending. What is
  recorded for each, and for the related services met during the assessment?
- **Decision:**
  - Register rows, all `register_only`: Research Ideas and Outcomes, article
    types without mandatory pre-publication review (D-088); Replication
    Research (`author_initiated` high, `hybrid_public_discussion` medium,
    `overlay_journal`, counting event `final_article`; the Senior or
    Associate Editors take the final decision; reviewer names are published
    unless a reviewer asks for pseudonymisation; `review_disclosure_timing`
    is `unknown`, because the constitution states that full reports are
    published after the final decision, for which the vocabulary has no
    value; D-091); The Scientific Review (D-087); Psicológica and the
    DIGITAL.CSIC review module (D-086); the QED Science catalogue and
    ScreenIT (D-079; both `community_initiated`,
    `review_or_curation_service`; ScreenIT `dormant`).
  - Excluded, criterion 2, `comparator: false`: openRxiv (a preprint server
    operator; it issues no evaluation output of its own), Knowledge Commons,
    Open Scholar (the candidate name is corrected from "OpenScholar"; the
    organisation coordinated the DIGITAL.CSIC module and the Psicológica
    model but issues no evaluations itself), Openlab Ecuador, and the QED
    Science tool for authors.
  - Excluded, criterion 1, `comparator: true`: Research Ideas and Outcomes,
    article types with mandatory pre-publication review (D-088).
  - `not_verifiable`: LIBRE (the operator's page describes the design, review
    DOIs and the end of the project; no published review has been found, so
    criterion 2 is not confirmed) and CoScience, formerly the Self-Journal of
    Science (criterion 3: the home page does not describe the workflow; no
    review on an article page has been verified).
- **Consequences:** the set of pending records defined by D-072 no longer
  exists; `test_alliance_pending_candidates_are_recorded` is replaced by a
  check that none of the eight Alliance identifiers is pending and that the
  pending set equals the six records named in D-083 and D-090.
- **Evidence:** `config/excluded_candidates.yaml` and the register rows
  (per-candidate URLs); https://openscholar.info/projects/libre/ and
  https://www.sjscience.org/ (retrieved 2026-11-16).
- **Note of 2026-11-22 (state of the register and of the excluded-candidates
  file):** seven of the eight candidates of D-072 are assessed. Knowledge
  Commons is recorded as `pending` (`verified_on`
  2026-11-05), not as excluded under criterion 2; by the ruling of
  2026-11-21 it is assessed in release 1.6.0 together with the five
  services of D-090, point 7. EMBO Press is no longer pending (D-083), so
  the pending set consists of Knowledge Commons and those five services.
  Replication Research: the register records `review_disclosure_timing`
  `during_review`; the full reviews and the decision of the editor posted
  after each round, before the final decision, were read for four
  manuscripts on 2026-11-20 (`configuration_note` of the row). The value
  `unknown` given above and in D-091, point 2, is superseded.
- Note of 2026-12-28: this entry covers the row `replication_research`;
  its medium configuration confidence rests on the reading of four
  manuscripts recorded in the note of 2026-11-22.

## D-081: Re-verification of the twelve earlier exclusions

- **Date:** 2026-11-15; Researchers.One amended 2026-11-16 (D-090)
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** Twelve records of `config/excluded_candidates.yaml` carried
  decisions of 2026-10-20 (eight verified, four not verifiable). Do they
  stand after the platforms' pages were read again?
- **Decision:** Three records move to the register as `register_only` rows:
  ScreenIT (D-079), ResearchHub (D-089) and the Sinai Immunology Review
  Project (`community_initiated` medium, `review_or_curation_service`
  medium, `dormant`, series left open; criterion 3 rests on the project's
  own GitHub repository under the own-source rule of D-090). Nine stay
  excluded:
  - GigaScience, GigaByte, PeerJ: criterion 1, `comparator: true`. Reasons
    are rewritten; GigaByte is marked for reassessment after a Crossref
    probe of preprint links; the PeerJ operator is PeerJ, part of Taylor &
    Francis Group.
  - EMBO Early Evidence Base: criterion 2; a diagnostic source only (D-065).
  - PubPeer: criterion 2, `comparator: false`.
  - Hypothesis (annotation tool) and journal clubs built on it: from
    `not_verifiable` to criterion 2, verified. A club with its own operator
    and described process is assessed as a separate candidate (D-084).
  - Episciences as a platform: from `not_verifiable` to criterion 2,
    verified; the journals that publish review reports are a register row
    (D-082).
  - Comments on bioRxiv and medRxiv: criterion 2; the operator is openRxiv.
  - Researchers.One: from criterion 3, `not_verifiable`, to criterion 2,
    `comparator: false`, verified. Articles are public on submission and the
    service calls its public comment section its peer review, but no
    structure, reviewer requirement, identifier or service-issued assessment
    is described, and the comments read on two article pages on 2026-11-16
    are not reviews. The terms still speak of "public or traditional/private
    review". The Journals and Communities features were not examined and are
    the condition for reassessment.
- **Supersedes:** D-026 and D-028 for ScreenIT, Sinai and Researchers.One;
  D-028 and D-033 for ResearchHub; amends D-026 and D-028 for hypothes.is,
  Episciences and the comment sections.
- **Evidence:** `config/excluded_candidates.yaml` (per-candidate URLs);
  https://researchers.one/faqs and https://researchers.one/terms (copies of
  2026-11-16).
- **Note of 2026-11-22 (state of the register and of the excluded-candidates
  file):** Sinai Immunology Review Project: the register records
  `coverage_end_year` 2020, the year of the latest review found in the
  history of the project repository (`model_note` of the row); the series
  is not left open. GigaByte: the probe of preprint links was made on
  2026-11-20; in 20 articles a preprint was named for every article, and
  its first version preceded submission in 3, followed submission in 14
  and could not be dated in 3. The record stays excluded under criterion 1
  as a comparator.
- Note of 2026-12-28: this entry covers the row
  `sinai_immunology_review_project`, which carries
  `community_initiated` (medium).

## D-082: Journals hosted on Episciences that publish review reports

- **Date:** 2026-11-15; wording and axis ruling of 2026-11-16 (D-090);
  probe outcome of 2026-11-20
- **Status:** decided; applied 2026-11-20; the row stays provisional
- decided_by: researcher
- **Question:** Episciences requires a preprint in an open archive before
  evaluation but leaves the publication of reports to each journal. Is there
  a register row, and for which journals?
- **Options considered:** (a) keep the platform excluded as a whole; (b) one
  row per journal; (c) one row listing the journals verified by hand, after
  the Copernicus precedent (D-027).
- **Decision:** (c). The catalogue of 2026-11-15 lists 48 journals. Three
  state that review reports are published with accepted articles: Movement
  & Sport Sciences – Science & Motricité, Journal of Theoretical,
  Computational and Applied Mechanics, and Journal of Studies of Earth's
  Deep Interior. They form one `register_only` row, `author_initiated`
  (medium), `overlay_journal`, `editorial_decision_observed` binary,
  `review_disclosure_timing` unknown (see the outcome below). The row is
  `core_publish_first` (medium) by a row-specific ruling after D-016: the
  preprint is public before review, no public discussion precedes the
  decision and reports appear with or after the accepted article;
  `provisional: true` under D-091, item 9: the ruling is conditional on
  the probe. For the other 45 journals publication
  of reports is not confirmed; they stay outside the row. Compositionality,
  whose policy allows an editor's commentary with an accepted article, is
  recorded as a candidate pending one published example.
  Probe conditions: a journal stays in the row when at least one published
  report is found for an article accepted under the policy in force, and
  leaves it when none is found on the article pages and in the open archive
  for all articles of the window (articles published after the policy
  started and at least three months before the probe; all articles when
  fewer than ten). The share of articles with a report is descriptive and
  sets the confidence level. The flag is cleared when the practice is
  confirmed for at least one journal and the time of disclosure is
  established. If no report is found for Movement & Sport Sciences, which
  is moving new submissions to the platform, it becomes a candidate.
  Outcome of the probe (2026-11-19 and 2026-11-20). Journal of
  Theoretical, Computational and Applied Mechanics stays: a public review
  file was confirmed for 41 of 60 articles published up to 2026-08-19, the
  earliest on 2021-04-16; Crossref carries a `has-review` relation for 38
  of 64 articles; the file appeared between the day of publication and
  163 days later; all eight review records created for articles published
  since 2026-04-13 show "No file". Journal of Studies of Earth's Deep
  Interior stays: no article page links to a report, but the original
  reviewer comments with the authors' replies were found for 2 of 10
  articles in non-final versions of the authors' deposits on Zenodo, in both
  cases before acceptance; the open archive is one of the two places named
  in the probe conditions. The date on which its policy took effect is not
  established. Movement & Sport Sciences becomes a candidate: the move to
  the platform was announced on 2026-11-06 and no article was published
  there on 2026-11-19. The row therefore lists two journals. `launch_year`,
  `model_since` and `coverage_start_year` are 2021, the year of the first
  documented public review file, not the year in which a journal or the
  platform was founded. `organisation_id` is `ccsd`, the operator of the
  platform; CCSD takes no editorial decisions and the journals have
  different owners. `configuration_confidence` is low, because the share
  of articles with a confirmed report is below 80 per cent in both
  journals. `review_disclosure_timing` is `unknown`: the two journals
  differ and no single value applies. The flag `provisional: true` stays,
  because the time of disclosure is not established.
- **Evidence:** https://www.episciences.org/journals/ (2026-11-15);
  https://jtcam.episciences.org/page/submission;
  https://zenodo.org/records/4696158;
  https://hal.science/hal-04199894/document;
  https://jsedi.episciences.org/en/for-authors;
  https://zenodo.org/records/16420567;
  https://zenodo.org/records/20084922;
  https://manager.episciences.org/mss/news/index;
  https://www.ccsd.cnrs.fr/en/publish-review-curate-prc/ (2026-11-19).
- **Note of 2026-12-07:** `config/classification_scheme.md` named the row
  `core_publish_first` (medium) until this date, while the register, the
  table of the README and `register_summary.csv` carry low, as decided
  after the probe. The scheme is corrected to low in release 1.6.1. No
  count, table or figure changes.
- Note of 2026-12-28: the numbers of journals in D-090, D-091 and
  `docs/search_log.csv` agree with this entry as follows. The catalogue
  lists 48 journals: 3 form the row and 45 stay outside it. Of the 45,
  Compositionality is a pending candidate and 44 rest on the record of the
  excluded platform, which is the number in the note of source 7 of the
  search log.
- Note of 2026-12-28: the ruling on axis 2 above lost its object under
  D-108, which records the two workflow features instead. What this entry
  records about the services stays valid. The entry covers the row
  `episciences_published_review_reports`.

## D-083: EMBO Press and Peerage of Science excluded under criterion 1

- **Date:** 2026-11-15; Peerage of Science amended 2026-11-16 (D-091);
  probe outcome of 2026-11-20
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** The Early Evidence Base filter names EMBO Press and Peerage
  of Science among its sources. Are they candidates?
- **Decision:** EMBO Press was first recorded as `pending` (`failed_criterion:
  null`, `comparator: false`): preprints are encouraged, not required, and
  the review process file is published for accepted papers, but authors may
  ask for journal reports to be posted on a preprint; the size and timing of
  that route are unknown. Manuscripts arriving through Review Commons are
  counted in the Review Commons row. Peerage of Science is excluded under
  criterion 1, `comparator: true`, verified. Its own site no longer opens;
  archived copies of the site (FAQ and review examples, snapshots of
  2017-01-13; "How it works", snapshot of 2017-01-12), saved by the
  completion audit, describe access to manuscripts and reviews only after
  validation and under a non-disclosure agreement. Archived copies are an
  own source for an exclusion (D-090). The record was `not_verifiable`
  under criterion 3 until the snapshots were on file.
  Outcome of the probe (2026-11-20). EMBO Press is excluded under
  criterion 1, `comparator: true`, verified: in ten articles of 2023 to
  2025 selected because a preprint preceded submission, eight review
  process files held reports commissioned by the journal, one a transfer
  from Review Commons and one a transfer from another journal. The route
  by which journal reports are posted on a preprint on request was not
  examined; its size is unknown, and it would be assessed as a separate
  candidate.
- **Evidence:** https://www.embopress.org/transparent-process;
  https://eeb.embo.org/about (2026-11-15).

## D-084: Preprint Club is a register row

- **Date:** 2026-11-15
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** The journal club that succeeded the Sinai project posts
  reviews of preprints on its own site. Is it a register row?
- **Decision:** Yes, `register_only`: `community_initiated` (high),
  `review_or_curation_service` (high), `review_service`, active;
  `launch_year` and `coverage_start_year` 2024, by the earliest dated review
  found on the site (2024-05-03), after the JMIRx Bio precedent of D-072.
  An article by the club dates its start to late 2020; an article is not an
  own source (D-090), so the year is kept in the note with attribution, and
  both years move together if earlier reviews are found. Speakers
  choose preprints posted elsewhere; reviews follow a standard format with
  three scales and are posted on the club's site; the club takes no
  publication decision. It is a separate organisation from the Sinai
  project (separate rows after D-022). Notes for the row: not every
  discussed preprint receives a written review; the review list holds 99
  distinct review pages (2026-11-15); reviews carry no identifiers; the site
  also carries a review by a group from other institutions, so the four
  founding institutions are not an exhaustive description of the operator.
- **Evidence:** https://www.preprintclub.com/mission;
  https://www.preprintclub.com/preprint-reviews (2026-11-15).
- **Note of 2026-11-22 (state of the register and of the excluded-candidates
  file):** the register records `launch_year` and
  `coverage_start_year` 2020, not 2024: the page of the first hub of the
  club states that it was founded in 2020, and the earliest review found
  on the site is dated December 2020 and is also kept in an archived copy
  of June 2021 (`model_note` of the row). The current list on the site
  shows the latest 100 reviews only, starting in May 2024. Point 6 of
  D-091 is superseded for this row.

## D-085: When an evaluation output is attributable to a service

- **Date:** 2026-11-15; three-condition form of 2026-11-16 (D-090)
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** Neither the scheme nor the log states how reader comments
  are told apart from evaluation outputs under criterion 2; the earlier
  cases (PubPeer and preprint comment sections excluded; ScienceOpen,
  Octopus, PREreview and Peeriodicals in the register) were decided one by
  one.
- **Options considered:** (a) any one of a list of features suffices; (b)
  three conditions must hold together, with the features as evidence.
- **Decision:** (b). An output satisfies criterion 2 when it is public,
  evaluative in content and tied to the service's process. Evidence of the
  third condition: a distinct record type for reviews or assessments; a
  structure or template set by the service; requirements on reviewers, or
  their invitation or approval by the service; identifiers of the output; an
  assessment or status issued by the service on the work. Openness to any
  registered user is not an obstacle. A service's own description of its
  comments as peer review is not sufficient for inclusion.
- **Applied to:** Researchers.One (excluded, D-081), The Scientific Review
  (D-087), Sinai and Preprint Club (included), the comment sections of
  bioRxiv and medRxiv (excluded).

## D-086: Psicológica and the DIGITAL.CSIC review module are two rows

- **Date:** 2026-11-15; probe outcome of 2026-11-20
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** Psicológica is published only in the DIGITAL.CSIC repository
  and runs on the software of its review module; the reviews of both sit in
  one repository. One row or two?
- **Decision:** Two rows and two organisations, after the two Qeios rows of
  D-001. Row `psicologica` (SEPEX and the University of Valencia;
  `author_initiated` high, `hybrid_public_discussion` medium,
  `overlay_journal`; `launch_year`, `model_since` and `coverage_start_year`
  2022, the year from which the journal operates through the repository,
  after the MedEd Publish precedent; counting event `final_article`) counts
  manuscripts of the journal: the editor invites reviewers, signed reviews
  are posted from submission (with DOIs for reviews posted in 2022 and
  2023 only: 20 of the 85 reviews harvested in November 2026 carry one,
  the latest posted on 2023-03-31), the editor accepts or rejects, and
  rejected manuscripts stay public with their reviews but are not counted
  under `final_article`. Medium confidence on axis 2: a submission may be
  rejected before the preprint is posted for serious methodological or
  linguistic problems, which is more than a technical check. Row
  `digital_csic_review_module` (CSIC; `author_initiated`) counts only
  reviews invited by authors of works outside the journal; there is no
  decision. Conditions: the probe assigns the records of the module
  collection to one row or the other; the module row is `dormant` if only
  the reviews of the 2016 pilot exist outside the journal; a DataCite path
  under D-077 belongs to the row whose reviews carry DOIs.
  Outcome of the probe (2026-11-19 and 2026-11-20). A harvest of the
  review collection returned 103 reviews: 85 of manuscripts of
  Psicológica (2022 to 2026), 4 of articles of the bulletin Iberomyrmex
  (2025) and 14 of 7 works outside journals, deposited between 2016-04-06
  and 2018-04-17. The module row covers the 14 reviews; six of them come
  from the pilot on the e-IEO repository and are items of the review
  collection of DIGITAL.CSIC. The row is `dormant` with
  `coverage_start_year` 2016 and `coverage_end_year` 2018, the year of the
  latest review, after the `ncrc` row; the operator has not announced the
  end of the service. `classification_confidence` is high (a CSIC page
  states that reviews are conducted at the invitation of the authors) and
  `configuration_confidence` is medium (the module is described as
  separate from editorial services, but no source states that no decision
  follows); `provisional` is false. None of the 14 reviews carries a DOI,
  so there is no DataCite path for this row. A review is assigned to a
  row by the collection of the reviewed work; this was done by hand and is
  not part of the pipeline. Iberomyrmex is recorded as an excluded
  candidate under criterion 1: its four reviews are attached to
  publisher's versions of published articles and no preprint posted
  before review was found; open review is voluntary according to the web
  instructions; 4 of 13 items of the journal collection have a review,
  all from 2025. It is reassessed if reviews appear for articles of the
  2026 volume or a preprint posted before review is found.
- **Evidence:** https://psicologicajournal.com/about/;
  https://psicologicajournal.com/for-authors/;
  https://digital.csic.es/handle/10261/131210 (2026-11-15);
  https://www.cid.csic.es/biblioteca/article/open-peer-review-module?lang=en;
  https://bibliotecas.csic.es/es/modulo-revisiones-abiertas-dc-destacado;
  https://digital.csic.es/handle/10261/309518;
  https://iberomyrmex.mirmiberica.org/en/author-instructions
  (2026-11-19 and 2026-11-20).

## D-087: The Scientific Review: basis of criterion 2 and the qualifying review

- **Date:** 2026-11-15
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** Reviews on the platform are open comments by users. What
  satisfies criterion 2, and which review qualifies a work for counting?
- **Decision:** Row `the_scientific_review`, `register_only`,
  `author_initiated` (medium), `core_publish_first` (medium). Criterion 2
  rests on public signed reviews and on the article-level assessment issued
  by the platform. Comments whose visibility the reviewer has restricted are
  not counted. The qualifying review is the platform's own "substantive
  review" (a comment with at least three "Notable" marks); the counting rule
  follows Qeios (first public posting plus at least one qualifying review).
  Medium confidence: reviews of imported, previously published works may be
  a second entry route; first submissions pass a brief editorial check; the
  platform describes itself as a beta.
- **Consequences:** the `eligibility_events` text matches the D-036 pattern;
  the pinned set of `tests/test_binding_decision_consistent.py` is updated
  deliberately.
- **Evidence:** https://thescientificreview.org/about;
  https://thescientificreview.org/how-tsr-differs (copies of 2026-11-15).
- **Note of 2026-11-29 (the qualifying review):** the guide for reviewers
  of the platform, read on 2026-11-29, names no number of marks: "A
  comment substantial enough to earn Notables counts as a substantive
  review", and it lists substantive reviews as "comments strong enough to
  be marked Notable". The threshold of three marks in the decision above
  is not found there; whether a page read on 2026-11-15 stated it was not
  established. The row follows the wording of the guide: the qualifying
  review is a public comment that carries the mark Notable. On
  2026-11-29 three such comments, by two users who are not among the
  authors, stood under one work of eight (note to D-101); the number of
  marks on each comment was not recorded. The guide also states that a
  review stays attached to a work through its new versions, which agrees
  with `version_linked_review: false`. The values of the row are
  unchanged.

## D-088: Research Ideas and Outcomes: two arrangements; editorial screening

- **Date:** 2026-11-15
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** The journal requires pre-publication review for eight
  article types and publishes sixteen others without it, after an editorial
  evaluation, opening them to post-publication review. How is each
  arrangement recorded, and does the editorial evaluation fail criterion 1?
- **Decision:** The sixteen article types form row `rio_voluntary_review`,
  `register_only`: `author_initiated` (high), `core_publish_first` (medium),
  `editorial_decision_observed` none. The eight types with mandatory review
  are an exclusion under criterion 1 with `comparator: true`: such a
  manuscript is not published without two positive reviews or the
  endorsement of a journal editor, and a preprint is optional for authors.
  An editor's evaluation of a manuscript before publication without peer
  review is treated as screening, not as evaluation in the sense of
  criterion 1; whether this applies to another service is decided case by
  case. The publisher announced on 2026-10-28 that the journal will have
  moved to a full publish-review-curate model by mid-2027.
  Outcome of the reading of 2026-11-20: in 20 articles of the sixteen
  types (not a random sample) no review or comment dated after
  publication was found on the pages of the journal; 14 articles had no
  reviews and 6 had ten reviews marked as pre-submission or
  pre-publication. `configuration_confidence` is therefore low, not
  medium.
- **Evidence:** https://riojournal.com/about (2026-11-15, 2026-11-16);
  https://blog.pensoft.net/2026/10/28/research-ideas-and-outcomes-rio-journal-joins-the-publish-review-curate-alliance-as-a-founding-member/.

## D-089: ResearchHub: funding proposals with public reviews

- **Date:** 2026-11-15; counting rule of 2026-11-16 (D-090, D-091); probe
  outcome of 2026-11-20
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Question:** ResearchHub was excluded because two descriptions of its
  journal disagreed (D-028, D-033). What is the evaluated object, and is the
  workflow now verifiable?
- **Decision:** Row `researchhub_funding_proposals`, `register_only`,
  `author_initiated` (medium), `core_publish_first` (medium),
  `editorial_decision_observed` none, active. The evaluated objects are
  funding proposals posted publicly, not journal articles. Reviews are
  public and signed; any verified expert may submit one; editors select up
  to two per proposal for payment. All public reviews written by people under
  the programme count, not only the paid ones. Evaluations labelled "AI
  Review" appear beside them; they do not qualify a proposal for this row
  and are a candidate for a separate series with
  `evaluation_mode: automated`, once it is established who issues them
  (D-091). Criterion 3 is treated as satisfied: the
  documentation states that the journal now publishes Registered Reports
  only, although an earlier page describing a preprint-first journal is
  still online. Limitation: the object is a proposal rather than a completed
  work; the documentation says both that peer review does not determine
  funding and that reviews give funders the context for deciding which
  proposals to support; the winner is chosen by the funder.
  Outcome of the probe (2026-11-19 and 2026-11-20). `launch_year`,
  `model_since` and `coverage_start_year` are 2025: the foundation
  announced the public launch of the funding mechanism with paid review of
  preregistrations on 2025-04-23. A crowdfunding pilot with proposals open
  to review is described for 2024, but no dated review from the pilot was
  found; the earliest dated review was not established either, so the
  year rests on the announcement. The journal documentation dated
  2026-03-02 still describes an editor's decision on reviewed preprints
  and the documentation dated 2026-08-13 states that the journal publishes
  Registered Reports exclusively; the date of the change is not announced.
  Crossref holds 82,383 records of type report under prefix 10.55277 and
  no record of type peer-review or review relation, so the row has no
  selector and `review_has_doi` is false. "AI Review" was seen on 2 of 10
  proposals opened on 2026-11-19, under one account; the ten are not a
  sample of the programme and the issuer is not established. The terms of
  service effective 2026-04-21 take peer review content out of the CC BY
  licence and restrict automated processing.
- **Supersedes:** D-028 and D-033 for ResearchHub.
- **Evidence:** https://www.researchhub.com/journal;
  https://www.researchhub.com/peer-review;
  https://docs.researchhub.com/researchhub/product-features/peer-reviews
  (2026-11-15);
  https://blog.researchhub.foundation/funding/;
  https://blog.researchhub.foundation/how-to-reform-science-funding/;
  https://docs.researchhub.com/researchhub-foundation/programs-and-initiatives/researchhub-journal-rhj;
  https://www.researchhub.com/tos (2026-11-19).

## D-090: Decisions on the independent review of 2026-11-15

- **Date:** 2026-11-16
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Trigger:** an independent review of the decisions D-079 to D-089
  against the platforms' own pages (report of 2026-11-15). It did not cover
  every cell of the eleven draft rows, the published reports of the
  Episciences journals, or any query to Crossref, DataCite or HAL.
- **Decision:**
  1. Own source (criterion 3): a resource under the operator's control — its
     site, its repository, a group profile it maintains, or an archived copy
     of its site with the snapshot date. A journal article, even one written
     by the project, is not an own source. Archived copies are admitted for
     exclusions and for closed or dormant services.
  2. D-085 takes the three-condition form.
  3. Researchers.One is excluded under criterion 2 (D-081); CoScience is
     `not_verifiable` (D-080); Peerage of Science stays `not_verifiable`
     until snapshot copies are on file (done under D-091, see D-083); the
     reason for LIBRE is rewritten (D-080).
  4. Episciences: "publication of reports not confirmed" replaces "fails
     criterion 2" for the 45 journals; row-specific ruling on axis 2 with
     `provisional: true`; probe conditions as in D-082.
  5. ResearchHub: all public reviews of the programme count, not only the
     paid ones (D-089; narrowed to reviews written by people by D-091).
  6. Organisations are counted as distinct `organisation_id` values; the
     identifier is a register key, not a legal entity.
  7. Five services named by the review are recorded as `pending` for the
     next release: TSL Preprint Club, Discrete Analysis, XSci, llmXive
     (reviewed preprints only) and AiraXiv.
  8. Corrections of fact: the endorsement clause for RIO (D-088); the count
     of Preprint Club review pages (D-084); a DataCite path through a Zenodo
     community is not available to Replication Research under D-077; the
     D-078 Octopus row joins the D-036 set when it is written.
- **Open at the time:** `reviewer_identity_disclosed` for RIO; closed by
  D-091.
- **Consequences:** register 45 → 56 rows and 27 → 38 `organisation_id`
  values, all eleven new rows `register_only`; `excluded_candidates` 20 → 24
  records (15 verified, 3 not verifiable, 6 pending; 4 with
  `comparator: true`); amended by D-091; final numbers in the note to D-091.
- Note of 2026-12-28: reason for the second sentence of item 1. A journal
  article describes the workflow of a service as it was when the article was
  written, while a criterion is tested on the date of verification; an
  article is therefore not accepted as an own source, even when the project
  wrote it.

## D-091: Decisions on the completion audit of 2026-11-16

- **Date:** 2026-11-16
- **Status:** decided; applied 2026-11-20
- decided_by: researcher
- **Trigger:** a second pass of the independent review over the eleven draft
  rows (528 field values), sixteen open questions and the 45 Episciences
  journals outside the row, with saved evidence. Verdicts on the field
  values: 142 confirmed, 3 refuted, 206 not found, 177 project-defined. Of
  the 81 empty values, a value was found for five. Of the sixteen
  questions, one was confirmed, two refuted, twelve not found and one could
  not be checked. For 44 of the 45 journals no published report was found;
  one states that reports are not published; the sample of recent articles
  was incomplete for fourteen journals. No query was made to Crossref,
  DataCite or HAL. "Not found" is not a negative value.
- **Decision:**
  1. RIO: `reviewer_identity_disclosed` is `optional` (the page states "no
     anonymity option" and also allows anonymity for journal-invited
     post-publication reviewers); `launch_year` 2015.
  2. Replication Research: `review_disclosure_timing` `unknown`,
     `reviewer_identity_disclosed` `optional`, the deciding editors named
     (D-080). The "Read reviews" links seen on the journal site on
     2026-11-15 disagree with the constitution and are to be checked on one
     manuscript.
  3. Peerage of Science: criterion 1, `comparator: true`, verified (D-083).
  4. Psicológica: `discipline_scope` `social_sciences`,
     `publish_arrangement` `external_preprint_server`, axis 2 confidence
     medium, years 2022 (D-086). DIGITAL.CSIC module: `curation_arrangement`
     `platform_own`.
  5. ResearchHub: the row requires a review written by a person;
     evaluations labelled "AI Review" are kept apart (D-089).
  6. Years of register-only rows: `coverage_start_year` equals
     `launch_year`. Preprint Club: both 2024 (D-084).
  7. Replication Research and Psicológica are counted at the final article,
     as SciPost is.
  8. Researchers.One: a journal hosted on the platform is added to the
     condition for reassessment (D-081); no new pending record.
  9. A conditional ruling keeps `provisional: true` until its stated check
     is made; extends Q-3; applies to the Episciences row (D-082).
- **Not settled:** `launch_year` was not found for ScreenIT, ResearchHub and
  the Episciences row, so rule 6 cannot be applied to them and the register
  validator will not accept these rows; statuses `active` and `dormant` are
  not confirmed for seven rows; CoScience and LIBRE stay `not_verifiable`;
  for the Episciences row no report was found in five articles each of two
  journals, and for the third the linked HAL records could not be opened.
  Settled on 2026-11-19 and 2026-11-20: `launch_year` is 2020 for
  ScreenIT (D-079), 2025 for ResearchHub (D-089) and 2021 for the
  Episciences row (D-082).
- **Consequences:** `excluded_candidates` 24 records: 16 verified, 2 not
  verifiable, 6 pending; 5 with `comparator: true`. Register unchanged at
  56 rows.
- **Note of 2026-11-22 (state of the register and of the excluded-candidates
  file):** the register holds 56 rows (42 `quantified`, 14
  `register_only`) and 38 `organisation_id` values; `excluded_candidates`
  holds 25 records: 17 verified, 2 not verifiable, 6 pending; 6 with
  `comparator: true`. Iberomyrmex was added by D-086 and EMBO Press moved
  from pending to an exclusion under criterion 1 by D-083. Points 2 and 6
  are superseded for Replication Research (note to D-080) and Preprint
  Club (note to D-084).

## D-092: Cross-row preprint and version pairs are merged through a pair map

- **Date:** 2026-11-22; amended 2026-11-30
- **Status:** decided; code applied 2026-11-22; applied to the counts on
  2026-12-01 (run `run_20261201_01`)
- decided_by: researcher
- **Question:** D-068 recorded 105 pairs of works counted in different rows
  and deferred their merging. Which relations merge two works in the
  deduplicated tables, and how is a pair shown?
- **Options considered:** (a) extend the per-row pairing of D-041, which
  rewrites the canonical identifier on both rows; (b) a separate pair map
  read only by the deduplicated tables and the overlap table; (c) keep the
  limitation of D-068.
- **Decision:** (b). Identifiers and work files of the rows are not
  rewritten. A pair is formed by a `has-preprint`, `is-preprint-of`,
  `is-version-of` or `has-version` relation whose target is a work counted
  in another row. Only groups of exactly two identifiers are merged, and
  only when no row counts both; conflicts and chains are not merged and are
  recorded. A pair is counted once, in the row of its earliest counting
  event. Titles and OpenAlex never create a pair. In
  `cross_platform_overlap.csv` a pair takes one line, keyed by the
  identifier of the asserting record, with the other identifier in the new
  column `paired_work_id`. The rule differs from D-041, which stays in
  force for the rows that declare a `preprint_pair`. The module does not
  read the declared pairs: D-041 rewrites the identifier at normalisation,
  and the map works on the identifiers as normalised.
- **Evidence:** probe `pair_probe_20261122T080811Z` on the files of
  2026-11-05: 105 pairs, 86 with relations of both families, 18 with a
  version relation only and 1 with a preprint relation only; no conflict,
  no chain and no pair inside one row; the asserting record belongs to
  eLife Reviewed Preprints in 104 pairs and to Wellcome Open Research in 1.
  Title comparison of the 19 pairs with one relation family
  (`pair_titles_20261122T083431Z`): 15 titles agree and 4 differ; in all
  four the preprint record points to the eLife work. The 86 pairs with both
  families were not compared by title. `src/common/cross_row_pairs.py`,
  `tests/test_cross_row_pairs.py` (12 unit tests),
  `tests/test_cross_row_pairs_pipeline.py` (6 tests through the whole
  pipeline on synthetic records, 2026-11-30),
  `src/analyse/build_aggregates.py`.
- **Consequences:** at the re-run the all-rows deduplicated series is
  expected to fall by 105 works (82 `author_initiated`, 23
  `community_initiated`); `analysis_manifest.json` reports
  `cross_row_pairs.n_pairs` and `n_conflicts` (expected 105 and 0). The
  column `paired_work_id` enters the data dictionary. The rule has not yet
  run on the stored data. An end-to-end test exists since 2026-11-30: two
  pairs, one conflict and one declared pair of D-041, which the map does
  not pair a second time. The limitation and DQ-019 of D-068 are rewritten after the
  re-run.
- **Note of 2026-12-01 (first run on collected data):** run
  `run_20261201_01` forms 106 pairs and no conflict
  (`analysis_manifest.json`, `cross_row_pairs`): 87 with relations of
  both families, 17 with a version relation only and 2 with a preprint
  relation only; `cross_platform_overlap.csv` has 106 lines with
  `paired_work_id`. The probe above found 105. The additional pair joins
  the rows `jmirx_med` and `peerref` (10.2196/43880 and its preprint
  10.1101/2022.02.07.22270646). It exists because the row `peerref` is
  counted since that run (D-106), and it is counted once, in the row
  `peerref`, in 2022. One pair that the probe found with a version
  relation only carries relations of both families in the run. 104 of
  the 106 pairs include a work of eLife Reviewed Preprints. The
  deduplicated tables merge 106 pairs, not 105; the split by class
  stated above (82 and 23) was not recomputed. The sentence above that
  the rule has not yet run on the stored data is superseded.
- **Note of 2026-12-02 (split by class):** merging the 106 pairs of run
  `run_20261201_01` removes 106 works from the all-rows deduplicated
  series. By the class to which the removed work was attributed, 82 are
  `author_initiated`, 23 `community_initiated` and 1 `mixed`. The split
  of 82 and 23 stated above holds for the 105 pairs of the probe; the
  additional pair is the one of the class `mixed`: its work stays with
  the row `peerref` and leaves the row `jmirx_med`. Two pairs span three
  rows (10.12688/wellcomeopenres.16344 and 10.7554/elife.88088, each
  with a preprint counted by two rows); the rows that count each
  identifier were read in `works_included.csv`. This is a count over
  `cross_platform_overlap.csv` and `config/platforms.csv`, not a
  measured difference between two runs.

## D-093: Search protocol for register candidates

- **Date:** 2026-11-21; amended 2026-11-22, 2026-11-25 and 2026-11-30
- **Status:** decided; applied: the eight sources and the round of links are
  recorded in `docs/search_log.csv` and `docs/candidate_log.csv`; seven
  sources and the round of links were entered by 2026-11-27, the sixth
  source on 2026-11-30
- decided_by: researcher
- **Question:** The register was built from sources read at different times.
  Which sources are read in full, when does the search stop, and where is it
  recorded?
- **Decision:** Eight sources are read in full: Figure 1 of the article that
  defines the model; the Sciety group catalogue; the F1000 publishing
  venues; the PRC Alliance members (28 implementers and 15 supporters); the
  PREreview clubs; the publishers with `peer-review` records in Crossref;
  the journals hosted on Episciences; the ASAPbio ReimagineReview catalogue,
  added as the eighth source on 2026-11-25. Rules: (a) a group or club
  working on another platform is covered by the row of that platform unless
  it publishes its reviews on a venue of its own; a journal with its own
  editorial board on shared infrastructure takes its own row (D-052). (b)
  The search stops when every source has been read in full and one round of
  links from the own pages of the new rows yields no further candidate that
  meets the three criteria. For that round, the new rows are all rows added
  in 1.6.0; the round is part of the stopping rule, not a source, and has a
  line of its own in the search log. The search is recorded in
  `docs/search_log.csv`, one line per source, with counters that add up to
  the number of entries read; the outcome of every entry is kept in
  `docs/candidate_log.csv` (D-102); saved pages are kept outside the
  repository. A publisher whose `peer-review` records are reports of its own
  journals under conventional review is recorded as not a candidate at
  publisher level, with the basis `publisher_journal_reports` (D-102);
  single journals of such a publisher may still qualify. An entry of the
  sixth source is a publisher name of the Crossref facet; a name may stand
  for a hosting platform with several services, and the records of such a
  name are then read service by service. The `peer-review` records of
  PeerRef (10.58505) and Science Colab (10.63204) are harvested as a
  cross-check of the rows `peerref` and `biophysics_colab`, which are
  counted from Sciety.
- **Evidence:** lists read on 2026-11-21: 27 Sciety groups, 14 F1000 venues,
  43 Alliance members, 67 PREreview clubs, 48 Episciences journals; on
  2026-11-23: the 13 series of Figure 1 and the 67 entries of the
  ReimagineReview catalogue; round of links of 2026-11-24: 46 findings.
  Crossref facet of 2026-11-22
  (`crossref_peer_review_publishers_20261122.json`, SHA-256
  `BD2B92312DDAACF793926B33EF52C68F93335DB440E8C11E7E5787F3460DEC1D`): 56
  publisher names and 1,158,329 `peer-review` records; 17 names with
  register rows (441,209 records), PeerJ, excluded (40,808), 3 test
  depositors (21), 8 large publishers with journal reports (658,056) and 27
  further names (18,235). The pages of the 8 large publishers and of the 27
  names were read on 2026-11-23; of the 27, 6 have register rows, 2 are
  excluded, 1 is pending, 17 are not candidates and 1 is not verifiable.
  Outcomes of the 56 names: 23 `register_row`, 3 `excluded`, 1 `pending`, 28
  `not_candidate` and 1 `not_verifiable`. The 61 records of Knowledge
  Futures were read by PubPub community on 2026-11-30: 42 belong to the row
  `the_unjournal`, 4 to the row `rapid_reviews_infectious_diseases` and 2 to
  the row `qualitative_criminology`, which was added to the register on that
  day; 6 belong to two records of excluded candidates added on that day
  (`crimrxiv_reviews`, `bible_of_ai_recommendations`) and 7 to the personal
  page of a researcher. The cross-check selectors of `peerref` and
  `biophysics_colab` were tested against all records under the two prefixes
  on 2026-11-30 (20 and 41 `peer-review` records).
- **Consequences:** the columns of `docs/search_log.csv` enter the data
  dictionary and the machine-readable schema;
  `docs/register_construction.md` names the file. The reading that was open
  on 2026-11-22 is complete: the first source, the matching of the lists
  against the register, the policy pages of the 8 large publishers and the
  27 names; the columns of the log were fixed on 2026-11-25. `data_source`
  of the rows `peerref` and `biophysics_colab` is `both` since 2026-11-30.
  The machine-readable schema is not yet written.
- **Note of 2026-12-01 (PeerRef):** the statement above that the
  rows `peerref` and `biophysics_colab` are counted from Sciety holds
  for `biophysics_colab` only. Under D-106 the `peer-review` records
  under prefix 10.58505 are the primary source of the row `peerref`
  and its Sciety group is the cross-check. `data_source` of both rows
  stays `both`.
- Note of 2026-12-28: three clarifications; no count and no outcome changes.
  (1) Rule (b) is a procedure, not a condition. One round of links is made
  over the own pages of the new rows, and every candidate found by it is
  checked and recorded; the round of 2026-11-24 found candidates, among them
  the row `error`. No second round was made over the rows that the round
  itself added; `docs/limitations.md` names the gap. (2) The round of
  2026-11-24 covered the rows added in 1.6.0, as stated above; the note of
  the line `link_round` in `docs/search_log.csv` now says the same. One
  entry of the round, Landmark Evaluations, was checked on 2026-11-27. (3)
  Three kinds of dates are used. `read_on` in `docs/search_log.csv` is the
  day on which the list of a source was read. The later dates in the date
  line of this entry are the days on which the protocol changed (the eighth
  source was added on 2026-11-25). The dates in the status line are the days
  on which the lines were entered in the logs. For source 6 the list and the
  pages were read on 2026-11-22 and 2026-11-23 and the records of Knowledge
  Futures by community on 2026-11-30.

## D-094: Assessment of the six candidates deferred to this release

- **Date:** 2026-11-23 (ruling of 2026-11-21 to assess them in 1.6.0)
- **Status:** decided; applied 2026-11-23
- decided_by: researcher
- **Question:** D-090, point 7, recorded five services as pending, and
  Knowledge Commons stayed pending as well. What is recorded for each?
- **Decision:**
  - Register rows, all `register_only`:
    Discrete Analysis — `author_initiated`, `core_publish_first` (medium),
    `overlay_journal`, by a row-specific ruling after D-016 and D-082: the
    article is on arXiv before submission, the referees' comments go to the
    authors and are not published, and the journal posts an Editorial
    Introduction with each accepted article; criterion 2 rests on these
    introductions alone. `launch_year` 2016.
    llmXive, reviewed preprints only — `community_initiated` (medium),
    `review_or_curation_service`, `evaluation_mode: automated`, `dormant`:
    the latest entry of the catalogue is dated 2026-07-16 and no closure is
    announced. `launch_year` 2026.
    XSci — `author_initiated`, `approval_threshold` (medium): a public
    certification states the number of reviewers who certified; only a
    review written by a person leads to it; the purchaser of a review
    chooses whether the report is disclosed. `launch_year` 2026,
    provisional on the earliest work seen.
    AiraXiv — `author_initiated`, `core_publish_first`,
    `evaluation_mode: automated`; the terms state that the automated
    review is no publication decision. `launch_year` not established.
  - Knowledge Commons: excluded under criterion 2, `comparator: false`,
    verified. Approval of a deposit by the administrators of a collection
    is admission, not an evaluation output available to readers.
  - TSL Preprint Club: no row and no exclusion record. Its reviews are
    published through PREreview and are covered by that row (D-093,
    rule a); the club fails none of the three criteria.
  - JXPrag (UCL Press): pending, `failed_criterion` empty. The policy
    promises public reviews and decision letters; the two preprints of the
    catalogue showed no report on 2026-11-22. Reassessed when a report
    is visible.
- **Evidence:** the services' own pages as read on 2026-11-21 and
  2026-11-22: `discreteanalysisjournal.com/for-authors` and ten recent
  article pages; `context-lab.com/llmXive` (227 entries, all from arXiv,
  dated 2026-07-01 to 2026-07-16); `xsci.com/policies/peer-review-policy`
  and five certified works, each public before its certification;
  `airaxiv.com/papers/terms-of-use/` and five work pages;
  `support.hcommons.org/what-is-kcworks`;
  `www.tsl.ac.uk/science-communication/preprint-review`;
  `journals.uclpress.co.uk/jxprag/site/how-it-works/`.
- **Consequences:** four rows and four `organisation_id` values are added:
  the register has 60 rows (42 `quantified`, 18 `register_only`) and 42
  organisations. In `config/excluded_candidates.csv` the four records that
  became rows and the record of TSL Preprint Club are removed, Knowledge
  Commons becomes verified and JXPrag is added as pending: 21 records, of
  which 18 verified, 2 not verifiable and 1 pending. The pending set of
  D-090 is closed. Open: the status of llmXive, the launch year of
  AiraXiv, the DOI registrar and the earliest entry of XSci.
- **Note of 2026-11-23 (application; points left open):** applied to the
  register and to the excluded-candidates file on 2026-11-23. The reading of
  the same day settled the open points. AiraXiv states that it debuted at an
  event of ICLR 2025, and the earliest record of its catalogue, 2505.0001, is
  dated 2025-05-07: `launch_year` and `coverage_start_year` are 2025. The
  prefix of XSci, 10.66977, is registered with Crossref; the earliest record
  of its public catalogue is dated 2026-09-21 (10.66977/xsci.2609.0002), and
  an earlier Crossref record of 2026-04-23 has no public full text, so
  `launch_year` stays 2026. For llmXive no announcement of closure was found
  and the row stays `dormant`. The help page of Knowledge Commons is cited as
  `support.hcommons.org/guides/kcworks/what-is-kcworks/`, and JXPrag is
  recorded with its full name, Journal of Experimental Pragmatics.
- **Note of 2026-11-29 (JXPrag read again):** the record `jxprag` stays
  pending. The catalogue of the journal lists two preprints, dated
  2026-11-12 and 2026-11-22. The page of each shows version 1 only and no
  review, decision letter or reply of authors; both carry the heading "Peer
  reviewed" and the sentence "This is an accepted article with a DOI
  pre-assigned that is not yet published", and the page of the earlier
  preprint shows no DOI. Crossref holds one posted-content record of the
  journal (10.14324/jxpragpreprints.328.v1) under the prefix of UCL Press,
  and the selector of the row `ucl_open_environment` does not match it. The
  pages of the journal differ on the identity of reviewers: one says that
  names are published, another that reviewers may stay anonymous. A register
  row was considered and not entered: criterion 2 is not yet observed, as
  for Movement & Sport Sciences (D-082) and Compositionality, which are kept
  as pending candidates.
- Note of 2026-12-28: this entry covers the rows `discrete_analysis` and
  `llmxive_reviewed_preprints`.

## D-095: UCL Open: Environment is a quantified row counted at the preprint

- **Date:** 2026-11-22; row values of 2026-11-23
- **Status:** decided; row entered 2026-11-29 (see the note of 2026-11-28
  below)
- decided_by: researcher
- **Question:** The journal posts every submission as a preprint with a DOI
  and requires open reviews before the editorial decision. Is it a row,
  what is counted, and is a review required?
- **Decision:** One `quantified` row from Crossref under prefix 10.14324:
  `integrated_platform`, `author_initiated` (high),
  `hybrid_public_discussion` (high), `editorial_decision_observed: binary`,
  `review_disclosure_timing: during_review`, `review_has_doi: true`,
  `launch_year` and `coverage_start_year` 2019. The counting event is the
  first public posting of the preprint; a work is the DOI stem without its
  version suffix, under two DOI forms (`10.14324/111.444/NNNNNN.vN` and
  `10.14324/ucloepreprints.N.vN`). Counting requires no review, as for the
  Copernicus row: the series counts entry into open review. Ten works
  whose v1 record is absent are counted at their earliest retrieved record
  and are named in a data-quality row.
- **Rationale:** the journal's policy requires at least two external
  reviews to be openly available before an editorial decision, and
  preprints declined after review stay public. A review requirement would
  empty the series after the move to a new platform: Crossref carries a
  `has-review` relation for 80 of 144 works and for none posted in 2024 to
  2026, although reports are shown on the article pages.
- **Evidence:** stored Crossref records counted on 2026-11-22: 269 preprint
  records (181 and 88 by DOI form), 144 works, 10 without a v1 record;
  `journals.uclpress.co.uk/ucloe/site/how-it-works/` and
  `/site/journal-policies/` as read on 2026-11-21; launch announced on
  2019-01-31, earliest v1 dated 2019-02-19; the journal moved from
  ScienceOpen to its present platform on 2024-02-05.
- **Consequences:** with this row the register has 61 rows (43
  `quantified`, 18 `register_only`) and 43 organisations. A new harvest is
  needed and the statement in the release notes that no harvest was made
  is revised. The row includes preprints that received no review; the
  limitations say so. The note under the event table of
  `config/classification_scheme.md`, which calls the rows added in 1.6.0
  `register_only`, is amended.
- **Note of 2026-11-28 (pages of the journal read again):** the pages of
  the journal state that a submission is posted as a preprint after an
  assessment by an editor ("approved for peer review by the editorial
  board"). This is editorial screening before posting, as in D-088, and
  not an evaluation in the sense of criterion 1; the row and its counting
  event are unchanged, and `model_note` names the screening. Read on that
  day: a preprint of 2024-11-08 with two signed reviews on its page, both
  attached to version 1 and to the first round; a preprint of 2026 with
  reviews of two rounds attached to its versions 1 and 2; an article
  published in 2026 whose page keeps both reviews and links to both
  versions of the preprint; replies of authors to named reviewers inside
  the revised versions of two preprints of 2022, one of them on the
  former platform together with the dated decision of the handling
  editor. A preprint of 2026 declined by the editors stays online with
  its full text, its DOI and the one review it received. On the present
  platform no review on the four pages read carries a DOI of its own,
  and neither of the two preprints of 2024 and later that have a second
  version shows a reply of the authors, on its pages or in its files:
  `review_has_doi` and `public_author_response` are `true` on the
  evidence of the works of 2019 to 2023.
  With this row the register has 74 rows (44 `quantified`, 30
  `register_only`) and 56 organisations; the numbers in the consequences
  above are those of 2026-11-22. The row is entered on 2026-11-29 under
  the label "UCL Open Environment", as the journal writes its name;
  earlier entries of this log write it with a colon.

## D-096: ScienceOpen stays one register-only row; reviews of UCL Open: Environment preprints are outside it

- **Date:** 2026-11-23
- **Status:** decided; documentation only
- decided_by: researcher
- **Question:** ScienceOpen reviews address works hosted elsewhere, works
  under its own prefix and preprints of UCL Open: Environment. One row or
  several, and is it counted?
- **Decision:** The row `scienceopen_reviews` is unchanged (`mixed`,
  `review_or_curation_service`, `register_only`). Reviews whose target is a
  preprint of UCL Open: Environment belong to the process of that journal
  and are outside this row. The row is not quantified in this release: the
  nature of the targets under its own prefix is not established.
- **Evidence:** stored Crossref records counted on 2026-11-22: 911 review
  records, all with a target; 611 targets by version-free DOI, of which 338
  are hosted elsewhere, 190 carry the prefix 10.14293 and 83 the prefix
  10.14324. Of the 83, 80 are works of UCL Open: Environment and three are
  articles of other journals of the same publisher. The row therefore has
  531 targets.
- **Consequences:** the numbers are given in the limitations. Open: what
  the 190 targets under 10.14293 are.

## D-097: Three journals under the SciPost prefix are outside the SciPost row

- **Date:** 2026-11-23
- **Status:** decided; documentation only
- decided_by: researcher
- **Question:** The selector of the row accepts DOIs of the form
  `10.21468/scipost…`. Three journals registered under the same prefix do
  not match it. Are they part of the row?
- **Decision:** Not in this release. Migration Politics (27 works),
  Journal of Robustness Reports (12) and SciPost Reports and Comments (5)
  stay outside the row; the boundary is stated in the row and in the
  limitations. Inclusion is decided when their refereeing procedure has
  been read.
- **Evidence:** Crossref facet by container title for prefix 10.21468,
  2026-11-22 (`crossref_10.21468_containers_20261122.json`); the stored
  file of the row holds 4,138 records of ten DOI families and none of the
  three journals.
- **Consequences:** the series of the row is unchanged.

## D-098: Status `resolved` in the data-quality log

- **Date:** 2026-11-22; definition of 2026-11-23
- **Status:** decided; applied to the log on 2026-11-22; the definition is
  in the data dictionary since 2026-11-23
- decided_by: researcher
- **Question:** The dictionary lists the status `resolved` without defining
  it, and no row carried it. When is it used?
- **Decision:** `resolved` marks a recorded issue whose verification is
  complete: the evidence named in the row shows that the issue does not
  affect any count, or that its cause has been corrected. The row is kept
  and never deleted. DQ-018 is the first row with this status (note of
  2026-11-22 to D-067). The preset rows DQ-021 to DQ-024 carry `observed`.
- **Evidence:** `data/processed/data_quality_log.csv`;
  `data/probes/dq018_check_20261122/dq018-check.json`.
- **Consequences:** one sentence is added to `docs/data_dictionary.md`.

## D-099: Editorial texts among the Copernicus discussion records are counted as observed

- **Date:** 2026-11-23
- **Status:** decided; data-quality row DQ-026 written 2026-11-23
- decided_by: researcher
- **Question:** The row holds posted-content records whose titles suggest
  an editorial text, among them one titled Editorial Note
  (10.5194/osd-6-3055-2009), counted as a work of 2009. Are such records
  excluded?
- **Options considered:** (a) exclude by title; (b) keep them and record
  the number; (c) extend the notice rule of D-076 to posted-content
  records.
- **Decision:** (b). The titles alone do not show whether a public
  discussion took place, and D-076 covers journal-article records only.
  Comments on published papers and replies are manuscripts and stay in the
  count.
- **Evidence:** titles of the 67,827 posted-content records of the row in
  the stored file of run_20261102_01, measured 2026-11-23: 8 records begin
  with Editorial (6) or Preface (2), 81 with Comment and 9 with Reply; none
  begins with Corrigendum, Erratum, Retraction or Withdrawn. Only the
  Editorial Note was checked against the counted works.
- **Consequences:** one preset data-quality row with status `observed`; at
  most 8 works of the row series may be editorial texts. The eight pages
  are to be read.
- **Note of 2026-11-23 (reading of the eight pages):** six of the eight
  records (10.5194/soild-1-429-2014, 10.5194/bg-2016-10, 10.5194/os-2020-121,
  10.5194/gc-2021-13, 10.5194/egusphere-2023-3121, 10.5194/egusphere-2026-987)
  show referee and author comments and a final revised paper. For two
  (10.5194/hessd-1-1-2004, 10.5194/osd-6-3055-2009) a discussion was opened,
  the page shows no comment and the status is closed (peer review stopped);
  the second is a note of the editors on the withdrawal of another paper. All
  eight stay in the count, since a public discussion was opened for each: 2
  works of the row series, not at most 8, are editorial texts without a public
  review. DQ-026 was rewritten accordingly.

## D-100: Evidence required of a candidate under criteria 1 and 2

- **Date:** 2026-11-24
- **Status:** decided; applied to the candidates of the ASAPbio
  ReimagineReview catalogue checked on 2026-11-24
- decided_by: researcher
- **Question:** Which evidence shows that a candidate meets criteria 1
  and 2 when the service is closed, dormant or known only from archived
  copies?
- **Options considered:** (a) accept the description of a catalogue or
  of another third party; (b) require evidence on the candidate's own
  site or in an archived copy of it.
- **Decision:** (b), with four rules.
  1. A work is public before evaluation when it has been published: as a
     preprint, as another open version or as a journal article.
  2. At least one dated result of evaluation must be found on the
     candidate's own site or in an archived copy of it. Results written
     by the operator of the service alone do not suffice.
  3. The procedure must be described on the same site or in an archived
     copy of it.
  4. The year of the last result of evaluation found is recorded as the
     end year of a closed or dormant service. `not_verifiable` is
     recorded only when no dated result was found.
- **Evidence:** observations of the checks of 2026-11-24 kept outside
  the repository; records of `config/excluded_candidates.yaml` with
  `verified_on: "2026-11-24"`.
- **Consequences:** candidates that fail rule 2 or rule 3 are recorded
  in `config/excluded_candidates.yaml` under criterion 2 with
  `not_verifiable`.

## D-101: A result of evaluation is public only when it is read without payment

- **Date:** 2026-11-24
- **Status:** decided; existing rows checked 2026-11-24 (note below)
- decided_by: researcher
- **Question:** Does a result of evaluation that is available by
  subscription meet criterion 2?
- **Options considered:** (a) yes, publication of any kind suffices, as
  for the evaluated work (D-100, rule 1); (b) no, the text must be read
  without payment.
- **Decision:** (b). The public evaluation is the core of the model. For
  a service that opened its evaluations later, the model begins on the
  date of opening.
- **Evidence:** announcement of free access to the recommendations of
  Faculty Opinions dated 2022-05-10
  (https://h1.com/press/faculty-opinions-makes-insights-and-article-recommendations-free-to-access/).
- **Consequences:** whether free registration counts as an obstacle is
  not decided. The existing rows were not checked against this rule.
- **Note of 2026-11-24 (check of the existing rows):** for each of the 66
  rows one result of evaluation was opened without login. A full result
  was read for 61 rows, and no row was found whose results are available
  only against payment. For 5 rows no full result was read: digital_twin
  (the page of the report showed no text), octopus (the publication opened
  was not an evaluation), digital_csic_review_module (scores were shown,
  the text of the review was not read),
  episciences_published_review_reports (the file did not load) and
  the_scientific_review (comments were read, no review report was found).
  For these rows the check failed; restricted access was not shown.
  Second channels: the notes of Preprint Club printed in Nature Reviews
  Immunology are available by subscription, while the reviews on the site
  of the club are open, so the row is kept. For
  qed_science_the_one_percent the selection mark and a one-sentence
  assessment are public and the full analysis requires registration. No
  embargo on reading was found. Earlier states of access were not
  examined.
- **Note of 2026-11-24 (free registration):** free registration is not
  counted as an obstacle to reading. A row is kept when the results of
  evaluation can be read after registration that is free of charge. The
  rule on payment is unchanged. At the date of the note this concerns one
  row, qed_science_the_one_percent, and only its full analysis; the
  selection mark and the short assessment are public. The site promises
  free registration to academics; whether it is free for every reader
  was not established.
- **Note of 2026-11-29 (octopus and the_scientific_review read again):**
  both rows were read without login. On Octopus all 11 publications of the
  type Peer Review were opened: four assess a work of another author and
  their text is open, seven are not evaluations. On The Scientific Review no
  entry is marked as a review; the platform counts a comment with the mark
  Notable as a substantive review, and three such comments, under one work
  of eight, are open. Restricted access was not shown for either row. The
  row the_scientific_review is kept.

## D-102: Entries of a search source that are not services; the candidate log

- **Date:** 2026-11-24; amended 2026-11-25 and 2026-11-30
- **Status:** decided; `docs/candidate_log.csv` holds the eight sources and
  the round of links (381 lines, 2026-11-30) and `docs/search_log.csv`
  holds nine lines; the machine-readable schema is not yet written
- decided_by: researcher
- **Question:** How is an entry of a search source recorded when it is not
  a review or curation service, and where is the outcome of every entry
  kept?
- **Options considered:** (a) enter every such entry in
  `config/excluded_candidates.yaml`; (b) give it the outcome
  `not_candidate` with a stated basis and keep the outcomes of all entries
  in one table.
- **Decision:** (b). An entry that is not a service receives the outcome
  `not_candidate` with one of nine bases. Five were set on 2026-11-24:
  `journal_experiment` (a trial or
  programme of a journal or publisher), `research_study` (a study of peer
  review), `proposal` (a design that was not put into operation), `tool`
  (software or infrastructure that organises no evaluation of its own) and
  `conventional_journal` (a journal with conventional peer review for
  which no public evaluation of works was found). Four were added on
  2026-11-25: `test_records` (records registered for testing; no service
  stands behind them), `supporting_organisation` (a funder, a library or
  an infrastructure organisation that runs no evaluation service),
  `publisher_journal_reports` (a publisher whose `peer-review` records are
  reports of its own journals under conventional review; single journals
  of such a publisher may still qualify, D-093) and `non_review_record` (a
  record of the type `peer-review` that is not an evaluation of a
  submitted work). Only an entry with the
  basis `tool` is also entered in `config/excluded_candidates.yaml`, under
  criterion 2, and only when the source presents it as a review service;
  `outcome_id` then names that record. The outcome of every entry of a
  source is kept in `docs/candidate_log.csv`, one line per entry, with the
  columns `source_id`, `entry`, `entry_url`, `outcome`, `outcome_id`,
  `basis`, `evidence_url`, `checked_on` and `note`. The values of
  `outcome` are `register_row`, `excluded`, `covered_by_row`,
  `not_candidate`, `not_verifiable` and `pending`. The number of lines of
  a source equals the count of that source in `docs/search_log.csv`.
- **Evidence:** the entries of the ASAPbio ReimagineReview catalogue and
  of the round of links from the rows added on and after 2026-11-20, as
  checked on 2026-11-23 and 2026-11-24.
- **Consequences:** the data dictionary, the schema and
  `docs/register_construction.md` are to describe the table;
  `config/classification_scheme.md` lists the bases since 2026-11-30. The records
  jmir_karma_credits, blockchain_for_peer_review, xpeerd and reviewer3
  were entered under the rule on tools.

## D-103: Seven candidates of the candidate log become register rows

- **Date:** 2026-11-27 (rulings of 2026-11-26 and 2026-11-27)
- **Status:** decided; applied 2026-11-27
- decided_by: researcher
- **Question:** Seven entries of `docs/candidate_log.csv` had the outcome
  `pending` after the checks of 2026-11-24. Each showed a dated public
  result of evaluation on its own site or in an archived copy of it. What
  is recorded for each of them in this release?
- **Options considered:** (a) a `register_only` row for every candidate
  that meets the three criteria under D-100 and D-101; (b) keep the seven
  as `pending` until a later release.
- **Decision:** (a). All seven rows are `register_only` with
  `data_source: none`.
  - `bioverlay` — `community_initiated` (high),
    `review_or_curation_service` (high), 2018 to 2019.
    `version_linked_review` is `false`: the pages of the service show
    reviews attached to a preprint without regard to its version.
  - `the_winnower` — `author_initiated` (medium), `core_publish_first`
    (medium), 2014 to 2016. A work was public on the platform before any
    review; the counting rule follows Qeios (first public posting plus at
    least one public review).
  - `grassroots_journals` — `community_initiated` (medium),
    `review_or_curation_service` (low), 2018, provisional: one independent
    review was found.
  - `error` — `mixed` (medium), `review_or_curation_service` (high), from
    2024; `review_has_doi` is `true`.
  - `faculty_opinions` — `community_initiated` (high),
    `review_or_curation_service` (high), 2022 to 2024. The model begins
    when the recommendations became free to read (D-101); the end year is
    that of the last recommendation found (D-100, rule 4).
  - `joss` — `author_initiated` (high), `hybrid_public_discussion`
    (medium), from 2016, counted by `final_article`. Medium: the open
    version of a paper is a file in a code repository, not a preprint with
    an identifier and a date of posting.
  - `wikijournal` — `author_initiated` (high),
    `hybrid_public_discussion` (low), from 2014, counted by
    `final_article`, provisional by a row-specific ruling: authors may
    submit in confidence and the share of such submissions is not
    established.
  The notes of each row state what was read and what was not found.
- **Evidence:** the pages listed in `evidence_url` of the seven rows, as
  read on 2026-11-23 to 2026-11-26. For `wikijournal`, a check of
  2026-11-27 of the 135 works that carry a dated public review: 134 could
  be measured, and for 116 of them the page of the manuscript was older
  than the first review by a day or more and held a substantial text at
  the date of the review. The check shows that a page existed and how
  large it was, not what it said. Its input and results are kept in
  `data/probes/wikijournal_check_20261127/`.
- **Consequences:** the register has 73 rows (42 `quantified`, 31
  `register_only`) and 55 organisations; five rows are provisional. The
  `eligibility_events` text of `the_winnower` matches the D-036 pattern;
  the pinned set of `tests/test_binding_decision_consistent.py` is updated
  deliberately and has six rows. The paid Landmark Evaluations of the
  operator of Faculty Opinions are not part of that row and are recorded
  in `config/excluded_candidates.yaml` as `h1_landmark_evaluations`
  (`candidate_type: subscription_content`, `not_verifiable`): the file
  has 49 records. The seven lines of `docs/candidate_log.csv` have the
  outcome `register_row`, one line is added for the excluded record, and
  the counters of `docs/search_log.csv` follow. Three entries of
  `config/audit_allowlist.yaml` exempt the title of one article of
  WikiJournal of Medicine in the files of the check. The data dictionary
  defines the six recognition signals and lists `evaluation_mode`. Not
  changed in this step: the paragraphs of `README.md` that state the
  counts of the register and the provisional rows.
- **Note of 2026-11-28 (`approval_status_public`):** the definition
  written into the data dictionary was compared with the values of all 73
  rows, and the pages of five services were read again. The signal is a
  public verdict on the work as a whole, from a stated scale or as a
  named mark; a decision of an editor to accept or reject is recorded in
  `editorial_decision_observed` and not here. Two values change:
  `faculty_opinions` becomes `true` (a rating of three grades is shown
  with each recommendation) and `access_microbiology` becomes `false`
  (what is public there is the decision of the editor). The values of
  `rapid_reviews_infectious_diseases` (`true`: each reviewer assigns a
  grade of the Strength of Evidence scale), `mboc_preprint_highlights`
  and `prelights` (`false`: badges that describe attributes of a work,
  and selection without a mark) stay. The page of Access Microbiology on
  the site of its publisher and two pages of recommendations in the
  archive of Faculty Opinions did not open on that day; the description
  of the group on Sciety and the questions and answers of the operator
  were read instead.

## D-104: JOSS is counted from the catalogue of published papers of the journal

- **Date:** 2026-11-28
- **Status:** decided; applied 2026-11-28 (run `run_20261102_01`)
- decided_by: researcher
- **Question:** Under D-103 the row `joss` is counted by `final_article`
  but had `data_source: none`. The journal serves a catalogue of its
  published papers, and Crossref holds a `journal-article` record for each
  paper under ISSN 2475-9066. From which source is the row counted, what
  is a work, which field dates the event, how are retracted papers
  treated, and when is a walk of the catalogue complete?
- **Options considered:** source: (a) the catalogue of the journal, read
  by a new extraction stage; (b) Crossref by ISSN, with the existing
  stage; (c) keep the row `register_only`. Retracted papers: (d) counted
  and reported; (e) not counted. Completeness: (f) a walk to the first
  empty page with the first page read before and after; (g) the stricter
  rule of item 4 below.
- **Decision:** (a), (d) and (g). (a) is chosen because the catalogue is
  the journal's own list of what it has published, and the Crossref record
  of a paper is made after the paper enters the catalogue: the catalogue
  was one record ahead on 2026-11-23 and on 2026-11-28.
  1. Admission follows the pattern of D-077 (b). The source
     `joss_catalogue` is used only through a selector declared on a
     register row that names the catalogue of the service itself. It never
     discovers services and never attributes records to another row.
  2. A work is one record of the catalogue, identified by its DOI. The
     counting event is `final_article`; its date is `published_at` of the
     record, taken as a UTC date.
  3. A paper retracted by the journal after publication stays counted. The
     `state` of every record is kept, and the number of records whose
     state is not `accepted` is reported in the data-quality log at every
     run.
  4. The catalogue is ordered from the newest paper to the oldest and
     states no total. A walk is complete when all of the following hold:
     it ends on two consecutive empty pages; every page before the last
     non-empty one holds 20 records; no record follows an empty page; no
     DOI occurs twice; the first page, read again after the walk, lists
     the same DOIs. Otherwise a new walk is made, up to three in a run;
     after the third the row is blocked. No tolerance applies.
  5. After each walk the number of `journal-article` records of ISSN
     2475-9066 is read from Crossref. The walk fails when the catalogue
     holds fewer records than Crossref, or when the number cannot be read.
     A larger catalogue passes. No Crossref record enters a count of the
     row.
  6. D-076 applies to the row as to every row with a `version_of_record`
     output. The title of a catalogue record is carried into the interim
     file, and a record whose title matches the notice pattern is flagged
     `correction_notice` and not counted. A catalogue record has no
     Crossref type, so the title alone decides. A record without a title
     is counted; the number of such records is written to the run
     manifest.
  7. The header line of the tables that states the time of retrieval reads
     "last selected walk of a counting source" and no longer names
     Crossref and Sciety only.
  8. The catalogue is read within run `run_20261102_01`. The counts of the
     other rows stay tied to the walks on which they were checked
     (precedent: the JMIRx Bio walk of 2026-11-05, D-072).
- **Evidence:** probes of 2026-11-23 and 2026-11-24 (3,810 records in the
  catalogue and 3,809 in Crossref on 2026-11-23; the address without
  `page` did not answer). Walk of 2026-11-28, first attempt, first page
  read again at 12:55:34 UTC: 3,812 records on 191 pages (190 of 20
  records and a last page of 12); Crossref 3,811; no repeated DOI; no
  record outside the selector of the row; first page unchanged. States:
  `accepted` 3,810, `retracted` 2 (`10.21105/joss.01277`,
  `10.21105/joss.01338`). Every record has a date of publication and a
  title; no title matches the notice pattern. To the cutoff of 2026-09-30
  the row has 3,732 works; 80 records are excluded as `future_event`. By
  year, 2016 to 2026: 57, 138, 253, 348, 337, 369, 363, 401, 550, 530, 386
  (2026 is a partial year).
- **Consequences:** the register has 73 rows, 43 `quantified` and 30
  `register_only`. `data_sources` gains the value `joss_catalogue`; the
  pipeline gains the stage `extract_joss_catalogue` after
  `extract_sciety_evaluations`; the interim file of the catalogue holds
  the DOI, the title, the state and the two dates of each record.
  Statements that name two permitted sources are amended. The catalogue
  reflects the journal on 2026-11-28, weeks after the walks of the other
  sources of the run; `docs/limitations.md` states the dates. The tables
  of the run were rebuilt for 73 rows. The rebuild is also the first to
  apply D-076 and the `[Withdrawn]` title rule to the stored tables:
  against the tables committed before it, `scipost` has 23 works fewer,
  `jmirx_med` 4, `f1000research` 2, `wellcome_open_research` 1 (the 30
  notices of D-076) and `qeios_hosted_works` 10; the other 40 rows that
  were in the committed summary are unchanged. The OpenAlex diagnostics of
  the run were walked again on 2026-11-28 for the 32 rows they cover;
  `joss` is not among them. Not decided here: the source and the counting
  rules of `wikijournal`, which stays `register_only` until its own
  decision is recorded.

## D-105: WikiJournal is counted from the list of reviewed works on Wikiversity

- **Date:** 2026-11-29 (rulings of 2026-11-28 and 2026-11-29)
- **Status:** decided; applied 2026-11-29 (run `run_20261102_01`); the row
  stays provisional
- decided_by: researcher
- **Question:** Under D-103 the row `wikijournal` is counted by
  `final_article` but had `data_source: none`. The three journals of the
  row publish on Wikiversity. The discussion page of a reviewed work
  carries the review template, the DOI of a work is stated in its
  Wikidata item, and the publisher deposits `journal-article` records at
  Crossref under prefix 10.15347. From which sources is the row counted,
  what is a work, which field dates the event, and when is the list of
  works complete?
- **Options considered:** (a) the list of pages on Wikiversity that carry
  the review template, each work dated by the date of publication of its
  Wikidata item (P577); (b) the same list, dated by the citation line of
  the displayed page; (c) the Crossref records under prefix 10.15347,
  without the list; (d) the same list, with the DOI taken from the
  Wikidata item (P356) and the date from the Crossref record of that DOI;
  (e) keep the row `register_only`.
- **Decision:** (d). The list is what the row defines: works that carry a
  public review. (c) counts something else: Crossref holds 120 records
  under the prefix against 108 listed works, among them second DOIs of
  listed works, translations and editorials, and a record does not show
  whether a review is public. (b) reads the value of (a) through the code
  of a template of the site. (d) is preferred to (a) because `issued` is
  the field that dates the `final_article` rows counted from Crossref,
  and because in the one work whose year differs between the two sources
  the DOI assigned by the journal agrees with Crossref (Rabeprazole:
  `10.15347/wjm/2022.006`, `issued` 2022, Wikidata 2018-11-29). (e) had
  one reason of substance, that the date of publication was not
  established for every work; the probe of 2026-11-28 removed it.
  1. Admission follows the pattern of D-077 (b) and D-104. The source
     `wikiversity` is used only through a selector declared on a register
     row that names the list of the service itself. Wikidata is read only
     for the items named by the pages of that list; nothing is searched
     or selected there. Crossref records are read under the prefix of the
     row and only date the listed works; a record that no listed work
     names enters no count.
  2. A work is a page of the list in WikiJournal of Medicine, WikiJournal
     of Science or WikiJournal of Humanities. Pages of WikiJournal
     Preprints and of the WikiJournal User Group are excluded by name. A
     page under any other name stops the collection.
  3. The DOI of a work is the value of P356 of the item named by its
     page. When the item states several DOIs, the Crossref record with
     the more precise date is taken, then the earlier one (the order of
     D-073).
  4. The counting event is `final_article`; its date is `issued` of the
     Crossref record, with the precision of the record. A date that
     states a year only is an interval, as for every row.
  5. A work without an item, without a DOI, without a Crossref record or
     without a date, and a work that shares its DOI with another work,
     stays in the interim file with a named state, is not counted and is
     reported in the data-quality log. It does not stop the collection.
  6. A collection is complete when all of the following hold: the list
     ends on a response without continuation; the first page, read again
     after the list, names the same pages; no page occurs twice; the item
     and the statements are read for every work; the number of Crossref
     records equals the total stated by Crossref; no DOI occurs twice
     among the records. Otherwise a new collection is made, up to three
     in a run; after the third the row is blocked. No tolerance applies.
  7. D-076 applies to the row as to every row with a `version_of_record`
     output.
  8. The list is read within run `run_20261102_01`; the counts of the
     other rows stay tied to the walks on which they were checked (D-104,
     item 8).
  9. The row stays provisional under the ruling recorded in D-103,
     confirmed on 2026-11-29: an author may submit in confidence, and the
     share of such submissions is not established. The collection
     establishes which works were published and when, not that share.
     While the flag stands, the row publishes its own series and its
     works stay outside the tables by class, by configuration and for
     all rows.
- **Evidence:** probe of 2026-11-28 on the 108 listed works: every work
  has an item, a DOI and a Crossref record; the year of Wikidata and of
  Crossref differs in one work; of 43 works whose page states a date of
  acceptance to the day, the Wikidata date of publication equals it in
  34, is one day later in 5 and differs by up to 31 days in 4. Collection
  of 2026-11-29 within the run, first attempt: the list was complete at
  10:20:00 UTC with 138 pages, 108 works and 30 excluded pages; the first
  page was unchanged; Crossref returned 120 records of 120 stated, 10 of
  them named by no listed work; all 108 works are matched; the date is to
  the day in 29 works and a year in 79; two works state two DOIs and are
  dated 2019-11-27 (`10.15347/wjh/2019.004`) and 2022-04-13
  (`10.15347/wjm/2021.005`). No title matches the notice pattern. To the
  cutoff of 2026-09-30 the row has 107 works; one is excluded as
  `future_event` (`10.15347/wjs/2026.003`, 2026-11-18). By year, 2014 to
  2026: 12, 4, 1, 7, 9, 19, 15, 11, 8, 9, 9, 1, 2 (2026 is a partial
  year).
- **Consequences:** the register has 74 rows, 45 `quantified` and 29
  `register_only`, and 56 organisations. `data_sources` gains the value
  `wikiversity`; the pipeline gains the stage
  `extract_wikiversity_reviewed` after `extract_joss_catalogue`; the
  interim file of the row holds one line per listed work. The tables of
  the run were rebuilt on 2026-11-29: the series of the row, its lines of
  `register_summary` and `evidence_features_by_platform` and the coverage
  matrix changed; the tables by class, by configuration and for all rows
  kept their values, because the row is provisional. The OpenAlex
  diagnostics were run again and wrote no line for the row.
  `docs/limitations.md` states the dates on which the catalogue of JOSS
  and the list of WikiJournal were read and what the date of a
  WikiJournal work means; `docs/data_dictionary.md` describes the interim
  files of both rows, which the step of D-104 had left out. Three entries
  of `config/audit_allowlist.yaml` exempt the title of one article of
  WikiJournal of Medicine in the test fixtures. Not changed in this step:
  the paragraph of `README.md` that states the counts of the register.

## D-106: PeerRef is counted from its Crossref peer-review records

- **Date:** 2026-12-01
- **Status:** decided; applied 2026-12-01 (run `run_20261201_01`)
- decided_by: researcher
- **Question:** The row `peerref` is `quantified`, but its Sciety group is
  absent from the docmaps index (D-058), so the row carried
  `source_not_covering` and no value in every run. The service registers
  its referee reports with Crossref under prefix 10.58505; since
  2026-11-30 these records were harvested as a cross-check (D-093). From
  which source is the row counted?
- **Options considered:** (a) keep the Sciety group as the primary source
  and the Crossref records as a cross-check: the row stays without a
  value until Sciety enables the group; (b) count the row from the
  Crossref records and keep the Sciety group as the cross-check, as for
  The Unjournal, MetaROR and Review Commons (D-063 to D-065).
- **Decision:** (b).
  1. A work of the row is the target of the `is-review-of` relation of a
     `peer-review` record under prefix 10.58505, when the target lies
     outside that prefix. A work is counted once, at its earliest such
     record.
  2. The counting event is `earliest_qualifying_evaluation`; its date is
     `issued` of the record.
  3. The Sciety group stays in the selector with the role `cross_check`.
     It confirms nothing while the docmaps index does not carry the group.
  4. The series is a lower bound and the row keeps `data_status:
     partial_coverage`: whether the service registered every report with
     Crossref was not checked against its website.
  5. `data_source` (`both`), `register_status`, the years of coverage and
     the status `dormant` of D-024 are unchanged.
- **Evidence:** collection of 2026-12-01: the scope of the prefix is
  complete with 20 `peer-review` records, issued in 2022 and 2023, with
  11 distinct targets; the member deposits nothing else under the prefix.
  The row has 11 works: 3 in 2022 and 8 in 2023; the years 2024 to 2026
  are observed zeros. The OpenAlex diagnostics of the run found all 11
  works, with the same years. D-065 records roughly 35 works on the page
  of the Sciety group against 9 docmaps of the Early Evidence Base; the
  count of this row is below the first figure, which the row reports as
  partial coverage and does not explain.
- **Consequences:** in `config/platforms.yaml` the Crossref selector of
  the row has the role `primary` and the Sciety selector the role
  `cross_check`; `review_to_object_relation` is `crossref_is_review_of`,
  `review_has_doi` is true, `doi_prefix` is 10.58505 and
  `counting_event_date_field` is `issued`. Every `quantified` row of the
  register, 45 of 45, carries a value in run `run_20261201_01`, and no
  row of that run is `source_not_covering`. The tests of D-058 that named
  the row use the row `prelights` with a group absent from the fixture
  index. D-058, D-092, D-093 and Q-5 carry notes of this date. `README.md` and
  `docs/limitations.md` are brought in line with the texts of this
  release.

## D-107: Field `machine_readable_source` of the excluded candidates

- **Date:** 2026-12-02
- **Status:** decided; applied 2026-12-02
- decided_by: researcher
- **Question:** The field carried `unknown` for 24 of the 51 records of
  `config/excluded_candidates.yaml`, and no entry of this log said what
  its values mean. What do the values mean, and which value does each of
  these records take?
- **Options considered:** (a) define `unknown` as "not checked" and leave
  the 24 records; (b) check the 24 records against Crossref and Sciety.
- **Decision:** (b). The field states where records of the evaluations of
  the candidate were found: `crossref`, `sciety`, `both`, `none` (none
  found by the checks made) or `unknown` (not established). Records of
  the works of a candidate do not count. The value `both` is new.
- **Evidence:** requests of 2026-12-02, kept outside the repository.
  1. Crossref members were searched by the name of each of the 24
     candidates and of its operator (30 requests); for a member found,
     its number of records of the type `peer-review` was read.
  2. Twelve further requests looked at seven candidates by member, by
     prefix or by journal.
  3. The page of groups of Sciety listed 27 groups. None of the 24
     candidates is among them; `gigabyte`, `gigascience` and `peerj` are.
  4. For these three journals the records of the journal by type and the
     `peer-review` records of the member were read: the member of
     `peerj` holds 40,808 such records, the member that publishes
     `gigabyte` holds none, and the journal of `gigascience` has none.
  5. For the two members found for `research_square`, `in_review`,
     `irrid` and `jmir_karma_credits` the records by type and the records
     with the relation `is-review-of` were read: 162,715 and 87,361
     records, none of them with the relation and none of the type
     `peer-review`.
  6. For the 13 candidates for which no member was found, records of the
     type `peer-review` and records with the relation `is-review-of`
     were searched by a publisher name that resembles the name of the
     candidate (26 requests). None was found; one search returned
     records of another publisher, matched on a common word.
- **Consequences:** 22 of the 24 records take `none`, `nri_journal_club`
  takes `crossref` and `h1_landmark_evaluations` keeps `unknown`;
  `peerj` changes from `sciety` to `both` and `gigabyte` from `crossref`
  to `sciety`. The file now holds 44 `none`, 3 `crossref`, 2 `sciety`,
  1 `both` and 1 `unknown`. No record is added or removed and no outcome
  changes; the file was frozen on 2026-11-29 and only this field is
  edited. The values are defined in `docs/data_dictionary.md` and listed
  in `datapackage.json`. Limits of the check:
  1. A member was searched by name; a member under another name is not
     ruled out: the member of `protocols_io` was found by its prefix
     only. The search by publisher name is approximate as well.
  2. An evaluation registered under another type than `peer-review` and
     without the relation `is-review-of` is not told apart from a work
     by these requests.
  3. `nri_journal_club` takes `crossref` on one record, a note registered
     as an article of the journal; such notes are not told apart from
     other articles by their metadata.
  4. `movement_sport_sciences` takes `none` although the journal itself
     was not found in Crossref; no article was published on its platform
     on 2026-11-19, and the operator of the platform holds no
     `peer-review` record.
  5. For `gigascience` the records of the publisher were not requested.
  6. For a group of Sciety its presence was established, not the number
     of its evaluations.
  7. `h1_landmark_evaluations`: the member holds 247,177 records of the
     type `dataset`, which are the open recommendations of the register
     row `faculty_opinions`; whether any of them is a Landmark evaluation
     was not established.
- Note of 2026-12-28: the date of the freeze is corrected. Two records
  (`crimrxiv_reviews`, `bible_of_ai_recommendations`) were added to the
  file on 2026-11-30 (D-093); the statement above that no record is added
  or removed applies from that date, not from 2026-11-29.

## D-108: Workflow configuration is recorded as two features; `prc_configuration` is withdrawn

- **Date:** 2026-12-27
- **Status:** decided; applied 2026-12-27 (note below)
- decided_by: researcher
- **Question:** Axis 2 assigned each row one of four configurations
  (`core_publish_first`, `approval_threshold`, `hybrid_public_discussion`,
  `review_or_curation_service`). The categories combine two things, whether
  the service publishes the work and what review produces for it, and rows
  had to be settled by row-specific rulings (D-016, D-069, D-070, D-082). Is
  the axis kept?
- **Options considered:** (a) keep the four configurations and add
  categories; (b) keep them and add observed fields beside them, as in
  D-069; (c) withdraw the concept of a configuration and record two features
  per row.
- **Decision:** (c), following the concept of classification of 24 December
  2026. Feature 1, `publishes_work` (`true`, `false`): does the service
  publish the work. Feature 2, `evaluation_outcome`:
  `binary_mechanistic_rule`, `binary_editorial_decision`, `ratings`,
  `narrative`, `none`; `unknown` where the pages of the service do not
  settle it, and the row is then provisional. A cell is named by its two
  values and carries no label. `evaluation_mode` (D-079) is unchanged; rows
  with automated evaluation belong to no cell. The six recognition signals
  are unchanged. The column `prc_configuration` is removed from the register
  in the next release.
- **Evidence:** concept of classification, draft of 24 December 2026 (it
  replaces the draft of 23 December; the draft names feature 2
  `review_outcome`), kept outside the repository;
  `docs/axis2_reading_log.csv`; `config/platforms.yaml`.
- **Consequences:** D-016, D-070 and the ruling of D-082 on axis 2 lose
  their object; what they record about the services stays valid.
  `configuration_confidence` and `configuration_note` keep their names; from
  the next release they state the confidence in, and the note on, the two
  features of the row. To be applied before the release:
  1. `prc_configuration` and its vocabulary are removed from
     `config/platforms.yaml` and `config/platforms.csv`, and from the
     columns, the required fields and the table of README in
     `src/common/register.py`.
  2. The data dictionary keeps the entry of `prc_configuration` with the
     note that the field is withdrawn from the next release (D-108).
  3. The other places that use the field (`datapackage.json`, the
     definitions of axis 2 in `config/classification_scheme.md` and in
     README, research question 3 of the analysis plan, the tables by
     configuration and Figure 6, `binding_publication_decision`, the tests)
     are settled in a dated note to this entry.
- Note of 2026-12-27: applied. `prc_configuration` and its vocabulary are
  removed from the register and from the CSV; the README table shows
  `publishes_work`, `evaluation_outcome` and `configuration_confidence`.
  The data dictionary keeps the entries of `prc_configuration` and of the
  derived `binding_publication_decision` as withdrawn (D-108). The two
  tables by configuration and Figure 6 are removed; Figures 7 and 8 keep
  their numbers. The definitions of axis 2 in `config/classification_scheme.md`
  and in the README, the introduction of the README, research question 3 of
  the analysis plan and the mentions in `docs/limitations.md` are reworded to
  the two features. The rule on conditional rulings (D-091) is restated in
  the confidence section of `config/classification_scheme.md`.

## D-109: `publishes_work` is decided by a DOI of the service for the work

- **Date:** 2026-12-27
- **Status:** decided; the notes of the register applied 2026-12-27
- decided_by: researcher
- **Question:** Under D-108 `publishes_work` asks whether the service
  presents the work as its own publication. Services that evaluate a work
  deposited elsewhere and also give it a page of their own were left as an
  open point of the concept. What decides the value for them?
- **Options considered:** (a) the service is the place of first public
  posting; (b) the service hosts the full text; (c) the service assigns the
  work a DOI of its own.
- **Decision:** (c). `publishes_work` is `true` when the service registers a
  DOI of its own for the work in the workflow that the row describes. A DOI
  of a review, an assessment or a recommendation is not a DOI of the work. A
  later, optional publication of the work in a journal of the same
  organisation is a separate venue and does not change the value of the row.
  Where the full text is hosted, and where the work was first posted, do not
  decide the value. For a service that registers no DOIs the test of the
  concept applies: a page of its own on which the service presents the work
  as its publication. Applied to:
  1. `metaror`: `true`. Prior deposit on an external server is required; the
     work then has a page at MetaROR, "Published at MetaROR", with a
     versioned DOI `10.70744/MetaROR.<id>.<version>` and a link to the
     original deposit. The statement of D-070 that MetaROR does not host the
     work is superseded.
  2. `elife_reviewed_preprints`: `true` (DOI under 10.7554), unchanged.
  3. `pci_recommendations`: `false`, unchanged. The DOI `10.24072/pci.*`
     belongs to the recommendation; the preprint keeps the DOI of its
     server. Publication in Peer Community Journal is optional.
  4. `biophysics_colab`: `false`, unchanged. A Curated Preprint stays on its
     preprint server. Publication as a Research Article in the journal
     Biophysics Colab is optional.
- **Evidence:** `metaror__20261224__03.pdf` (header of the page, DOI
  10.70744/MetaROR.533.2), kept outside the repository;
  https://metaror.org/guidelines-authors/; https://peercommunityin.org/faq/;
  https://biophysicscolab.org/submit/ (read 2026-12-27);
  `docs/axis2_reading_log.csv`.
- **Consequences:** `configuration_note` of `metaror` is rewritten. No value
  of `publishes_work` changes on this date. The rows read before 27 December
  2026 have not been checked again against the test. As in D-070, I
  collaborate with one of the founders of MetaROR; the note on the conflict
  of interest stands.
- Note of 2026-12-27: the test is stated more softly. `publishes_work` may
  be confirmed in either of two ways: by a statement on the own pages of the
  service that it publishes the work, or by a DOI of the service registered
  for the work. Where the two disagree, the DOI has priority. The
  applications listed above are unchanged.

## D-110: Peeriodicals: closure

- **Date:** 2026-12-27
- **Status:** decided; applied 2026-12-27
- decided_by: researcher
- **Question:** The register holds `peeriodicals` with `status = active`
  and no `coverage_end_year`. The pages served at the addresses of the
  service on 2026-12-25 are a section "Reading lists" of PubPeer; they
  state that Peeriodicals has closed, that its 137 lists are kept as a
  static archive and that lists can be neither edited nor created. Which
  status and which end year does the row take?
- **Options considered:** (a) `status = closed`, `coverage_end_year =
  2026`, the year in which the closure notice appeared; (a2) the same
  with `coverage_end_year = 2025`, the year of the last update shown; (b) `status = dormant`, because the notice
  says that lists cannot be created "yet"; (c) leave `active` until the
  operator states a date.
- **Decision:** (a). `status: closed`, `coverage_end_year:
  2026`; `configuration_confidence: medium`. The axis values stay: `publishes_work = false`,
  `evaluation_outcome = binary_editorial_decision`, `evaluation_mode =
  human`; they describe the service while it ran.
- **Evidence:** files of the evidence folder, row `peeriodicals`.
  1. Home page and the address `/about`, saved 2026-12-25 (files 01 and
     02, identical text): closure notice; archive copies of 2026-12-26.
  2. About page in an archived copy of 2023-12-03 (file 04): editors
     select existing papers and preprints, may accept or reject, and a
     justified decision is published; "except publication itself".
  3. Three archived publication pages of 2021-02-14, 2021-03-11 and
     2023-06-01 (files 05, 07, 06): a selected paper with the published
     commentary of an editor; no accept or reject label and no solicited
     review on these pages.
  4. Archived copies of the home page: the copies of 2025-08-19,
     2025-09-11, 2026-01-13 and 2026-04-07 (files 11, 10, 09, 08) show
     the service running, with no notice; the most recent update of a
     peeriodical shown in all four is 19 August 2025. The first page
     with the notice is the one saved on 2026-12-25.
- **Consequences:** one row changes in `config/platforms.csv` and
  `config/platforms.yaml`; counts by status in the documentation change
  by one (`active` minus one, `closed` plus one). The closure is dated
  to an interval, 7 April to 25 December 2026, not to a day: the
  operator states no date. No peeriodical shows an update after
  19 August 2025. The
  practice seen in the three pages is selection with commentary; the
  accept or reject decision is taken from the rules, which
  is why `configuration_confidence` goes from `high` to `medium`.

## D-111: Cobot: closure

- **Date:** 2026-12-27
- **Status:** decided; applied 2026-12-27
- decided_by: researcher
- **Question:** The register holds `cobot` with `status = dormant`
  (D-052): no new article since 2025 and no continuation found. On
  2026-12-27 every page of the venue site carries a banner stating that
  the site is no longer accepting submissions and pointing to a journal.
  Which status and which end year does the row take?
- **Options considered:** (a) `status = closed`, `coverage_end_year`
  left empty with the statement "closure date not stated" in
  `model_note`, as for `molecular_psychology` (D-071); (b) `status =
  closed` with `coverage_end_year = 2025`, the year of the last issued
  article; (c) leave `dormant`.
- **Decision:** (a). `status: closed`; `coverage_end_year` stays empty;
  `model_note` gains the statement required for a closed row without an
  end year. The axis values and the confidence stay.
- **Evidence:** files of the evidence folder, row `cobot`.
  1. Rules page https://collaborative-robot.org/about, saved 2026-12-27
     (file `cobot__20261227__03.pdf`, p. 1): banner "no longer accepting
     submissions. To submit to this journal, please click here."; the
     target of the link is not in the saved file and no date is given.
  2. Register, `model_note` of the row (D-052): last new submission
     2024-11-18, last issued 2025-04-10.
- **Consequences:** one row changes in `config/platforms.csv` and
  `config/platforms.yaml`; counts by status in the documentation change
  by one (`dormant` minus one, `closed` plus one). `coverage_start_year`
  and `coverage_end_year` are unchanged, so the series stays open to the
  cutoff under the D-024 convention. The journal the banner points to
  was not identified; whether it continues the venue is not established.

## D-112: DIGITAL.CSIC review module: publishes_work

- **Date:** 2026-12-27
- **Status:** decided; applied 2026-12-27
- decided_by: researcher
- **Question:** The register holds `digital_csic_review_module` with
  `publishes_work = true`, on the ground that a work is public in the
  repository before it is reviewed. The one reviewed work read so far
  was a journal article with a DOI of its publisher. Does the module
  review works that the repository publishes, or copies of works
  published elsewhere?
- **Options considered:** (a) `publishes_work = false`,
  `configuration_confidence = medium`; (b) keep `true` with `medium`
  and describe the composition in the note; (c) split the row.
- **Decision:** (a). `publishes_work: false`; the confidence stays
  `medium`; `evaluation_outcome = ratings` and `evaluation_mode = human`
  stay.
- **Evidence:** the row covers the reviews of works outside journals,
  2016 to 2018 (14 reviews of 7 works in the harvest of November 2026).
  1. Collection lists of the review module, saved from the browser on
     2026-12-27 (pages for 2016 and 2018): 13 reviews of 7 works, dated
     2016-04-06 to 2018-04-17. One review of the 14 was not located.
  2. Title search in Crossref on 2026-12-27
     (`digital_csic_crossref_20261227.csv`): four works have a record
     with the same title: 10.3354/meps08314 (journal article, 2009),
     10.1155/2011/976396 (journal article, 2011), 10.1063/1.3703167
     (proceedings article, 2012), 10.3145/epi.2016.ene.03 (journal
     article, 2016).
  3. The work reviewed in file 03 of the row is a journal article of
     2013 with the DOI 10.1111/mec.12481; the title search did not
     return it.
  4. "Buoyancy of Atlantic bluefin tuna Thunnus thynnus eggs ..." is a
     contribution to Aquaculture Europe 2014; no DOI was found; the
     repository page (10261/313735) has no archived copy and was not
     saved.
  5. "Algoritmos en bioinformatica estructural" (10261/21892; archived
     copy of 2023-06-07, file 08): course text with the DOI
     10.20350/digitalcsic/8544 of the repository, issue date
     2018-02-22, three reviews.
- **Consequences:** one row changes in `config/platforms.csv` and
  `config/platforms.yaml` and moves to the other column of the 2x3
  table; the platform table of the README changes in one line. Six of
  the seven works were published elsewhere before review; one is a
  publication of the repository, which is why the confidence is not
  raised. The site answered scripted requests with a bot check on
  2026-12-27, so items were read from browser copies, archived copies
  and Crossref.

## D-113: Access Microbiology: end of the preprint workflow

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** The register holds `access_microbiology` as an active
  row with `publishes_work = true` and `evaluation_outcome =
  binary_editorial_decision`. The journal page saved on 2026-12-25
  carries the notice that the journal no longer posts preprints of
  submitted manuscripts. Which values and which status does the row
  take in the next release?
- **Options considered:** (a) keep the values and `status = active`,
  record the end of the configuration in `configuration_note`, and
  close the row in the release after it; (b) `status = closed` with
  `coverage_end_year = 2026` now; (c) change `publishes_work` to
  `false`.
- **Decision:** (a). No value changes; `configuration_note` states that
  the configuration describes June 2022 to 18 December 2026. The row is
  to be set to `closed` in the release after the next.
- **Evidence:** section "Discontinuing the preprint workflow" of the
  journal page
  (https://www.microbiologyresearch.org/content/journal/acmi?page=about-journal),
  saved on 2026-12-28 as file 04 of the row.
  1. "no preprint will be posted from Friday 18 December 2026"; new and
     revised submissions that pass the technical checks on or after
     that date are not preprinted.
  2. Preprints posted between June 2022 and December 2026 stay in the
     preprint archive.
  3. The peer review history of articles published from January 2027 is
     made available upon publication as an accompanying file; for
     manuscripts rejected or withdrawn after the change it is no longer
     uploaded.
  4. The description of the platform on its Sciety group page (file 01)
     still gives the earlier procedure; the example read (file 03) is a
     version posted on 2026-11-02.
- **Consequences:** one row changes its note in `config/platforms.csv`
  and `config/platforms.yaml`; the 2x3 table and the platform table of
  the README do not change. Option (c) was rejected because the values
  describe the period covered by the data. Open for the release after the next:
  `status = closed`, `coverage_end_year`, and whether the journal after
  the change enters the register as a separate row.

## D-114: `verified_on` is updated when the content of a row changes

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** The pages of the services were read again between
  2026-12-24 and 2026-12-28 for `publishes_work`, `evaluation_outcome`
  and `evaluation_mode`. `verified_on` of every row still carries a date
  of October or November 2026. Which rows take a new date?
- **Options considered:** (a) every row read in December; (b) only the
  rows whose content was changed after the reading; (c) no row.
- **Decision:** (b). `verified_on` is the date at which the
  classification of the row was last checked as a whole
  (`docs/limitations.md`, section Classification). The December reading
  checked three features, not the whole row, so a new date on a row that
  was only confirmed would overstate the check. A row whose status, value
  or note was changed takes the date of that change.
- **Evidence:** the reading log (`docs/axis2_reading_log.csv`, kept
  outside the repository) holds the date of reading of every feature in
  `read_on`.
- **Consequences:** five rows change `verified_on` in
  `config/platforms.csv` and `config/platforms.yaml`: `peeriodicals`
  (D-110), `cobot` (D-111) and `digital_csic_review_module` (D-112) to
  2026-12-27; `access_microbiology` (D-113) and `ucl_open_environment`
  (correction of `model_note`) to 2026-12-28. The rule applies to later
  changes. A sentence on the dates of the December reading is to be
  added to `docs/limitations.md` with the texts of the next release.
- **Note, 2026-12-29:** the reading log is published in the repository
  (D-123); the saved copies of the pages are not distributed. The row
  `jnos` takes `verified_on` 2026-12-29 with the note correction of the
  same day.

## D-115: Grassroots Journals: evaluation_outcome

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** The register holds `grassroots_journals` with
  `evaluation_outcome = none`, on the ground that the journal takes no
  decision on acceptance. The rules of the journal describe graded
  assessments. Which value does the row take?
- **Options considered:** (a) `ratings`; (b) keep `none`, because one
  graded review was observed and the synthesis of the editors was not.
- **Decision:** (a). `evaluation_outcome: ratings`;
  `publishes_work = false` and `evaluation_mode = human` stay;
  `configuration_confidence` stays `low` and the row stays provisional.
- **Evidence:** read on 2026-12-28.
  1. Information for authors, reviewers and editors of the demonstration
     journal (archived copy of 2023-06-02, file 03 of the row): "The
     studies are graded on five factors", three mandatory and two used
     where applicable, on scales of 1 to 100.
  2. The one independent review (2018-05-24; file 04 of the row, the
     page at the earlier blog address, printed on 2026-12-28) gives
     grades on three factors: 80, 90 and 90; two are marked as not
     relevant.
  3. No decision on acceptance is described or observed; no synthesis by
     the editors was found.
- **Consequences:** one row changes in `config/platforms.csv` and
  `config/platforms.yaml` and moves to another row of the 2x3 table;
  the platform table of the README changes in one line; `verified_on`
  becomes 2026-12-28 (D-114). The value rests on the rules and on one
  review, which the note of the row states.

## D-116: QED Science, The 1%: evaluation_outcome

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** The register holds `qed_science_the_one_percent` with
  `evaluation_outcome = narrative`, on the ground of a one-sentence
  assessment readable without login. Is that sentence an assessment by
  the service, and which value does the row take?
- **Options considered:** (a) `ratings`, for the score and the selection
  by score; (b) keep `narrative`, on the ground of the summary of claims
  shown by the service.
- **Decision:** (a). `evaluation_outcome: ratings`;
  `publishes_work = false` and `evaluation_mode = automated` stay.
- **Evidence:** pages of the service printed without login on
  2026-12-28 (files 01 and 04 of the row), the launch announcement of
  2026-06-24 (file 02) and the white paper of 2026-06-18 (file 03).
  1. The sentence in quotation marks under an entry of the catalogue is
     signed with names of authors of the preprint; it is a statement of
     the authors.
  2. The text written by the service that is readable without login
     ("QED claims analysis") summarises the claims of the preprint; it
     states no judgement.
  3. The result of the evaluation is the QED Score, described by the
     service as a quality metric of originality and validity, and the
     selection of the top preprints by that score. The page of an entry
     offers the score through a button.
- **Consequences:** one row changes in `config/platforms.csv` and
  `config/platforms.yaml`; `model_note` is corrected; the platform table
  of the README changes in one line; `verified_on` becomes 2026-12-28
  (D-114). The row has automated evaluation and belongs to no cell of
  the 2x3 table, so the table does not change.

## D-117: ScienceOpen reviews and ResearchHub proposals: evaluation_outcome

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** The register holds `scienceopen_reviews` and
  `researchhub_funding_proposals` with `evaluation_outcome = none`.
  Reviews on both services carry scores. Which value do the rows take?
- **Options considered:** (a) `ratings` for both rows; (b) keep `none`,
  because neither service takes a decision on the work.
- **Decision:** (a). `evaluation_outcome: ratings` in both rows; the
  other features stay. The ground is the same as in D-115: scores
  without a decision are `ratings` in the vocabulary of D-108.
- **Evidence:** files of the two rows read on 2026-12-28.
  1. ScienceOpen: every review requires an assessment on four points
     with five stars (importance, validity, completeness,
     comprehensibility), stated by the co-founder in 2014; a review
     page shows an average rating and the four rating fields. No
     decision on the article is taken.
  2. ResearchHub: the documentation asks the reviewer for an overall
     score and scores on three criteria; the page of a proposal shows
     a score computed from assessed reviews (3.0 from one review on the
     example). The documentation states that reviews do not decide
     funding and give funders context.
- **Consequences:** two rows change in `config/platforms.csv` and
  `config/platforms.yaml`; the platform table of the README changes in
  two lines; `verified_on` becomes 2026-12-28 (D-114). Both rows have
  human evaluation, so two cells of the 2x3 table change: one row
  moves from false/none to false/ratings and one from true/none to
  true/ratings.

## D-118: Six rows entered on 2026-11-23 and 2026-11-30: record of inclusion

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28 (record only, no value changes)
- decided_by: researcher
- **Question:** Five rows entered in the register on 2026-11-23
  (`cadernos_de_linguistica`, `orvium`, `hydrosphere`, `jnos`,
  `journal_of_the_academy_of_public_health`) and one entered on
  2026-11-30 (`qualitative_criminology`) carry a medium or low confidence
  and have no entry of their own in this log. What is recorded for them?
- **Options considered:** (a) one entry that records the inclusion and
  the features of the six rows as they stand; (b) one entry per row.
- **Decision:** (a). Each row meets the three criteria under D-100 and
  D-101 and is `register_only`. The two features are those of D-108, as
  read against the pages of the services on 2026-12-24 to 2026-12-28.
  - `cadernos_de_linguistica`: `author_initiated` (high);
    `publishes_work: true`, `binary_editorial_decision` (medium); from
    2020. The preprint is public before review; signed reviews and
    replies are published with an accepted article.
  - `orvium`: `author_initiated` (medium); `publishes_work: true`,
    `evaluation_outcome: unknown` (low); from 2020; provisional. Public
    reviews were found in five communities, but the row covers all
    communities of the catalogue, each with its own rules, and no
    platform-wide rule was found for what follows the review or for a
    declined work. Hence `unknown` and provisional, although reviews
    are public.
  - `hydrosphere`: `author_initiated` (high); `publishes_work: true`,
    `binary_mechanistic_rule` (medium); from 2024. Two Commended
    statuses lead to the version of record. Medium: the editors conclude
    the stage and decide alone on manuscripts not revised.
  - `jnos`: `author_initiated` (high); `publishes_work: true`,
    `binary_editorial_decision` (medium); from 2022. Medium: the pages
    read name a stage of editorial decisions; who takes the decision
    was not confirmed by a quotation, and no rule was found for a
    preprint after a negative decision.
  - `journal_of_the_academy_of_public_health`: `author_initiated`
    (high); `publishes_work: true`, `evaluation_outcome: none` (medium);
    from 2025; provisional by the row-specific ruling of 2026-11-23,
    because reviews before posting cannot be ruled out for part of the
    works.
  - `qualitative_criminology`: `author_initiated` (high);
    `publishes_work: true`, `binary_editorial_decision` (medium); 2021
    to 2022, closed. The row covers one arrangement of the journal:
    preprints on CrimRxiv, reviews published there during
    consideration, a decision of the journal. Medium: the arrangement
    is read from archived copies. Of the records of Knowledge Futures
    read on 2026-11-30, two belong to this row; other reviews on
    CrimRxiv are the excluded record `crimrxiv_reviews` (D-093).
- **Evidence:** the pages listed in `evidence_url` of the six rows and
  the saved copies read on 2026-12-24 to 2026-12-28; the notes of each
  row state what was read and what was not found.
- **Consequences:** no field of the register changes. The requirement
  that an assignment with medium or low confidence has an entry in this
  log is met for the six rows.

## D-119: PREreview and AiraXiv: evaluation_outcome

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** The register holds `prereview` with
  `evaluation_outcome = none` and `airaxiv` with `narrative`. An
  independent check of the register against the saved files found public
  scores in both services. Which value do the rows take?
- **Options considered:** (a) `ratings` for both rows; (b) keep `none`
  for `prereview`, because the share of reviews with graded answers is
  not known, and `narrative` for `airaxiv`.
- **Decision:** (a). `evaluation_outcome: ratings` in both rows; the
  other features stay. The ground is the same as in D-115 and D-117:
  scores without a decision are `ratings`, and the most formal outcome
  of a service is recorded. An unknown share of one format is not a
  criterion of the definitions and lowers the confidence only.
- **Evidence:** files of the two rows, read on 2026-12-28.
  1. PREreview: a published Structured PREreview shows fixed graded
     answers to set questions, among them one on the methods and one
     on whether the preprint is ready for the attention of an editor
     (files `prereview__20261228__90.pdf` and
     `prereview__20261228__91.pdf`); the service calls the answers
     ratings (file `prereview__20261226__06.pdf`, p. 3). No decision or
     status follows.
  2. AiraXiv: the review tab of a paper shows scores by dimension and
     an overall score out of ten (file `airaxiv__20261228__90.pdf`,
     p. 2 and 3). The pages saved earlier stopped before the scores.
     The terms of use state that the outputs are not publication
     decisions.
- **Consequences:** two rows change in `config/platforms.csv` and
  `config/platforms.yaml`; the platform table of the README changes in
  two lines; `verified_on` of `prereview` becomes 2026-12-28 (D-114).
  `prereview` has human evaluation: one row moves from false/none to
  false/ratings in the 2x3 table. `airaxiv` has automated evaluation
  and belongs to no cell.
- Note of 2026-12-28: the rule that the most formal outcome is recorded
  is stated in D-122. The saved file of `airaxiv` holds the overall
  score and the heading of the scores by dimension, not their values;
  the note of the row says so. The clause of the note of `prereview`
  that the prompts with ratings belong to one format only is withdrawn:
  the announcement of 2023 speaks of questions at the end of every
  review workflow.

## D-120: Biophysics Colab and LSE Foundation: evaluation_outcome

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** An independent check of the register against the saved
  files disagreed with `evaluation_outcome` of `biophysics_colab`
  (`ratings`), `life_science_editors_foundation` (`none`) and
  `journal_of_the_academy_of_public_health` (`none`). Which values do
  the rows take?
- **Options considered:** (a) change the first two rows and keep the
  third; (b) keep all three; (c) change all three.
- **Decision:** (a).
  1. `biophysics_colab`: `binary_editorial_decision`, confidence
     `medium`. The curators endorse a finalised preprint as a Curated
     Preprint or do not. Reviewers assign no grade and no page of the
     service states a scale; `ratings` rested on a label of the Sciety
     descriptor and requires that no status follows. Medium, because
     a preprint that is not endorsed carries no public mark.
  2. `life_science_editors_foundation`: `narrative`, as in the row
     `life_science_editors`. Both Sciety pages describe the assessment
     in the same words; it is given in the name of the service, is its
     only output and judges the study as a whole in text.
  3. `journal_of_the_academy_of_public_health` keeps `none`. The row
     covers the track of manuscripts with a member of the Academy
     among the authors. On the other track editors decide on
     publication before the work appears; that is review before
     publication and lies outside the row. The row stays provisional.
- **Evidence:** files of the three rows.
  1. `biophysics_colab__20261226__06.pdf`, p. 2: finalised preprints
     that meet the criteria are endorsed as a Curated Preprint;
     `biophysics_colab__20261225__02.pdf`, p. 2: reviewers do not pass
     judgement on the significance of a study.
  2. `life_science_editors_foundation__20261225__01.pdf`, p. 1: the
     assessment includes, in the view of the service, the background,
     the main question, the advance and the significance; p. 2: the
     descriptor names no decision.
  3. `journal_of_the_academy_of_public_health__20261226__02.pdf`,
     p. 1: editors seek the guidance of reviewers on publishing
     decisions for manuscripts of authors who are not members.
- **Consequences:** two rows change in `config/platforms.csv` and
  `config/platforms.yaml`, three notes change; the platform table of
  the README changes in two lines; `verified_on` of the two changed
  rows becomes 2026-12-28 (D-114). In the 2x3 table one row moves from
  false/ratings to false/decision and one from false/none to
  false/narrative.
- Note of 2026-12-28: `editorial_decision_observed` of
  `biophysics_colab` becomes `binary`, as in the other rows with
  `binary_editorial_decision`; the decision is to endorse or not, and
  no rejection is published. The words "is its only output" on
  `life_science_editors_foundation` are withdrawn: no file states
  them. The rule on tracks in item 3 is stated in D-122.

## D-121: Materials Open Research: closure

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** The register holds `materials_open_research` with
  `status = dormant` (D-052). The venue site carries a banner stating
  that the venue has closed for submissions. Which status does the row
  take?
- **Options considered:** (a) `status = closed`, `coverage_end_year`
  left empty, as for `cobot` (D-111); (b) leave `dormant`.
- **Decision:** (a). `status: closed`; `coverage_end_year` stays empty;
  `model_note` gains the statement required for a closed row without
  an end year. The axis values and the confidence stay.
- **Evidence:** file `materials_open_research__20261225__05.pdf`, p. 1:
  banner that the venue has now closed for submissions; no successor
  and no date are given. Register, `model_note` of the row (D-052):
  last new submission and last issued 2024-06-03.
- **Consequences:** one row changes in `config/platforms.csv` and
  `config/platforms.yaml`; counts by status change by one (`dormant`
  minus one, `closed` plus one); the series stays open to the cutoff
  under the D-024 convention. No rule defines `dormant`; the rule is
  left to the next release.

## D-122: Services with several formats or tracks: evaluation_outcome

- **Date:** 2026-12-28
- **Status:** decided; applied 2026-12-28
- decided_by: researcher
- **Question:** D-119 records the most formal outcome of a service
  with three review formats, and D-120 limits a row to one of two
  tracks of a journal. An independent check found that neither rule
  is stated in the classification scheme or in the dictionary. Which
  rule holds?
- **Options considered:** (a) state the rule in the scheme; (b) record
  the outcome of the most frequent format; (c) split such services
  into one row per format or track.
- **Decision:** (a), in two parts.
  1. Where a service runs several formats or tracks within the
     workflow that the row describes, `evaluation_outcome` records the
     most formal outcome among them, in the order
     `binary_editorial_decision` or `binary_mechanistic_rule`,
     `ratings`, `narrative`, `none`. The note names the format or
     track that carries the value. The share of a format is not a
     criterion; where it is unknown, the confidence is lowered.
  2. A track on which the work is evaluated before it is public fails
     criterion 1 and lies outside the row.
  Option (b) needs shares that the pages of the services do not give.
  Option (c) is left open for a later release.
- **Evidence:** entries D-119 (`prereview`) and D-120, item 3
  (`journal_of_the_academy_of_public_health`); report of the
  independent check of 2026-12-28, kept outside the repository.
- **Consequences:** one paragraph is added to
  `config/classification_scheme.md`. No value changes. The rule was
  applied to the two rows named above only; the other rows were not
  read again under it, and that pass is left to the next release.

## D-123: The reading log is published in the repository; the saved copies are not distributed

- **Date:** 2026-12-29
- **Status:** decided; applied 2026-12-29
- decided_by: researcher
- **Question:** The reading log of the December check
  (`docs/axis2_reading_log.csv`) is kept outside the repository; the
  repository ships no ground for the values it records. Should the log
  be published?
- **Options considered:** (a) publish the log in the repository, the
  saved copies stay outside; (b) publish log and copies; (c) keep both
  outside.
- **Decision:** (a). The log joins the repository as a table of
  `datapackage.json` next to `search-log` and `candidate-log`; rows are
  appended and earlier rows are kept, so `value` is the value at the
  time of reading. The saved copies of the pages hold third-party
  content and are not distributed; `file` and `sha256` of a line
  identify a copy so that a copy can be verified. The column `quote`
  holds verbatim text of third parties, which the project does not
  word: the audit rules R1, R2 and R4 are not applied to that one
  column of that one file, implemented as a declared, tested scope rule
  of `tools/audit_text.py`; every other column and every other file
  stay under all rules, and the R1 hit of a note is reworded. Option
  (b) would need the permission of the page owners; option (c) leaves
  the ground unpublished.
- **Evidence:** the reading log; item 8 of the addendum to the facts
  sheet of 2026-12-29 and the ruling of the same day.
- **Consequences:** `docs/axis2_reading_log.csv` is tracked;
  `datapackage.json` gains the resource `reading-log`;
  `docs/data_dictionary.md` gains section 2.5; `docs/limitations.md`
  gains the paragraph on the log; `docs/release_notes.md` and the
  README say that the log is in the repository; the audit gains the
  scope rule and its tests. The note of `jnos` is corrected on the same
  day (see D-114).
