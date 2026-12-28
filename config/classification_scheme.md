# Classification scheme — PRC Platform Dataset 1.6.1

This document defines the inclusion criteria, the two classification axes,
the register-row conventions and the controlled vocabularies used in
`config/platforms.yaml`. It is the decision rule book; `docs/decisions.md`
records how each rule was applied to individual platforms.

## Definition of the PRC model

The dataset follows the definition of the Publish–Review–Curate (PRC) model
given by Corker, Waltman and Coates (2024): research works are first made
public (publish), then evaluated in the open (review), and finally curated
through recommendations, assessments or approval statuses (curate), with the
three functions decoupled from one another and from any single journal.
Platforms enter the register when their documented workflow follows this
sequence, irrespective of whether they call themselves journals, servers,
services or communities.

## Inclusion criteria (numbered)

A candidate enters the register only if it satisfies all three criteria.
`failed_criterion` in `config/excluded_candidates.yaml` refers to these
numbers.

1. **Publish-first sequence.** The research work is publicly available
   (posted or published) before the evaluation begins, independently of any
   later publication decision; the evaluation does not gate the work's first
   public appearance (D-075). The test is the public availability of the
   work when reviewing starts, not the moment at which the review results
   are disclosed: a service that reviews a public preprint and discloses the
   reports only later (at transfer, at acceptance or never) satisfies the
   criterion, while a service that reviews a confidential manuscript and
   posts it only after a decision does not. Conventional pre-publication
   peer review fails this criterion and is recorded as a comparator
   (`comparator: true`), never as a register row.
   An editor's check of a submission before it is posted without peer
   review is screening, not evaluation in the sense of this criterion, even
   when the editor may decline the submission (D-088). The ruling is made
   per service and recorded in the row's `configuration_note`; the scheme
   does not yet define the boundary by the content of the check.
2. **Public evaluation or curation output.** The platform or service
   produces review reports, recommendations, assessments, approval
   statuses or curation statements that are publicly accessible and
   attributable to the platform or service. An output qualifies when
   three conditions hold together: it is public, it is evaluative in
   content, and it is tied to the service's process (D-085). Evidence of
   the third condition is a distinct record type for reviews or
   assessments, a structure or template set by the service, requirements
   on reviewers or their invitation or approval by the service,
   identifiers of the output, or an assessment or status issued by the
   service on the work. Openness to any registered user is no obstacle.
   A service's description of its comment section as peer review is not
   sufficient. The output need not be produced for every work, and it
   need not be written by people: an output produced by software
   satisfies the criterion and is recorded with
   `evaluation_mode: automated` (D-079).
3. **Verifiable workflow.** The publish–review–curate arrangement is
   documented in the service's own source at the verification date and
   can be classified on both axes below, possibly with
   `provisional: true`. A service's own source is a resource under the
   operator's control: its website, its repository, a group profile it
   maintains, or an archived copy of its website with the snapshot date.
   A journal article is not an own source, even when written by the
   project. Archived copies are admitted only for exclusions and for
   closed or dormant services (D-090).

Availability of records in a source admitted for counting (Crossref, Sciety, the JOSS catalogue, Wikiversity) is **not** an inclusion criterion.
It determines `register_status` (`quantified` / `register_only`), not
membership in the register.

A candidate that cannot be assessed is recorded in
`config/excluded_candidates.yaml` with `verification_status:
not_verifiable` and the criterion that could not be confirmed; one not
yet assessed is `pending` with an empty `failed_criterion`.
`comparator: true` is used only with `failed_criterion: 1`.

Evidence required of a candidate under criteria 1 and 2 (D-100), and what
makes a result of evaluation public (D-101):

- A work is public before evaluation when it has been published: as a
  preprint, as another open version or as a journal article.
- At least one dated result of evaluation must be found on the candidate's
  own site or in an archived copy of it. Results written by the operator
  of the service alone do not suffice.
- The procedure must be described on the same site or in an archived copy
  of it.
- A candidate that fails the second or the third of these rules is
  recorded in `config/excluded_candidates.yaml` under criterion 2 with
  `not_verifiable`; that status is recorded only when no dated result was
  found. The year of the last result of evaluation found is recorded as
  the end year of a closed or dormant service.
- A result of evaluation is public only when its text is read without
  payment. Registration that is free of charge is not an obstacle to
  reading. For a service that opened its evaluations later, the model
  begins on the date of opening.

