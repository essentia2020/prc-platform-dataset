# Limitations — PRC Platform Dataset 1.7.0

## Source coverage

Notices deposited as `journal-article` (corrections, corrigenda, errata,
retraction notices, expressions of concern) are identified by title and
record type and excluded from the work count (D-076). On the works counted
in run_20261201_01 the rule selects 30 notices: SciPost 23, JMIRx Med 4,
F1000Research 2 and Wellcome Open Research 1 (DQ-021 through DQ-024);
`register_summary.csv` reports the number per row in
`n_correction_notice_works`. The rule is a heuristic. It rests on the
title-by-title inspection of 51 candidates (30 notices and 21 ordinary
research works) and applies only to the 28 counted rows with a journal
output: to `journal-article` records of the 26 rows counted from Crossref
(two of them also from Sciety) and, by title alone, to the records of
`joss` and `wikijournal` (D-104, D-105). The restriction to these rows
avoids the observed Copernicus false positive. The rule was written when
there were 25 such rows; the three added since have no notice. A notice
whose title follows none of the listed forms stays
counted. Crossref update metadata could not replace the rule: the stored
walks do not hold `update-to`, and a diagnostic query of 2026-11-21 found
25 of the 30 notices registered as updates (none of the four JMIRx Med
notices, nor the Wellcome Open Research notice). Works marked as retracted
in the title stay counted (20 works, DQ-025).

- **Crossref** covers only platforms that deposit DOIs and, for reviews,
  only those depositing `peer-review` records with `is-review-of`
  relations. Platforms whose reviews live only on their own site or on
  hypothes.is are invisible or undercounted. MedEd Publish is the documented
  case: posted works only; no reviewed-works series can be reconstructed.
  Emerald Open Research is the second case: its review records were
  withdrawn from Crossref at the re-hosting (D-046, DQ-013), so the row has
  150 works and 0 evaluation records by observation. JMIRx Med deposits its
  review reports and author responses as `journal-article` companion items
  rather than `peer-review` records (D-050, DQ-014); they are excluded from
  the work count and no reviewed-works series is attempted.
- **Sciety** covers only groups that have joined Sciety and only from their
  joining date; earlier activity of those groups (for example early PREreview
  and preLights activity) is missing. The docmaps index additionally covers
  only the groups Sciety has enabled for docmaps, group by group (eleven
  groups in the index of 2026-10-28). Register rows whose only selector is a
  Sciety group absent from the index (Review Commons and PeerRef in
  run_20261027_01; PeerRef alone in run_20261102_01; no row in
  run_20261201_01, where PeerRef is counted from its Crossref
  `peer-review` records, D-106) publish no count: `source_not_covering`
  (D-058), never a
  zero, although their Sciety group pages list evaluations. The Unjournal
  (D-063), MetaROR (D-064, superseding D-025) and Review Commons (D-065)
  left this set: their evaluations are Crossref `peer-review` records with
  `is-review-of` (MetaROR under its own prefix 10.70744; The Unjournal
  under the PubPub prefix 10.21428 with the community stem `d28e8e57`;
  Review Commons under the EMBO prefix 10.15252 with the stem `rc.`), so
  Crossref is the primary source and the absent Sciety group is kept as a
  cross-check only (D-037). PeerRef left the set last (D-106); no row
  remains in it.
- **SciPost** is observed through final published works, not every submission.
  Three journals registered under its DOI prefix do not match the selector
  of the row and are outside it (D-097).
  **Copernicus** instead counts discussion-preprint entry into public
  discussion (D-015), so rejected discussion preprints are not categorically
  invisible. Journal-level verification is complete (D-027), but EGUsphere
  preprints without any D-032 attribution signal cannot be attributed to the
  journal-review scope. The EGUsphere-era part of the series is a yearly
  lower bound labelled `partial_known_scope` (DQ-010); an incoming Crossref
  peer-review relation is sufficient even without a journal title or
  `is-preprint-of` in the preprint record. The yearly unattributed
  EGUsphere totals rise sharply in the cutoff year (run_20261201_01:
  13 / 2 / 5 / 15 / 547 for 2022–2026): a discussion preprint acquires its
  journal signal only when the final article or its review relations are
  deposited, so the most recent year is dominated by publication lag rather
  than by a change in attribution quality.
  JMIRx Med retains final-article counting although no public discussion
  precedes its editorial decision; Access Microbiology counts preprint posting, with 
  its coverage start re-derived from every complete run (2022 in `run_20261201_01`; D-017).
