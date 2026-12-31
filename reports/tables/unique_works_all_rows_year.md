# unique_works_all_rows_year

Analysis cutoff: 2026-09-30; year 2026 is year_to_date (not annualised).
Additivity: `deduplicated`.
Snapshot: last selected walk of a counting source completed 2026-12-01T09:14:36Z.
Empty cells are not zeros: see `observation_status` and `extraction_status` in the CSV.
The only all-row total; overlapping works are attributed to the class of their earliest event. A cell with `lower_bound_rows` or `excluded_rows` is a lower bound (D-061).

| year | year_label | count | partial_year | extraction_status | source_observability_status | observation_status | coverage | temporal_coverage_status | additivity | n_author_initiated_by_earliest_event | n_community_initiated_by_earliest_event | n_mixed_by_earliest_event | blocking_rows | lower_bound_rows | excluded_rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2001 | 2001 | 14 | false | complete | observable | observed | complete | complete | deduplicated | 14 | 0 | 0 |  |  |  |
| 2002 | 2002 | 79 | false | complete | observable | observed | complete | complete | deduplicated | 79 | 0 | 0 |  |  |  |
| 2003 | 2003 | 180 | false | complete | observable | observed | complete | complete | deduplicated | 180 | 0 | 0 |  |  |  |
| 2004 | 2004 | 285 | false | complete | observable | observed | complete | complete | deduplicated | 285 | 0 | 0 |  |  |  |
| 2005 | 2005 | 494 | false | complete | observable | observed | complete | complete | deduplicated | 494 | 0 | 0 |  |  |  |
| 2006 | 2006 | 635 | false | complete | observable | observed | complete | complete | deduplicated | 635 | 0 | 0 |  |  |  |
| 2007 | 2007 | 816 | false | complete | observable | observed | complete | complete | deduplicated | 816 | 0 | 0 |  |  |  |
| 2008 | 2008 | 962 | false | complete | observable | observed | complete | complete | deduplicated | 962 | 0 | 0 |  |  |  |
| 2009 | 2009 | 1624 | false | complete | observable | observed | complete | complete | deduplicated | 1624 | 0 | 0 |  |  |  |
| 2010 | 2010 | 1797 | false | complete | observable | observed | complete | complete | deduplicated | 1797 | 0 | 0 |  |  |  |
| 2011 | 2011 | 2170 | false | complete | observable | observed | complete | complete | deduplicated | 2170 | 0 | 0 |  |  |  |
| 2012 | 2012 | 2659 | false | complete | observable | observed | complete | complete | deduplicated | 2659 | 0 | 0 |  |  |  |
| 2013 | 2013 | 3331 | false | complete | observable | observed | complete | complete | deduplicated | 3331 | 0 | 0 |  |  |  |
| 2014 | 2014 | 3416 | false | complete | observable | observed | complete | complete | deduplicated | 3416 | 0 | 0 |  |  |  |
| 2015 | 2015 | 3755 | false | complete | observable | observed | complete | complete | deduplicated | 3755 | 0 | 0 |  |  |  |
| 2016 | 2016 | 4548 | false | complete | observable | observed | complete | complete | deduplicated | 4548 | 0 | 0 |  |  |  |
| 2017 | 2017 | 4750 | false | complete | observable | observed | complete | complete | deduplicated | 4750 | 0 | 0 |  |  |  |
| 2018 | 2018 | 5704 | false | complete | observable | observed | partial_coverage | partial | deduplicated | 5691 | 13 | 0 |  | prelights:partial_coverage |  |
| 2019 | 2019 | 6267 | false | complete | observable | observed | partial_coverage | partial | deduplicated | 6002 | 265 | 0 |  | prelights:partial_coverage; prereview:partial_coverage; qeios_hosted_works:partial_coverage |  |
| 2020 | 2020 | 7670 | false | complete | observable | observed | partial_coverage | partial | deduplicated | 7165 | 502 | 3 |  | prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage |  |
| 2021 | 2021 | 8534 | false | complete | observable | observed | partial_coverage | partial | deduplicated | 7240 | 1248 | 46 |  | prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage |  |
| 2022 | 2022 | 9155 | false | complete | partial_known_scope | observed | partial_coverage | partial | deduplicated | 7875 | 1241 | 39 |  | copernicus_interactive_public_peer_review:partial_known_scope; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage |  |
| 2023 | 2023 | 11700 | false | complete | partial_known_scope | observed | partial_coverage | partial | deduplicated | 11076 | 596 | 28 |  | copernicus_interactive_public_peer_review:partial_known_scope; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage |  |
| 2024 | 2024 | 12441 | false | complete | partial_known_scope | observed | partial_coverage | partial | deduplicated | 11645 | 746 | 50 |  | copernicus_interactive_public_peer_review:partial_known_scope; metaror:partial_coverage; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage |  |
| 2025 | 2025 | 12419 | false | complete | partial_known_scope | observed | partial_coverage | partial | deduplicated | 11389 | 966 | 64 |  | copernicus_interactive_public_peer_review:partial_known_scope; metaror:partial_coverage; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage |  |
| 2026 | 2026 (year_to_date, cutoff 2026-09-30) | 10279 | true | complete | partial_known_scope | observed | partial_coverage | partial | deduplicated | 9436 | 826 | 17 |  | copernicus_interactive_public_peer_review:partial_known_scope; metaror:partial_coverage; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage |  |

Blank group cells (D-038): the member row and status that block the sum.
None in this table.

Lower-bound group cells (D-061): members contributing a partial series (`lower_bound_rows`) and quantified members in range whose source does not carry them (`excluded_rows`).
- all rows, 2018: lower bound: prelights:partial_coverage
- all rows, 2019: lower bound: prelights:partial_coverage; prereview:partial_coverage; qeios_hosted_works:partial_coverage
- all rows, 2020: lower bound: prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage
- all rows, 2021: lower bound: prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage
- all rows, 2022: lower bound: copernicus_interactive_public_peer_review:partial_known_scope; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage
- all rows, 2023: lower bound: copernicus_interactive_public_peer_review:partial_known_scope; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage
- all rows, 2024: lower bound: copernicus_interactive_public_peer_review:partial_known_scope; metaror:partial_coverage; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage
- all rows, 2025: lower bound: copernicus_interactive_public_peer_review:partial_known_scope; metaror:partial_coverage; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage
- all rows, 2026: lower bound: copernicus_interactive_public_peer_review:partial_known_scope; metaror:partial_coverage; peerref:partial_coverage; prelights:partial_coverage; prereview:partial_coverage; qeios_external_works:partial_coverage; qeios_hosted_works:partial_coverage; the_unjournal:partial_coverage