An entry of a search source that is not a review or curation service is
not entered in that file. It receives the outcome `not_candidate` in
`docs/candidate_log.csv` with one of nine bases (D-102):

| Basis | Meaning |
|---|---|
| `journal_experiment` | a trial or programme of a journal or publisher |
| `research_study` | a study of peer review |
| `proposal` | a design that was not put into operation |
| `tool` | software or infrastructure that organises no evaluation of its own |
| `conventional_journal` | a journal with conventional peer review for which no public evaluation of works was found |
| `test_records` | records registered for testing; no service stands behind them |
| `supporting_organisation` | a funder, a library or an infrastructure organisation that runs no evaluation service |
| `publisher_journal_reports` | a publisher whose `peer-review` records are reports of its own journals under conventional review; single journals of such a publisher may still qualify |
| `non_review_record` | a record of the type `peer-review` that is not an evaluation of a submitted work |

Only an entry with the basis `tool` is also entered in
`config/excluded_candidates.yaml`, under criterion 2, and only when the
source presents it as a review service.

## Axis 1 — who initiates the evaluation (`initiation_class`)

| Code | Class | Definition | Operational test |
|---|---|---|---|
| `author_initiated` | Author-initiated evaluation | The authors submit the work (or a preprint) to the platform and thereby request evaluation; the platform organises reviewing (invited or volunteered reviewers) only for submitted works. | Submission or posting on the platform is the only route by which a work enters evaluation; spontaneous or platform-invited reviewers of submitted works do **not** change the class. |
| `community_initiated` | Community-initiated evaluation | Reviewers, curators or the service itself select already-public works hosted elsewhere for evaluation; author consent is not a prerequisite (though authors may be notified). | The platform describes selecting or identifying works; there is no author submission route, or submission is incidental. |
| `mixed` | Mixed | Two entry routes for **works** coexist and both produce a non-trivial share of evaluations: authors can request evaluation of their work, and the community or service also selects works that were not requested. | Both an author request route and a documented selection or curator-identification route for works hosted elsewhere. Reserved for genuine dual-entry services; never a residual category. |

Decision rules applied in this release:

- Reviewer recruitment (invited, volunteered, crowd, automated invitation)
  never changes the class; only the entry route of the **work** matters.
- Authors' ability to suggest or exclude reviewers, to opt out, or to
  withdraw is a variation of author submission.
- A documented "request a review" button on a service that otherwise selects
  works is a second entry route; the class is `mixed` only if the request
  route is documented as producing evaluations, otherwise it is noted and the
  class stays `community_initiated` with a confidence below `high`.
- Transfer of a preprint from a server by the authors (for example a
  bioRxiv-to-platform transfer) is author submission.

## Axis 2 — two workflow features (`publishes_work`, `evaluation_outcome`)

The concept of a workflow configuration is withdrawn (D-108). The second axis
is recorded as two features of the row, which are independent of axis 1 and
are always reported separately, never merged into one label:

| Field | Values | Definition |
|---|---|---|
| `publishes_work` | `true`, `false` | whether the service publishes the work in the workflow that the row describes. The value may be confirmed in either of two ways: by a statement on the own pages of the service that it publishes the work, or by a DOI of the service registered for the work; where the two disagree, the DOI has priority (D-109, note of 2026-12-27). A DOI of a review, an assessment or a recommendation is not a DOI of the work. A later, optional publication of the work in a journal of the same organisation is a separate venue and does not change the value |
| `evaluation_outcome` | `binary_mechanistic_rule`, `binary_editorial_decision`, `ratings`, `narrative`, `none`, `unknown` | what the evaluation produces for the work. `binary_mechanistic_rule`: a public status of the work follows from the reviewers' statuses by a stated rule, without a decision by an editor. `binary_editorial_decision`: an editor or recommender decides to accept or reject the work, or to recommend it or not. `ratings`: reviewers or editors rate the work on a scale that the service states, and the ratings are public; no status or decision follows from them. `narrative`: the service publishes an assessment of the work as a whole in text, without a scale; the assessment is separate from the individual review reports. `none`: the service publishes review reports, comments or highlights only; it issues no assessment of the work as a whole. `unknown`: the outcome cannot be determined from the pages of the service; the row is provisional |

`configuration_confidence` and `configuration_note` keep their names and state
the confidence in, and the grounds for, the two features of the row.
`evaluation_mode` (D-079) is unchanged; rows with automated evaluation belong
to no cell of the axis.