- **Two rows count only works with a posted-content record (D-060).** eLife
  deposits Reviewed Preprints as `posted-content` and the version of record
  of the same stem as `journal-article`; the prefix also carries the
  journal's pre-model articles (journal-article only, 2012 onwards;
  16,084 stems in run_20261201_01), which are not Reviewed Preprints and are
  excluded as `no_posting_record`. Access Microbiology deposits the preprint
  as `posted-content` with an empty container-title and the accepted
  versions and version of record as `journal-article`; conference abstracts
  under the same stem family and articles published before the preprint
  model are outside the row. Both series therefore measure the
  publish-first model only, not the journals' total output; a Reviewed
  Preprint or an Access Microbiology preprint whose posted-content record
  was never deposited is missed.
- **Deposition practice changes over time.** For Qeios, registration of
  reviews of external works in Crossref largely ceased after 2022, and
  metadata deposition for hosted works became discontinuous after 2024;
  both Qeios rows therefore carry `partial_coverage`, and later years
  understate activity. Other platforms may show similar, undocumented
  discontinuities; these are logged in `data/processed/data_quality_log.csv`
  as they are observed.
- **Rows with `data_status partial_coverage`** (their series are lower
  bounds, and the group cells they enter are lower bounds, D-061):
  `prelights`, `prereview` and `peerref` (as recorded in the register),
  `qeios_hosted_works` and `qeios_external_works` (the deposition
  discontinuities above), and `the_unjournal` (D-063: only evaluations the
  Unjournal registers as Crossref `peer-review` records with `is-review-of`
  are observable — 42 of 106 records under the community stem on
  2026-10-31; its `journal-article` evaluation summaries carry no relation
  and are not counted, and evaluations published without a Crossref record
  are missed), and `metaror` (D-064, note of 2026-12-31: in
  run_20261201_01, 34 of the 79 manuscripts with review records are
  reached only through the placeholder DOI, cannot be identified and are
  not counted).

### Pending external requests

As of 2026-12-02, sciety/sciety#4254 is the only open request about source
coverage. No outcome is claimed for that request.

- sciety/sciety#4254 (opened 2026-10-31): PeerRef into the Sciety docmaps
  index and, if no obstacle, MetaROR, Review Commons and The Unjournal for
  the cross-check scopes. Since D-106 PeerRef is counted from its Crossref
  `peer-review` records, so the request concerns its cross-check scope as
  well and no count waits for the answer.

### Answered external requests

- The Unjournal (e-mail of 2026-10-31, answered 2026-10-31, D-063):
  the service confirmed the composition of the 13 journal-article records.
  The requested dataset link and counting rules were sent on 2026-11-02,
  after repository publication. Whether is-review-of and the ISSN will be
  added to the existing deposits remains unconfirmed; the correspondence
  is answered, not evidence that those corrections have been made.

## Event history and retrieval

- The dataset reconstructs event history from the metadata present in the
  recorded retrieval window. It does not claim to reproduce the metadata
  observable on the analysis cutoff date. Metadata deposited, corrected or
  linked after the cutoff may add or move historical events, so a later
  retrieval can change a historical series.
- Date semantics differ between sources. Crossref `issued` (and `posted`
  for posted content) is used as the event date; `created`, `deposited` and
  `indexed` are provenance diagnostics only. Sciety evaluations are dated by
  the evaluation `published` date. Peer Community In recommendation DOIs
  carry the recommendation date, not the preprint posting date. Incomplete
  dates are treated as intervals; events whose interval contains the cutoff
  are retained but not counted.
- Two rows are dated from other fields. JOSS is dated by `published_at`
  of the catalogue of the journal, taken as a UTC date (D-104).
  WikiJournal is dated by the Crossref `issued` date of the DOI stated in
  the Wikidata item of the work (D-105). In the collection of 2026-12-01
  that date is a year only for 79 of the 108 works, so the row supports
  counts by year and nothing finer. For most works the date of
  publication is the date of acceptance: of 43 works whose page states a
  date of acceptance to the day, the date of publication in Wikidata
  equals it in 34 and is one day later in 5 (probe of 2026-11-28; the
  comparison uses the Wikidata date because it is to the day). The year
  of Wikidata and of Crossref differs in one work, counted in 2022 with
  Crossref (Wikidata: 2018).
