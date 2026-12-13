# NOAA SEFCRI 2014 archive inventory and raw-table coverage review

**Review date:** 2026-12-13  
**Repository:** `markeetox/LUPITA`, branch `main`  
**Workflow:** [NOAA SEFCRI 2014 raw archive inventory](https://github.com/markeetox/LUPITA/actions/runs/49126022719)  
**Artifact:** [sefcri-2014-raw-archive-inventory](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612)  
**NOAA accession:** 0156445, published version 3.3  
**Status:** research-only; no production or `data` export

## 1. Acquisition result

The first retry, [run #49027803548](https://github.com/markeetox/LUPITA/actions/runs/49027803548), passed its focused tests but received HTTP 200 HTML instead of a TAR archive. The HTML response identified the OAS page, which exposed the versioned TAR route.

The subsequent run, [#49126022719](https://github.com/markeetox/LUPITA/actions/runs/49126022719), used that versioned route and completed successfully. All seven focused tests passed. The archive download, inventory/extraction, and artifact upload steps all succeeded.

Acquisition facts from the workflow log and artifact manifest:

| Measure | Result |
|---|---:|
| Published archive version | 3.3 |
| Downloaded archive bytes | 19,174,705 |
| Archive SHA-256 | `8929dd2d442f2d8f0a0f3d781a83458534d850f10f9ba1b6ae4c782e3a3e4c59` |
| Archive members inventoried | 63 |
| Relevant members classified | 29 (including directory entries) |
| Files extracted | 25 |
| Extracted source bytes | 34,231,810 |
| Uploaded artifact ZIP | 7,366,763 bytes |
| Artifact SHA-256 | `f2aa48ceedeb27f7ca8d3484237483e5417535d3fadcd39a5e4421dc954e96c2` |

The original TAR archive was not retained in the artifact. The manifest records its URL, size, SHA-256, all 63 archive-member paths, extraction status, and hashes for each extracted file.

## 2. What the archive contains for SEFCRI

The complete archive-member inventory shows these four files in the SEFCRI raw-data directory:

| File | Role | SHA-256 |
|---|---|---|
| `RAW_Data/SEFCRI/SEFCRI_Boatlog_100m_2014.xlsx` | 100 m survey boatlog workbook | `0ff3c72e03d486db638d3d22b81a3d13ed4f218d2ff3231bd1179802e1285253` |
| `RAW_Data/SEFCRI/SEFCRI_boat_logs.xlsx` | SEFCRI boatlog workbook | `03f56419c05714ff8f586ba1a762106095f43d9700e6b2d51185e5cf9257f356` |
| `RAW_Data/SEFCRI/SEFCRI_Boatlog_100m_2014-boatlog_sefcri2014_100m_correct.csv` | corrected 100 m boatlog | `6f00c878b6ff606830a776fd8ff89a81faabdb224933cd73bf8df8ed19c63563` |
| `RAW_Data/SEFCRI/SEFCRI_boat_logs-boatlog_corrected.csv` | corrected intermediate boatlog | `ecb295fab37e74a2bf1eb05977782a3fce212873d32614963638bc9714ba9dce` |

The archive also contains the analysis-ready `sefcri2014_dat2.csv` (28,394,284 bytes; SHA-256 `5eac7f2c9fd736b67cdd6946b26e95545a0dfc856cea91864f44e254256fb2`) and the associated data dictionaries.

**Important coverage finding:** across all 63 members of accession version 3.3, there is no separate SEFCRI raw sample, species-observation, or substrate workbook/CSV corresponding to the raw tables we hoped would connect the fish observations to the boatlog identifiers. The SEFCRI raw directory contains boatlogs, while the species observations are available in the analysis-ready CSV.

The archive does contain raw fish sample/species/substrate materials for other survey areas, including DRTO and Florida Keys. Those are different survey programs and cannot be substituted for SEFCRI records. In particular, the DRTO workbook is not evidence about the SEFCRI PSU suffixes.

## 3. Boatlog workbook cross-check

The corrected sheet `boatlog_sefcri2014_100m_correct` in `SEFCRI_Boatlog_100m_2014.xlsx` contains 1,213 data rows. The corrected CSV also contains 1,213 rows and has the same 19 headers.

Every corrected CSV `fieldid` occurs in the workbook, and the workbook has no duplicate `fieldid` values. All 1,213 IDs are six characters. The workbook therefore corroborates the previously observed six-character construction; it does not resolve NOAA's conflicting five-character dictionary description.

A value-level comparison was also performed after sorting both sources by `fieldid` and normalizing parsed numeric/null representations: **all 19 columns match across all 1,213 rows**, not merely the identifier set. This establishes that the corrected workbook sheet and corrected CSV are value-equivalent for the published fields.

The earlier candidate join was independently checked against the archive's corrected workbook: all **605/605** distinct analysis-ready PSU/station/date keys match a boatlog site/station/date key. There are 590 keys with two A/B replicate rows and 15 with only A. For the one coordinate non-exact match (`3290U`, station 1, 2014-05-28), the analysis-ready latitude is 26.995333 and the boatlog latitude is 26.995330; the difference is 0.000003 degrees (about 0.33 m north-south), not a multi-degree discrepancy. This improves confidence in the candidate key match but still does not define H/U or prove PSU equivalence.

The boatlog fields explicitly identify `siteid`, `STATION_NR`, and `REPLICATE_CD`. The dictionary describes `REPLICATE_CD` as one of two divers in a buddy pair. None of these fields defines the H/U suffix observed in analysis-ready `PRIMARY_SAMPLE_UNIT` values.

## 4. What this resolves, and what it does not

Resolved:
- The versioned NOAA TAR route is valid and has now been acquired.
- The full archive inventory is available, not just the InPort child-record listing.
- The archive includes the analysis-ready species CSV, dictionaries, and SEFCRI boatlog workbooks/corrected CSVs.
- The final corrected boatlog workbook and CSV agree on all 1,213 `fieldid` records.

Not resolved:
- The meaning of H and U in the analysis-ready PSU identifiers.
- Why site IDs 3291, 3313, and 3900 (nine boatlog station/date keys) are absent from the analysis-ready PSU stems.
- Why NOAA's field dictionary says five-character `fieldid` when all 1,213 values in the corrected source are six characters.
- The raw SEFCRI sample/species/substrate or verification records needed to independently trace each analysis-ready record back to its underlying field sample.

The previous candidate join remains exploratory. Its 605/605 key match does not establish H/U semantics, prove PSU equivalence, or validate zero-only SSUs as biological absences.

## 5. Recommended next research step

The archive has now been checked, so the next step is not another download retry. Request the missing 2014 SEFCRI raw sample/species/substrate tables and any PSU/SSU verification or crosswalk file from the NOAA data steward, and ask for authoritative definitions of H/U and the three unmatched site IDs. The 2016 accession may help explain the general processing workflow, but it is a separate year and survey product and must not be used as a substitute for 2014 evidence.

Keep the existing analysis-ready data and all candidate joins unchanged until those questions are answered.

## 6. Guardrails

- Research-only; not production-eligible.
- No identifier normalization or H/U interpretation.
- No change to the analysis-ready CSV, species profiles, model, scoring, thresholds, or weights.
- No generated fish-presence or absence labels.
- No publication to the `data` branch.
