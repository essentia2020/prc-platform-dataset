# Decision log — PRC Platform Dataset 1.5.0

Numbered record of every design, classification and process decision. 
Each entry states the date, the question, the options considered, the 
decision, the evidence URL(s) and who decided. Every entry, D-001 through 
D-078 and Q-1 through Q-5, carries decided_by: researcher. D-027 through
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
D-076 records the 2026-11-05 approval in principle of notice identification,
with implementation deferred to the next minor release.
D-077 and D-078 record the decisions of 2026-11-14 on DataCite as a
source through row-declared repository selectors and on the Octopus
counting rule; Octopus stays `register_only` until the extraction is
implemented.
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

## D-076: Notice identification approved in principle; implementation deferred

- **Date:** 2026-11-05
- **Status:** approved in principle, implementation deferred to the next minor release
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
- **Status:** partly resolved; PeerRef open, not for this release
- decided_by: researcher
- **Question:** MetaROR, Review Commons, PeerRef and The Unjournal list evaluations on their Sciety group pages and own sites, but are absent from the docmaps index. Which admissible source, if any, would carry them, and under what register entry?
- **Decision so far:** none in 1.4.0. The rows stay `quantified` / `source_not_covering`; group cells exclude and name them (D-061).   Update 2026-10-31: Crossref selectors are available for MetaROR and The
  Unjournal (D-058 follow-up, D-063); Review Commons and PeerRef depend on
  sciety/sciety#4254.
- Update 2026-10-31: Crossref selectors adopted for The Unjournal (D-063), MetaROR (D-064) and Review Commons (D-065), all applied at the next extraction. PeerRef remains source_not_covering and depends on sciety/sciety#4254; a direct request to the service follows if Sciety declines.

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