- The sources of run_20261201_01 were read on one day, 2026-12-01 (UTC),
  two months after the cutoff of 2026-09-30. The run manifest states the
  start of every walk, and the header of every table states the time of
  the last walk of a counting source (2026-12-01T09:14:36Z).
  `retrieval_finished_at` of the run manifest reads 2026-12-02T14:43:53Z,
  because on 2 December the scope entries were recorded again from the
  stored pages after the selector of `open_research_europe` was changed
  (DQ-027); no walk of the run is dated 2 December. The records
  carry the corrections of metadata made up to 2026-12-01; a run on
  another day can return other records for the same cutoff.
- The cutoff year is a partial year (`year_to_date`) unless the cutoff is
  31 December; a lower value in that year is never evidence of decline.
- Crossref cursor walks over tens of pages can skip records between cursor
  steps while `total-results` stays constant (F1000Research reviews under
  10.5256: 31 and 205 of 30,197 records missing in two walks of 2026-10-27).
  Such a scope is retrieved in issued-date windows of at most a few pages
  each, with the window totals checked against the unwindowed total before
  and after the pass (D-057). Records without an issued date would fall
  outside every window; the partition check would then fail the scope
  rather than count the remainder.
- Emerald Open Research is observed through records re-registered under 10.1108/EOR-* after the platform closed; the original 10.35241 DOIs are Crossref aliases of these primaries and are returned once. A primary carries the issued date of the last original version, so a work whose versions span two calendar years is counted in the later year; titles carry no version tag and the share of such works cannot be determined from the permitted sources (data-quality log, date_semantics). Three title-level journal records returned by the ISSN query are excluded by record type.

## Register coverage versus quantitative coverage

Register coverage is systematic and includes verified services without
machine-readable records; quantitative coverage is restricted to rows with
reproducible selectors in Crossref or Sciety or, for two rows, in the
catalogue or list of the service itself (`joss`, D-104; `wikijournal`,
D-105). Counts therefore describe the
machine-readable part of the PRC landscape, not the whole of it. In numbers
(register of this release and `register_summary.csv` of run_20261201_01):
75 items of 57 organisations; 45 quantified and 30
register-only items; all 75 items in the summary of the run, and each
of the 45 quantified items with a value in `unique_works_to_cutoff`.
Five items are documented by a decision of their own: `jmirx_bio`
(D-072), `joss` (D-104), `ucl_open_environment` (D-095), `wikijournal`
(D-105) and `peerref` (D-106).

- The series mix longstanding discussion journals (Copernicus since 2001,
  F1000Research since 2013) with evaluation services launched after 2019.
  Any statement about PRC adoption from these tables therefore depends on
  the denominator chosen (all series, series active in a year, series with
  a given pair of workflow features, or works of a discipline), and the
  tables publish no denominator: the group series are deduplicated counts
  of works within a group, and the all-rows series is a deduplicated count
  across the whole register. Choosing and justifying a denominator is left
  to the data paper and is listed under Future work in the README.

## Group tables sum series with different counting events

`works_by_class_year` and its deduplicated counterpart sum the series
of items whose counting events
differ: a posting event (first public posting), an evaluation event
(earliest qualifying evaluation) or a final article. The sum runs along a
classification axis, not along a process: a group cell is the number of
unique works for which the series of that group recorded their respective
counting event in that year. It must not be read as a stage of one
publish–review–curate process, nor compared with another group's cell as if
both measured the same event. This follows from the unit-of-analysis rule
of `docs/analysis_plan.md` (the unique research work per register row per
year of its earliest qualifying event; series are comparable over time
within a row, never between rows). Separate families of indicators for
public posting, public evaluation and curation outputs are listed under
Future work in the README.

## Lower-bound group cells

A class or all-rows cell is blank only for states the
pipeline can and must resolve before release: a member row whose eligible
range covers that year carries `unknown_scope` or `pending_run` (coverage
start not yet observed) or `selector_no_match` (a selector defect, D-047),
or that member's extraction is incomplete or failed. Rows outside their
eligible range and rows with an observed zero never block the sum (D-038).
Every blank group cell names the blocking rows and statuses in the
`blocking_rows` column and in a footnote of the Markdown table.