Where a service runs several formats or tracks within the workflow that the
row describes, `evaluation_outcome` records the most formal outcome among
them, in the order `binary_editorial_decision` or `binary_mechanistic_rule`,
`ratings`, `narrative`, `none`; the note names the format or track that
carries the value. A track on which the work is evaluated before it is
public fails criterion 1 and lies outside the row (D-122).

Decision rules applied in this release:

- SciPost counts final articles. Copernicus counts discussion preprints
  entering public discussion for hand-verified journals; rejected discussion
  preprints are not categorically invisible in that series.

## Register rows describe items

A register row describes one **item**, defined by one organisation, one
counting event and one extraction selector. One organisation may own several
rows (for example two Qeios rows, linked by `organisation_id = qeios`) when
different counting events are observed. Series are comparable over time
within a row, never between rows, and rows of one organisation are never
summed.
Organisations are counted as distinct `organisation_id` values; the
identifier is a register key and does not assert a legal entity (D-090).

Each row declares its event map:

| Field | Meaning |
|---|---|
| `launch_year` | Year the platform (or the relevant service) started operating. |
| `model_since` | Year from which the classified model applies; `null` while unresolved, including a run-derived start under D-017. |
| `model_note` | Documented workflow or venue changes and decisions; site-renaming history is recorded here. |
| `coverage_start_year` | First eligible observation year; may be unset only with an explicit run-derived policy, never interpreted as zero. |
| `coverage_end_year` | Last year of the series; `null` for an open series ending at `analysis_cutoff_date`. |
| `data_source` | `crossref` / `sciety` / `both` / `joss_catalogue` (D-104) / `wikiversity` (D-105) / `none`. |
| `eligibility_events` | Event(s) a work must have, dated on or before the cutoff and present in the completed retrieval, to be included. |
| `counting_event` | `first_public_posting` / `earliest_qualifying_evaluation` / `final_article`. |
| `counting_event_date_field` | Source date field(s), in priority order, used for the counting event. |
| `extraction_selector` | Crossref owner prefix and/or journal ISSN, record types and DOI patterns and/or Sciety group slug used by `src/extract/`; for the rows `joss` and `wikijournal`, the keys `joss_catalogue` (D-104) and `wikiversity` (D-105). An `issn` selector is used where the Crossref `prefix` filter (current owner) does not isolate the row; it always comes with a `doi_regex`. |
| `register_status` | `quantified` (reproducible selector and qualifying records) / `register_only` (eligible, but no adequate machine-readable selector). |

Initial mandatory event rules:

