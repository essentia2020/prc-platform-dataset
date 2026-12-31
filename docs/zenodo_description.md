# Zenodo description — draft for the release record

Text for the description field of the Zenodo record that holds the release
archive of a run. The values below are those of the 1.7.0 archive of
`run_20261201_01` (DOI 10.5281/zenodo.25795446) and match `README.md`,
Data availability. For a later archive, update the archive name, the file
count, the SHA-256 digest, the DOI and the paragraph on the archives of the
preceding runs.
The text is plain prose because the Zenodo description field renders only
simple HTML; links are written in full.

---

PRC Platform Dataset 1.7.0 — release archive of run `run_20261201_01`.

An open, reproducible dataset of research works flowing through
Publish-Review-Curate (PRC) platforms. Platforms are classified by who
initiates the evaluation and described by two workflow features (whether
the service publishes the work; what the evaluation produces for it) and a
register of evidence fields. Counts are derived from the
Crossref REST API and Sciety docmaps and, for two rows, from the JOSS
catalogue and from Wikiversity with Wikidata; they are organised as
one series of yearly counts per register item. Source code, configuration,
documentation, the published tables and figures and the decision log are in
the repository https://github.com/essentia2020/prc-platform-dataset (tag of
this release).

Contents of the archive (805 ZIP members, file
`prc-platform-dataset_run_20261201_01_v1.7.0.zip`, SHA-256
59e2949c3cecf002365f04d22cf60c3a837a1ef7ec2959a19fbe5c22ca961ee1): the record files
`data/processed/records_<row_id>.csv` (one line per work record, evaluation
record and evaluation relation), `works_included.csv` (one line per work,
included or excluded, with the counting event and the exclusion reason),
`normalisation_summary.json`, `analysis_manifest.json`, the interim files
`data/interim/*`, a copy of the page manifests
`data/manifests/run_20261201_01/` and `SHA256SUMS.txt` with the digest of
each file. Raw HTTP responses are not deposited; the manifests record every
accepted page.

This archive is the snapshot of `run_20261201_01` validated by the
reproduction check S13: the stages from the stored responses to the tables
and figures are repeated offline and every file is compared by checksum
(data baseline 26fe2d2). A run id
can span documented extensions, so the release version, the baseline commit
and the archive hash identify the snapshot. The archive is no longer
identical to the one deposited for this run on 2026-12-04 under
https://doi.org/10.5281/zenodo.24815426 and to the archive of 2026-12-07
under https://doi.org/10.5281/zenodo.24916446, which remain available.
The stored responses and the requests are unchanged: no harvest was made,
and the page manifests are the same. The records and the counts of one
row differ: `pci_recommendations` was read again from the stored
responses after the correction of its selector (D-049, note of
2026-12-31), and its series holds 1,345 works to the cutoff instead of
781. Seven of the 805 members differ: two interim files, the record file
of the row, `works_included.csv`, `normalisation_summary.json`,
`analysis_manifest.json` and `SHA256SUMS.txt`. Outside the archive, the
status of one series differs: the register and the tables publish
`metaror` as a lower bound (D-064, note of 2026-12-31). The register, the
tables, the figures and the documentation changed. The archives of the preceding
runs remain available and unchanged: `run_20261102_01` under
https://doi.org/10.5281/zenodo.24015301 (its first deposit, of 2026-11-02,
under https://doi.org/10.5281/zenodo.23891928) and `run_20261027_01` under
https://doi.org/10.5281/zenodo.23812673.

Licensing. The interim and record files in this archive are derived from
Crossref metadata (made available without restriction, CC0 waiver, per
`config/sources.yaml` and
https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-metadata-license-information/),
from Sciety docmap identifiers, dates and URLs (https://sciety.org/about;
evaluation texts are not stored), from JOSS catalogue entries (DOI, title,
dates, state) and from Wikiversity page titles, Wikidata item ids and DOIs;
the terms of each source are recorded in `config/sources.yaml`. The
Creative Commons Attribution 4.0 International licence (CC BY 4.0) applies
to the compilation and to the derived fields (identifiers, intervals,
eligibility decisions, counts), not to the source metadata as such. The
code that produced the archive is under the MIT License.

Provenance. Analysis cutoff date, selected-walk policy and the `mailto`
address are in `config/run.yaml` of the tagged commit; every data-affecting
rule is a numbered decision in `docs/decisions.md`; known limits are in
`docs/limitations.md` and `data/processed/data_quality_log.csv`. The dataset
is a supplement to the seminar presentation "Crossing the chasm: the
Publish-Review-Curate model and the future of peer review" (Leiden
University, 2026;
https://www.universiteitleiden.nl/en/events/2026/09/crossing-the-chasm-the-publish-review-curate-model-and-the-future-of-peer-review).