Known properties of the sources do not blank a cell (D-061, amending D-038
and D-058). The cell is published as a lower bound and names the rows:

- `lower_bound_rows` — members with `data_status partial_coverage`
  (`prelights`, `prereview`, `qeios_hosted_works`, `qeios_external_works`,
  `the_unjournal` from D-063, `peerref` from D-106, `metaror` from the
  note of 2026-12-31 to D-064) or a
  `partial_known_scope` cell (the EGUsphere attribution of
  `copernicus_interactive_public_peer_review`) are counted; their series
  are lower bounds, so the group cell is one.
- `excluded_rows` — quantified Sciety rows whose group is absent from the
  run's docmaps index snapshot (D-058) are not counted. No row is in this
  set in run_20261201_01: `the_unjournal` was in it until D-063, `metaror`
  until D-064, `review_commons` until D-065 and `peerref` until D-106 made
  Crossref their primary source. A row in the set keeps
  `register_status quantified`, its own cells stay `not_observable` with
  the D-058 note, and the group cell is published without it.

Such a cell carries `coverage = partial_coverage` (or
`partial_known_scope` when that is the only lower-bound status present and
nothing is excluded); Figures 2, 3 and 8 draw it with a dotted hatch and
name the rows once in the footer. A group cell whose in-range members are
all excluded stays blank, never a zero. The row-level table and the
coverage matrix remain fully populated; a complete row keeps `year_to_date`
in the cutoff year, a `partial_coverage` row keeps `partial_coverage`
there, with `partial_year = true` in both cases.

## Platforms and services not covered quantitatively

Two groups of services have no count.

**Register rows without a count.** 30 of the 75 rows are `register_only`:
the service meets the three inclusion criteria, but no selector in a
source admitted for counting is in use for it. The rows are listed in the
table of the README; `extraction_selector` of each row in
`config/platforms.yaml` states the reason. Among them are services
recorded as excluded or not verifiable on 2026-10-20 and read again in
November: ScreenIT (`screenit`, an automated output; D-079, D-081),
ResearchHub (`researchhub_funding_proposals`; D-089), the Sinai
Immunology Review Project (`sinai_immunology_review_project`; D-081) and
the journals hosted on Episciences that publish their review reports
(`episciences_published_review_reports`; D-082). ScienceOpen
(`scienceopen_reviews`), Peeriodicals (`peeriodicals`) and Octopus
(`octopus`) have been such rows since D-028. The row
`qualitative_criminology` describes an arrangement of 2021 and 2022 that
is closed; it is read from archived copies of the pages of the journal.

**Candidates outside the register.** `config/excluded_candidates.yaml`
holds 51 records; each states the criterion that is not met, the reason
and the pages read. The table gives their state on 2026-11-30. Criterion
1 is not met by 8 records, 6 of them comparators: five with conventional
review before publication and published reports, and Peerage of Science,
which reviewed unpublished manuscripts in closed review under a
non-disclosure agreement (D-083); criterion 2 is not met by 27
and could not be verified for 10; criterion 3 could not be verified for
2. Four records are pending: three journals whose announced public
reports or commentaries were not yet observed, and one pilot of open
review whose continuation is not stated. Each of them names the event at
which it is reassessed.