| Register row type | Eligibility event(s) | Counting event |
|---|---|---|
| Hosted publish-first work | Public posting and any additional row-specific condition | First public posting |
| Qeios hosted works | First public posting plus at least one qualifying review | First public posting |
| VeriXiv | First preprint posting plus at least one qualifying public review | First preprint posting |
| The Scientific Review | First public posting plus at least one qualifying review (the platform's "substantive review"; comments with restricted visibility do not count) | First public posting |
| Research Ideas and Outcomes, article types without mandatory review | Publication in the journal plus at least one public review after publication | First public posting |
| ResearchHub funding proposals | First public posting of the proposal plus at least one public review written by a human reviewer under the review programme; evaluations labelled "AI Review" do not qualify (D-091) | First public posting |
| Replication Research; Psicológica | Published article that underwent the journal's public review workflow | Final article (D-091) |
| Gates Open Research | v1 publication in the series ending 2024 | v1 publication |
| External review service, including Qeios external works | Qualifying public evaluation of an already-public target | Earliest qualifying evaluation |
| Sciety review or curation service | Qualifying docmap evaluation output | Earliest qualifying evaluation output |
| SciPost | Published work that underwent the public-refereeing workflow | Final article `issued` date |
| Copernicus interactive review | Entry into public discussion for a hand-verified journal | Discussion-preprint posting |
| MedEd Publish | Eligible version-1 or base posting | First posting / base-record `issued` date |

The rows added in 1.6.0 are `register_only`, except three that are
counted: `ucl_open_environment` (D-095), `joss` (D-104) and `wikijournal`
(D-105). The event rules of the register-only rows are
stated so that the requirement of a qualifying evaluation is derived
from `eligibility_events` (D-036) once a selector is declared.
For a register-only row `coverage_start_year` equals `launch_year`
(D-091); where the service states no launch year, the year of its
earliest dated output is used, and for a journal that adopted the model
later, the year from which the model applies.

Two rows may draw on one repository when their records can be told
apart: `psicologica` counts manuscripts of the journal, and
`digital_csic_review_module` counts only reviews invited by authors of
works outside the journal (D-086, after the two Qeios rows of D-001).
The records are told apart by the collection of the reviewed work.

## Evidence fields (per row)

| Field | Values | Meaning |
|---|---|---|
| `prc_role` | `integrated_platform` / `review_service` / `curation_service` / `overlay_journal` | Functional role of the row's organisation. |
| `publish_arrangement`, `review_arrangement`, `curation_arrangement` | `platform_own` / `external_preprint_server` / `partner_journal` / `none` / `unknown` | Who performs each PRC function for the works in this row. |
| `output_types` | subset of `reviewed_preprint`, `version_of_record`, `recommendation`, `review_report`, `approval_status`, `assessment_statement`, `highlight` | Public outputs produced by the row. |
| `public_review_reports` | `true` / `false` / `unknown` | Full review texts are public. |
| `approval_status_public` | `true` / `false` / `unknown` | A per-work approval or recommendation status is public. |
| `summary_assessment` | `true` / `false` / `unknown` | An editorial summary statement (assessment, recommendation text) is public. |
| `reviewer_identity_disclosed` | `always` / `optional` / `never` / `unknown` | Whether reviewer names are published. |
| `version_linked_review` | `true` / `false` / `unknown` | Reviews are tied to a specific version of the work. |
| `review_to_object_relation` | `crossref_is_review_of` / `sciety_docmap` / `both` / `none` / `unknown` | Machine-readable link from evaluation to work. |
| `public_author_response` | `true` / `false` / `unknown` | Authors' responses are published alongside reviews. |
| `review_has_doi` | `true` / `false` / `unknown` | Evaluation outputs receive DOIs. |
| `editorial_decision_observed` | `binary` / `none` / `unknown` | Whether the service's own pages document an accept/reject or recommend/reject decision by editors or recommenders. Observed, not derived (D-069; D-108). |
| `review_disclosure_timing` | `during_review` / `with_acceptance` / `none` / `unknown` | When reports become public: before or independently of any decision, only with an accepted version, or never. Observed (D-069). |
| `evaluation_mode` | `human` / `automated` | Whether the row's evaluation outputs are written by people or produced by software. Automated rows are reported separately and belong to no class or all-rows group (D-079). |
| `data_status` | `machine_readable` / `not_machine_readable` / `defunct` / `partial_coverage` | Reason behind `register_status`; required when `register_only`. |
| `status` | `active` / `dormant` / `closed` | Operating status at `verified_on`. |
| `evidence_url`, `verified_on` | URLs; ISO date | Platform-website evidence and access date. |

`unknown` is permitted wherever the platform's documentation is silent;
values are never inferred from third-party descriptions. Recognition fields
use a single column each; `_policy` / `_observed` pairs are introduced only
if both concepts are collected and approved by an explicit user ruling.

## Confidence levels

`classification_confidence` and `configuration_confidence` take `high`,
`medium` or `low`:

- `high` — the platform's own documentation states the entry route (axis 1)
  or the two workflow features (axis 2) unambiguously.
- `medium` — the documentation supports the class but leaves one material
  element implicit (for example the share of each entry route, or whether a
  formal step is optional); the note column states the gap.
- `low` — the documentation is contradictory or silent on a defining
  element; the class is a best reading and is listed as an open question.

Every `medium` or `low` assignment has a reason in `classification_note` or
`configuration_note` and an entry in `docs/decisions.md`. An approved
assignment retains that confidence without remaining provisional. A ruling
made conditionally keeps `provisional: true` until its stated check is made
(D-091).

## Controlled vocabularies

The vocabularies above are declared once more, machine-readably, in the
`register_meta` block of `config/platforms.yaml`; `src/common/register.py`
rejects any row whose values fall outside them. `discipline_scope` uses
`life_sciences`, `physical_sciences`, `social_sciences`, `metaresearch`,
`multidisciplinary` (extendable only through `register_meta`). `country_of_operator` is free
text (the country of the operating legal entity).
`evaluation_mode` uses `human` and `automated`.

## Reference

Corker, K. S., Waltman, L., & Coates, J. (2024). Understanding the
Publish-Review-Curate (PRC) Model of Scholarly Communication. MetaArXiv.
https://doi.org/10.31222/osf.io/h7swt
