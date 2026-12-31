# register_summary

Analysis cutoff: 2026-09-30; year 2026 is year_to_date (not annualised).
Additivity: `row_series`. No all-row total is published in this table.
Snapshot: last selected walk of a counting source completed 2026-12-01T09:14:36Z.
Empty cells are not zeros: see `observation_status` and `extraction_status` in the CSV.
`unique_works_to_cutoff` is blank for register-only rows, blocked extraction, an unresolved coverage start, a selector that matched no record (selector_no_match) or a source that does not cover the group (source_not_covering). `unique_works_to_cutoff`, `first_year_with_data` and `last_year_with_data` cover the eligible range only; included works counted outside it are reported in `n_works_outside_eligible_range` (D-060). `n_correction_notice_works` counts the works excluded as separate notices (D-076).

| row_id | organisation_id | initiation_class | classification_confidence | configuration_confidence | register_status | effective_register_status | data_status | data_source | provisional | extraction_status | eligible_start_year | eligible_end_year | first_year_with_data | last_year_with_data | unique_works_to_cutoff | n_works_excluded | n_correction_notice_works | n_works_outside_eligible_range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| elife_reviewed_preprints | elife | author_initiated | high | high | quantified | quantified | machine_readable | both | false | complete | 2022 | 2026 | 2022 | 2026 | 4815 | 16208 | 0 | 0 |
| f1000research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2013 | 2026 | 2013 | 2026 | 12314 | 306 | 2 | 71 |
| wellcome_open_research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2016 | 2026 | 2016 | 2026 | 4066 | 128 | 1 | 0 |
| gates_open_research | gates_f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2017 | 2024 | 2017 | 2024 | 508 | 5 | 0 | 53 |
| verixiv | gates_f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2024 | 2026 | 2024 | 2026 | 135 | 688 | 0 | 0 |
| open_research_europe | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2021 | 2026 | 2021 | 2026 | 1577 | 59 | 0 | 0 |
| hrb_open_research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2018 | 2026 | 2018 | 2026 | 758 | 10 | 0 | 0 |
| stosunki_miedzynarodowe | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2021 | 2026 | 2021 | 2026 | 99 | 3 | 0 | 0 |
| nuclear_science_technology_open_research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2023 | 2026 | 2023 | 2026 | 70 | 1 | 0 | 0 |
| digital_twin | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2021 | 2025 | 2021 | 2025 | 51 | 0 | 0 | 0 |
| molecular_psychology | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2022 | 2026 | 2022 | 2025 | 28 | 0 | 0 | 0 |
| materials_open_research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2021 | 2026 | 2022 | 2024 | 22 | 0 | 0 | 0 |
| cobot | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2022 | 2026 | 2022 | 2024 | 35 | 0 | 0 | 0 |
| bioethics_open_research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2023 | 2026 | 2023 | 2025 | 10 | 0 | 0 | 0 |
| nihr_open_research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2021 | 2026 | 2021 | 2026 | 337 | 26 | 0 | 0 |
| health_open_research | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2019 | 2026 | 2019 | 2026 | 73 | 2 | 0 | 0 |
| open_research_africa | f1000 | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2018 | 2026 | 2018 | 2026 | 263 | 5 | 0 | 0 |
| routledge_open_research | f1000 | author_initiated | medium | high | quantified | quantified | machine_readable | crossref | false | complete | 2021 | 2026 | 2022 | 2026 | 111 | 1 | 0 | 0 |
| meded_publish | amee | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2016 | 2026 | 2016 | 2026 | 1365 | 19 | 0 | 5 |
| emerald_open_research | emerald | author_initiated | high | medium | quantified | quantified | machine_readable | crossref | false | complete | 2019 | 2023 | 2019 | 2023 | 150 | 0 | 0 | 0 |
| metaror | metaror | author_initiated | high | high | quantified | quantified | partial_coverage | both | false | complete | 2024 | 2026 | 2024 | 2026 | 41 | 3 | 0 | 0 |
| pci_recommendations | pci | author_initiated | high | high | quantified | quantified | machine_readable | both | false | complete | 2017 | 2026 | 2017 | 2026 | 1345 | 50 | 0 | 14 |
| scipost | scipost | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2016 | 2026 | 2016 | 2026 | 4073 | 114 | 23 | 0 |
| copernicus_interactive_public_peer_review | copernicus | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2001 | 2026 | 2001 | 2026 | 67135 | 1256 | 0 | 0 |
| jmirx_med | jmir | mixed | medium | medium | quantified | quantified | machine_readable | crossref | false | complete | 2020 | 2026 | 2020 | 2026 | 147 | 480 | 4 | 0 |
| jmirx_bio | jmir | mixed | medium | medium | quantified | quantified | machine_readable | crossref | false | complete | 2023 | 2026 | 2023 | 2026 | 14 | 38 | 0 | 0 |
| access_microbiology | microbiology_society | author_initiated | high | medium | quantified | quantified | machine_readable | both | false | complete | 2022 | 2026 | 2022 | 2026 | 850 | 445 | 0 | 0 |
| review_commons | review_commons | author_initiated | high | high | quantified | quantified | machine_readable | both | false | complete | 2020 | 2026 | 2020 | 2026 | 1446 | 35 | 0 | 0 |
| peerref | peerref | author_initiated | high | high | quantified | quantified | partial_coverage | both | false | complete | 2022 | 2026 | 2022 | 2023 | 11 | 0 | 0 | 0 |
| biophysics_colab | science_colab | mixed | low | medium | quantified | quantified | machine_readable | both | false | complete | 2021 | 2026 | 2021 | 2025 | 32 | 0 | 0 | 0 |
| qeios_hosted_works | qeios | author_initiated | medium | medium | quantified | quantified | partial_coverage | crossref | false | complete | 2019 | 2026 | 2019 | 2026 | 3593 | 2011 | 0 | 4 |
| qeios_external_works | qeios | community_initiated | medium | high | quantified | quantified | partial_coverage | crossref | false | complete | 2020 | 2026 | 2020 | 2026 | 1694 | 14 | 0 | 0 |
| prereview | prereview | community_initiated | medium | medium | quantified | quantified | partial_coverage | sciety | false | complete | 2019 | 2026 | 2019 | 2026 | 1571 | 208 | 0 | 21 |
| prelights | company_of_biologists | community_initiated | high | high | quantified | quantified | partial_coverage | sciety | false | complete | 2018 | 2026 | 2018 | 2026 | 1506 | 19 | 0 | 0 |
| rapid_reviews_infectious_diseases | mit_press | community_initiated | high | high | quantified | quantified | machine_readable | both | false | complete | 2020 | 2026 | 2020 | 2026 | 700 | 26 | 0 | 0 |
| arcadia_science | arcadia_science | community_initiated | high | high | quantified | quantified | machine_readable | sciety | false | complete | 2022 | 2026 | 2022 | 2026 | 900 | 4 | 0 | 0 |
| asapbio_crowd_review | asapbio | community_initiated | medium | high | quantified | quantified | machine_readable | sciety | false | complete | 2021 | 2026 | 2021 | 2022 | 41 | 0 | 0 | 0 |
| asapbio_scielo_crowd_review | asapbio | community_initiated | medium | high | quantified | quantified | machine_readable | sciety | false | complete | 2022 | 2026 | 2022 | 2022 | 13 | 0 | 0 | 0 |
| ncrc | jhsph | community_initiated | high | high | quantified | quantified | defunct | sciety | false | complete | 2020 | 2022 | 2020 | 2021 | 107 | 0 | 0 | 0 |
| life_science_editors_foundation | life_science_editors_foundation | mixed | low | medium | quantified | quantified | machine_readable | sciety | false | complete | 2022 | 2026 | 2023 | 2025 | 17 | 0 | 0 | 0 |
| life_science_editors | life_science_editors | mixed | low | medium | quantified | quantified | machine_readable | sciety | false | complete | 2022 | 2026 | 2023 | 2023 | 5 | 0 | 0 | 0 |
| the_unjournal | unjournal | mixed | medium | high | quantified | quantified | partial_coverage | both | false | complete | 2023 | 2026 | 2023 | 2026 | 36 | 0 | 0 | 0 |
| scienceopen_reviews | scienceopen | mixed | medium | medium | register_only | register_only | not_machine_readable | none | false |  | 2014 | 2026 |  |  |  |  |  |  |
| octopus | octopus | author_initiated | high | high | register_only | register_only | not_machine_readable | none | false |  | 2022 | 2026 |  |  |  |  |  |  |
| peeriodicals | pubpeer_foundation | community_initiated | medium | medium | register_only | register_only | not_machine_readable | none | false |  | 2018 | 2026 |  |  |  |  |  |  |
| digital_csic_review_module | csic | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2016 | 2018 |  |  |  |  |  |  |
| researchhub_funding_proposals | researchhub | author_initiated | medium | medium | register_only | register_only | not_machine_readable | none | false |  | 2025 | 2026 |  |  |  |  |  |  |
| screenit | screenit | community_initiated | high | high | register_only | register_only | not_machine_readable | none | false |  | 2020 | 2022 |  |  |  |  |  |  |
| episciences_published_review_reports | ccsd | author_initiated | medium | low | register_only | register_only | not_machine_readable | none | true |  | 2021 | 2026 |  |  |  |  |  |  |
| the_scientific_review | the_scientific_review | author_initiated | medium | medium | register_only | register_only | not_machine_readable | none | false |  | 2026 | 2026 |  |  |  |  |  |  |
| rio_voluntary_review | pensoft | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2015 | 2026 |  |  |  |  |  |  |
| replication_research | replication_research | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2025 | 2026 |  |  |  |  |  |  |
| psicologica | sepex | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2022 | 2026 |  |  |  |  |  |  |
| qed_science_the_one_percent | qed_science | community_initiated | high | high | register_only | register_only | not_machine_readable | none | false |  | 2026 | 2026 |  |  |  |  |  |  |
| sinai_immunology_review_project | sinai_immunology_review_project | community_initiated | medium | high | register_only | register_only | not_machine_readable | none | false |  | 2020 | 2020 |  |  |  |  |  |  |
| preprint_club | preprint_club | community_initiated | high | high | register_only | register_only | not_machine_readable | none | false |  | 2020 | 2026 |  |  |  |  |  |  |
| discrete_analysis | discrete_analysis | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2016 | 2026 |  |  |  |  |  |  |
| llmxive_reviewed_preprints | llmxive | community_initiated | medium | high | register_only | register_only | not_machine_readable | none | false |  | 2026 | 2026 |  |  |  |  |  |  |
| xsci | xsci | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2026 | 2026 |  |  |  |  |  |  |
| airaxiv | airaxiv | author_initiated | medium | medium | register_only | register_only | not_machine_readable | none | false |  | 2025 | 2026 |  |  |  |  |  |  |
| cadernos_de_linguistica | abralin | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2020 | 2026 |  |  |  |  |  |  |
| orvium | orvium | author_initiated | medium | low | register_only | register_only | not_machine_readable | none | true |  | 2020 | 2026 |  |  |  |  |  |  |
| hydrosphere | tsinghua_university_press | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2024 | 2026 |  |  |  |  |  |  |
| jnos | student_network_for_open_science | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2022 | 2026 |  |  |  |  |  |  |
| mboc_preprint_highlights | ascb | community_initiated | high | high | register_only | register_only | not_machine_readable | none | false |  | 2022 | 2026 |  |  |  |  |  |  |
| journal_of_the_academy_of_public_health | real_clear_foundation | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | true |  | 2025 | 2026 |  |  |  |  |  |  |
| bioverlay | bioverlay | community_initiated | high | high | register_only | register_only | not_machine_readable | none | false |  | 2018 | 2019 |  |  |  |  |  |  |
| the_winnower | the_winnower | author_initiated | medium | medium | register_only | register_only | not_machine_readable | none | false |  | 2014 | 2016 |  |  |  |  |  |  |
| grassroots_journals | grassroots_journals | community_initiated | medium | low | register_only | register_only | not_machine_readable | none | true |  | 2018 | 2018 |  |  |  |  |  |  |
| error | university_of_bern | mixed | medium | high | register_only | register_only | not_machine_readable | none | false |  | 2024 | 2026 |  |  |  |  |  |  |
| faculty_opinions | faculty_opinions_ltd | community_initiated | high | high | register_only | register_only | not_machine_readable | none | false |  | 2022 | 2024 |  |  |  |  |  |  |
| joss | open_journals | author_initiated | high | medium | quantified | quantified | machine_readable | joss_catalogue | false | complete | 2016 | 2026 | 2016 | 2026 | 3732 | 80 | 0 | 0 |
| wikijournal | wikijournal_user_group | author_initiated | high | low | quantified | quantified | machine_readable | wikiversity | true | complete | 2014 | 2026 | 2014 | 2026 | 107 | 1 | 0 | 0 |
| ucl_open_environment | ucl_press | author_initiated | high | high | quantified | quantified | machine_readable | crossref | false | complete | 2019 | 2026 | 2019 | 2026 | 141 | 3 | 0 | 0 |
| qualitative_criminology | qualitative_criminology | author_initiated | high | medium | register_only | register_only | not_machine_readable | none | false |  | 2021 | 2022 |  |  |  |  |  |  |