| Candidate | Record | Kind (`candidate_type`) | Outcome |
|---|---|---|---|
| GigaScience | `gigascience` | `journal_open_review` | comparator; criterion 1 not met |
| GigaByte | `gigabyte` | `journal_open_review` | comparator; criterion 1 not met |
| PeerJ | `peerj` | `journal_transparent_review` | comparator; criterion 1 not met |
| Research Ideas and Outcomes (RIO): article types with mandatory pre-publication review | `research_ideas_and_outcomes` | `journal_open_review` | comparator; criterion 1 not met |
| Peerage of Science | `peerage_of_science` | `journal_independent_review_service` | comparator; criterion 1 not met |
| EMBO Press journals | `embo_press` | `journal_transparent_review` | comparator; criterion 1 not met |
| Iberomyrmex (bulletin of the Iberian Association of Myrmecology) | `iberomyrmex` | `journal_open_review` | criterion 1 not met |
| EMBO Press — Early Evidence Base | `embo_early_evidence_base` | `aggregator_of_reviewed_preprints` | criterion 2 not met |
| PubPeer | `pubpeer` | `post_publication_commenting` | criterion 2 not met |
| Hypothesis (annotation tool) and journal clubs built on it | `hypothesis_journal_clubs` | `annotation_journal_clubs` | criterion 2 not met |
| Episciences (platform of overlay journals) | `episciences` | `overlay_journal_platform` | criterion 2 not met |
| bioRxiv / medRxiv comment sections | `preprint_server_comments` | `preprint_comments` | criterion 2 not met |
| Researchers.One | `researchers_one` | `publish_first_platform` | criterion 2 not met |
| openRxiv | `openrxiv` | `preprint_server_operator` | criterion 2 not met |
| Open Scholar | `openscholar` | `advocacy_and_development_group` | criterion 2 not met |
| Openlab Ecuador | `openlab_ecuador` | `open_innovation_organisation` | criterion 2 not met |
| QED Science: tool for pre-submission review | `qed_science_author_tool` | `automated_review_tool` | criterion 2 not met |
| LIBRE | `libre` | `author_led_open_review_platform` | criterion 2 could not be verified |
| CoScience (formerly Self-Journal of Science) | `coscience` | `publish_first_platform` | criterion 3 could not be verified |
| Knowledge Commons | `knowledge_commons` | `scholarly_network_repository` | criterion 2 not met |
| NEP (New Economics Papers), RePEc | `repec_nep` | `announcement_service` | criterion 2 not met |
| SciPinion | `scipinion` | `commissioned_expert_panel_service` | criterion 1 not met |
| Rogue Scholar | `rogue_scholar` | `blog_archive` | criterion 2 not met |
| Publons (Web of Science Researcher Profiles) | `publons` | `reviewer_recognition_service` | criterion 2 not met |
| fteval Journal for Research and Technology Policy Evaluation (open peer review pilot) | `fteval` | `pending_assessment` | pending; reassessed at `open_review_continued_after_pilot` |
| JXPrag (Journal of Experimental Pragmatics) | `jxprag` | `pending_assessment` | pending; reassessed at `first_public_report_visible` |
| Movement & Sport Sciences - Science & Motricité | `movement_sport_sciences` | `pending_assessment` | pending; reassessed at `first_public_report_visible` |
| Compositionality | `compositionality` | `pending_assessment` | pending; reassessed at `first_public_commentary_visible` |
| protocols.io | `protocols_io` | `protocol_repository` | criterion 2 could not be verified |
| In Review | `in_review` | `review_tracking_service` | criterion 2 not met |
| International Registered Report Identifier (IRRID) | `irrid` | `identifier_scheme` | criterion 2 could not be verified |
| Research Square | `research_square` | `preprint_comments` | criterion 2 not met |
| PeerLibrary | `peerlibrary` | `annotation_tool` | criterion 2 could not be verified |
| JMIR Karma Credits | `jmir_karma_credits` | `reviewer_recognition_service` | criterion 2 not met |
| Blockchain for Peer Review | `blockchain_for_peer_review` | `review_record_infrastructure` | criterion 2 not met |
| bims: Biomed News | `bims_biomed_news` | `announcement_service` | criterion 2 not met |
| Axios Review | `axios_review` | `journal_independent_review_service` | criterion 2 not met |
| Science Open Reviewed (SciOR) | `science_open_reviewed` | `author_led_open_review_platform` | criterion 2 could not be verified |
| Red Team Market | `red_team_market` | `commissioned_expert_panel_service` | criterion 2 could not be verified |
| CrowdPeer | `crowdpeer` | `crowd_review_platform` | criterion 2 could not be verified |
| SciBase | `scibase` | `crowd_review_platform` | criterion 2 could not be verified |
| reffit | `reffit` | `crowd_review_platform` | criterion 2 could not be verified |
| Plaudit | `plaudit` | `endorsement_tool` | criterion 2 not met |
| SciRate | `scirate` | `preprint_voting_service` | criterion 2 not met |
| Nature Reviews Immunology: Journal Club / Preprint watch | `nri_journal_club` | `journal_section` | criterion 2 not met |
| xPeerd | `xpeerd` | `automated_review_tool` | criterion 2 not met |
| Reviewer3 | `reviewer3` | `automated_review_tool` | criterion 2 not met |
| Hugging Face Daily Papers | `huggingface_daily_papers` | `preprint_voting_service` | criterion 2 not met |
| Landmark Evaluations (Faculty Opinions / H1 Connect) | `h1_landmark_evaluations` | `subscription_content` | criterion 2 could not be verified |
| CrimRxiv (Reviews and Comments) | `crimrxiv_reviews` | `preprint_comments` | criterion 2 not met |
| La Biblia de la IA - The Bible of AI (Recommendations) | `bible_of_ai_recommendations` | `post_publication_commenting` | criterion 3 could not be verified |

## Search for register candidates

The register was assembled by the protocol of D-093: eight sources read in
full and one round of links from the own pages of the new rows
(`docs/search_log.csv`, `docs/candidate_log.csv`). The search has these
limits.

- The round of links was made once, on 2026-11-24, over 46 entries. No
  second round was made over the rows that the round itself added, so a
  service that is linked only from the pages of those rows may be missing.
  The second round is left to the next release.
- The stopping rule is a procedure, not a proof of completeness: a service
  named by none of the eight sources and linked from none of the pages read
  is not in the register.
- Of the members of the PRC Alliance, the pages of the 11 supporters without
  a match were not read.
- A publisher name in Crossref may stand for a hosting platform with several
  services.
  Only the records of one such publisher, Knowledge Futures, were read by
  community.
- The 44 journals of Episciences outside the register rest on the record of
  the platform; articles and policies were read on 2026-11-16, with an
  incomplete sample of articles for some journals.

## Classification

- Classification reflects publicly documented workflows at the verification
  date (`verified_on` in `config/platforms.yaml`); platforms may change
  models. Where a change is documented, `model_since` and the notes record
  it, and the classification applies to the current model.
- Confidence is separate from ruling status. D-012 through D-026 are
  decided, and medium or low confidence alone does not set `provisional`.
  VeriXiv's review deposit was confirmed in run_20261026_01 (D-051); the
  row is quantified and its provisional flag was cleared by D-071.
  Pending source selectors cannot publish quantitative values even when
  the classification itself is approved.
- A VeriXiv preprint and its Gates Open Research Version of Record are
  paired only through the Crossref relations `is-preprint-of` (on the
  preprint) and `has-preprint` (on the version-1 article); either side
  suffices and the side(s) observed are recorded (D-041). Pairs that
  neither record asserts stay two works in the row series and in the
  overlap table; the OpenAlex pair signal (D-066) counts how many of these
  residual works share one OpenAlex work id and reports the number in the
  data-quality log without pairing them. Since D-071 cleared the VeriXiv
  flag, the deduplicated tables count a paired work once, on the row of
  its earliest counting event.
- Cross-row preprint and version pairs are counted once in the
  deduplicated tables (D-092); before that decision only VeriXiv / Gates
  Open Research pairs were (D-068). In run_20261201_01, 106 distinct
  canonical-identifier pairs are linked by `has-preprint` and/or
  `is-version-of` relations deposited on work records of different
  register rows (87 pairs by both relations, 17 by `is-version-of` only
  and 2 by `has-preprint` only). A pair is counted on the row of its
  earliest counting event, in 2020–2026; `cross_platform_overlap.csv`
  names the other identifier in `paired_work_id`. Row series are
  unaffected, so the row series of the two sides still count the pair
  twice between them. The pairs by row combination (110 row-specific
  occurrences, because two pairs span three rows):

  | Row A | Row B | Pairs |
  |---|---|---|
  | arcadia_science | elife_reviewed_preprints | 30 |
  | review_commons | elife_reviewed_preprints | 34 |
  | prelights | elife_reviewed_preprints | 17 |
  | prereview | elife_reviewed_preprints | 13 |
  | rapid_reviews_infectious_diseases | elife_reviewed_preprints | 5 |
  | biophysics_colab | elife_reviewed_preprints | 2 |
  | life_science_editors | elife_reviewed_preprints | 1 |
  | life_science_editors | prelights | 1 |
  | life_science_editors_foundation | elife_reviewed_preprints | 1 |
  | pci_recommendations | elife_reviewed_preprints | 1 |
  | qeios_external_works | elife_reviewed_preprints | 1 |
  | ncrc | wellcome_open_research | 1 |
  | rapid_reviews_infectious_diseases | ncrc | 1 |
  | rapid_reviews_infectious_diseases | wellcome_open_research | 1 |
  | jmirx_med | peerref | 1 |

  The merge rests on the relations as they are deposited: a relation
  deposited in error would merge two different works, and a pair that
  neither record asserts stays two works.
- OpenAlex is a diagnostic source (D-041, D-066). The volume check
  covers every item with counts whose `data_source` is `crossref` or
  `both` (35 in run_20261201_01); two of them, `biophysics_colab` and
  `rapid_reviews_infectious_diseases`, are counted from Sciety with
  Crossref as the cross-check, and their works are resolved by
  `work_doi`. It compares the included works of each such item with OpenAlex by
  DOI and, where a source id is configured, with the source's own yearly
  counts; a difference is recorded in the data-quality log and never
  corrects a series, a coverage status or a register field. OpenAlex's
  ingestion lag and its own source assignment mean that a work absent
  from OpenAlex or counted under another year is expected for recent
  years; the rows are observations, not errors. "Not found" in the 
  OpenAlex volume check means "no record under this DOI", which for 
  versioned and merged records is expected: Access Microbiology and 
  eLife reviewed preprints are counted on versioned DOIs, and OpenAlex 
  answers a Copernicus discussion-paper DOI with the record of the merged 
  final article (run_20261201_01: 58 393 of 67 135 included works are
  answered under a different primary DOI).
  In run_20261201_01 this also concerns the F1000-type rows:
  `f1000research` 4 977 of 12 385 included works are not found under the
  requested DOI (4 965 are returned under another primary DOI),
  `wellcome_open_research` 1 264 of 4 066 (1 262) and
  `open_research_europe` 786 of 1 577 (785); the cause of the difference
  from run_20261102_01 is not established (D-066, note of 2026-12-30).
  The row of `pci_recommendations` in the volume check
  (`DQ-run_20261201_01-oa-022`) rests on the responses stored on
  2026-12-01, which were requested for the 794 works resolved by DOI
  before the correction of the selector of the row (D-049, note of
  2026-12-31). No request was sent after the correction. The row
  therefore reads 1 358 included works, 792 found and 566 not found; 564
  of the 566 are the works added by the correction, which were not
  requested. The other 35 rows of the volume check are unchanged.
- Seven venues on the F1000 infrastructure entered the register as
  provisional rows (flags cleared by D-071 on 2026-11-05) after run_20261026_01 found their works and reviews in
  the complete 10.12688 / 10.21956 walks (D-052): Stosunki Międzynarodowe –
  International Relations, Nuclear Science and Technology Open Research,
  Digital Twin, Molecular Psychology, Materials Open Research, Cobot and
  Bioethics Open Research. Statuses were confirmed against Crossref and the
  venue sites on 2026-10-27: three active, Digital Twin closed (2021–2025),
  Molecular Psychology and Cobot closed (last new submission 2025-01-27,
  2024-11-18), and Materials Open Research closed (D-121; last new
  submission 2024-06-03; no Taylor & Francis continuation). Materials Open
  Research opened for submissions in November 2021 and published its first articles
  in 2022, so its 2021 cell is an observed zero. Digital Twin continues
  since 2025 as a conventional Taylor & Francis journal under 10.1080; only the platform period (about 90
  records, 38 of them now owned by the continuing journal) is counted and
  the row is selected by ISSN because part of its 10.12688 DOIs changed
  owner. D-071 cleared the provisional flags after the venues' own
  workflow pages were re-read on 2026-11-05 and recorded Molecular
  Psychology as closed (closure date not stated; open series to the
  cutoff) and the Taylor & Francis continuation of Digital Twin as a
  single-anonymous workflow outside the row.
- Some platform websites could not be read automatically at verification
  (robots restrictions or parsing failures); for those rows the notes name
  the secondary evidence used (operator pages, Sciety group descriptions)
  and the row is marked for confirmation.

## Platform-specific metadata issues

Platform-specific metadata issues (placeholder `is-review-of` targets,
retrospective deposits, version suffixes, withdrawn records, date-precision
problems) are logged in `data/processed/data_quality_log.csv` with their
effect on counts and the handling applied; the log is summarised here at the
release freeze.

- **WikiJournal: what is counted.** The row counts works of three
  journals whose discussion page on Wikiversity carries the review
  template (108 on 2026-12-01). Editorials and volumes of conference
  proceedings carry none and are not counted. Crossref holds 120
  `journal-article` records under the prefix of the publisher; the 10
  that no listed work names enter no count (the probe of 2026-11-28
  found further DOIs of listed works, translations and editorials among
  such records). The row is provisional (D-103, D-105): the share of
  works submitted in confidence is not established, so the row publishes
  its own series (107 works to the cutoff) and stays outside the tables
  by class and for all rows.
- **Placeholder review targets (MetaROR).** Reviews of a preprint whose
  DOI is registered with DataCite (arXiv, OSF) cannot carry a Crossref
  `is-review-of` relation to that DOI, so MetaROR points them at its own
  placeholder DOI `10.70744/MetaROR.placeholder01` (one manuscript in the
  probe of 2026-10-31; D-064; in run_20261201_01, 34 of the 79 manuscripts
  with review records, with 125 of the 287 records: note of 2026-12-31 to
  D-064). Such records are kept with `record_flag
  placeholder_target`, create no work and are counted per run in the
  `placeholder_relation` row of the data-quality log; the reviewed
  manuscripts are absent from the `metaror` series, which is a lower bound
  (`data_status partial_coverage`).
- **Evaluation summaries without a relation (The Unjournal).** Thirteen 
  journal-article records under the community stem d28e8e57 (10 author 
  responses and 3 evaluation summaries, per the service's reply of 2026-10-31) 
  carry no relation at all and no ISSN, so they lie outside the peer-review 
  walk and are neither counted nor flagged; author responses are not evaluations 
  and would never add a work, so the uncounted evaluations are the three summaries 
  (probe of 2026-10-31: 106 records under the stem
  including the title-level `journal` record, 42 `peer-review` with
  `is-review-of` to 36 distinct external targets; DQ-016); the evaluation
  count per work is a lower bound.
- **Report dates at transfer (Review Commons).** The Crossref `issued` date
  of a Review Commons report is the publication date of the report package
  at transfer to a journal (mandatory since 2022-06-01), not the date of
  review, so the `review_commons` series lags review and may cluster on
  posting days (DQ-017; D-065).
- **Owner prefix versus DOI string.** The Crossref `prefix` filter selects
  by current owner, not by the string of the DOI. Three rows in
  run_20261026_01 declared a prefix that owns none of the venue's records
  (MedEd Publish → 10.12688, Open Research Europe → 10.68336, NIHR Open
  Research → 10.3310) and would have published zeros. A quantified row whose
  complete scopes match no record now yields `not_observable` /
  `selector_no_match` (D-047), and `tools/check_register_prefixes.py`
  resolves one known work DOI and one known review DOI per row before an
  extraction to compare owner prefix and member with the declared scopes.
  For Sciety rows the analogous ambiguity (empty response because the group
  is not in the index) is resolved by the run's own index snapshot
  (`source_not_covering`, D-058).
- **Repeated slashes in deposited DOIs.** MedEd Publish deposited one 2021
  article as `10.15694//mep.2021.000035.1` with three reviews targeting the
  same double-slash string (D-053, DQ-015). Canonical identifiers use the
  collapsed form; the deposited string is kept in `work_id` /
  `source_record_id` and flagged `repeated_slash`.
- **Duplicate relation assertions.** Crossref returns most `is-review-of`
  relations twice (asserted by subject and by object). The review interim
  keeps both lines with an `asserted_by` column; normalisation collapses
  them to one relation per (review, target), so relation line counts in the
  interim are roughly twice the number of unique pairs.
- **`has-part` relations in eLife records.** eLife work records retrieved
  for this run carry Crossref `has-part` relations. They are kept as
  deposited in `relation_json` of the records file; no extraction,
  pairing, deduplication or counting rule names this relation type.

## Reading log

`docs/axis2_reading_log.csv` records one line per quote read from the pages
of the register rows (D-123). The saved copies of the pages are not
distributed (they hold third-party content); `file` and `sha256` of a line
identify a copy so that a copy can be verified. Lines whose quote does not
carry the value of the line were kept, and later lines were appended with
the grounding quote (check of 2026-12-28). For `jnos` the word "decision"
stands only in a figure of the page of the journal; the description of the
procedure speaks of a manuscript that has passed review and of editorial
meetings on the final publication (issue 1, p. 33). Captures of some pages
could not be obtained at the time of reading and are marked in the log.
