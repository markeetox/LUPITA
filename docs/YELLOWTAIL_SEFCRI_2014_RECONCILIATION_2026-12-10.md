# NOAA Yellowtail SEFCRI 2014 audit rerun and PSU reconciliation checkpoint

Date: 2026-12-10  
Repository: `markeetox/LUPITA`  
Branch: `main`  
Workflow: [#48441610351](https://github.com/markeetox/LUPITA/actions/runs/48441610351)  
Commit audited: `8e99507c4f573f11becf89f41fbe587023a83137`

## 1. Workflow result

The manual research-only workflow completed successfully. All job steps passed, including the focused tests, NOAA source acquisition, audit, and artifact upload. Focused tests: **11 passed**.

Artifact: `yellowtail-sefcri-2014-audit`  
Artifact ID: `16352107440`  
Artifact size: 1,969,923 bytes  
Artifact SHA-256: `ad79498037d245ca99f1277d9c06ac5fd557bc0bfa78a2d597cdd1a17396a4d6`

The ZIP contains six files: the NOAA species dictionary, source-download manifest, full NOAA CSV, audit JSON, extracted Yellowtail rows, and SSU status CSV. The ZIP hash matches the digest reported by GitHub Actions.

Source CSV SHA-256: `5eac7f2c9fd736b67cdd6946b4b26e95545a0dfc856cea91864f44e254256fb2`  
Species dictionary SHA-256: `b3fce94c142c1c907e5dde41b1e86e2ba9cdb56ab0f4d672457ac0021010c037`

The downloaded source hashes match the previous successful audit. This rerun validates the revised metric schema and interpretation fields against the same NOAA source snapshot.

## 2. Reproduced audit counts

| Measure | Result |
|---|---:|
| Source rows | 287,786 |
| Region / year | SEFCRI / 2014 |
| Yellowtail rows | 1,062 |
| Positive NUM rows | 509 |
| NUM=0 rows | 553 |
| Missing/unknown target NUM rows | 0 |
| Exact duplicate source rows | 0 |
| Distinct SSU keys | 605 |
| Distinct PSU identifier strings | 339 |
| SSUs with positive Yellowtail records | 156 |
| Zero-only SSUs | 449 |
| Positive SSUs also containing zero rows | 92 |
| Zero rows inside positive SSUs | 93 |
| Sum of NUM values | 481.0 |

The extracted Yellowtail rows and SSU status file were independently recounted from the artifact and agree with the JSON summary. The 481.0 sum is not a raw fish total or population estimate because NOAA's analysis-ready process averages replicate samples at SSU.

The 553 zero rows are not 553 independent negative samples. Ninety-two SSUs contain both positive and zero rows. The 449 zero-only SSUs remain candidate surveyed non-detections, not validated absence labels. NOAA's parent RVC lineage says analysis-ready files average replicates at the SSU and add zeros for calculations. Missing rows remain unknown.

## 3. Additional PSU identifier diagnostics

The 605-row SSU status file contains 339 distinct literal `PRIMARY_SAMPLE_UNIT` strings. The identifiers are not all numeric strings, despite the InPort field description calling the field numeric:

- 304 identifiers end in `U`.
- 35 identifiers end in `H`.
- Removing the final character yields 305 distinct numeric stems.
- 34 numeric stems occur in both an `H` and a `U` form.
- One `H`-suffixed stem has no matching `U` identifier.

These are string-pattern diagnostics only. No authoritative source located so far explains the `H`/`U` suffixes. Do not strip the suffixes, merge identifiers, or treat the 305 numeric stems as the official PSU count without a source definition. The fact that 305 is closer to 308 is not evidence that it is the correct denominator.

NOAA InPort defines `STATION_NR` as the SSU within a PSU, and latitude/longitude/depth as SSU-level attributes. It describes `NUM` as the number of individuals of a given species and length observed in an SSU: https://www.fisheries.noaa.gov/inport/item/66420

## 4. Why the published site counts are not yet reconciled

Three different counts now need to be kept distinct:

1. **339 literal PSU identifiers** in the downloaded `sefcri2014_dat2.csv`.
2. **320 SEFCRI sites** in the NOAA NCEI accession 0156445 abstract, which describes the 2014 NCRMP Florida Reef Tract mission: https://www.fisheries.noaa.gov/inport/item/35417
3. **308 sampled PSUs in 2014** in the SEFCRI 2012–2016 partner-agency baseline report. Its annual table gives 308 for 2014, and its methods describe the PSU/SSU design: https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf

The 308 figure belongs to the five-year SEFCRI partner-agency baseline report. The 320 figure belongs to the broader NOAA 2014 NCRMP accession summary. They are not automatically interchangeable counts. The CSV's 339 literal identifiers exceed both figures. The available metadata does not yet explain whether this comes from scope, source-version, site inclusion, identifier encoding, or another documented distinction.

The NOAA accession also catalogs a separate sampling-points file, described as one longitude/latitude point per line: https://www.fisheries.noaa.gov/inport/item/66421. Its relationship to the 320-site abstract and to the 339 CSV identifiers has not yet been validated.

## 5. Current decision

- Keep the Yellowtail audit research-only.
- Do not use the 605 SSUs as a validated detection/non-detection denominator yet.
- Do not convert the 449 zero-only SSUs into approved absence labels.
- Do not strip or merge `H`/`U` PSU identifiers.
- Do not create fish-location geometry or compare these reef observations to inshore flats, beaches, or recreational catch.
- No species profiles, factors, weights, gates, scoring, predictions, source configuration, API behavior, or `data` branch exports changed.

## 6. Next research steps

1. Inspect the NOAA 2014 sampling-points file and the accession's journal/boat-log/source tables, if accessible, to determine how the 320-site mission count maps to the analysis-ready PSU identifiers.
2. Locate the source dictionary or documentation that defines the `H` and `U` suffixes. Do not infer their meaning from the letters.
3. Reconcile site counts at the same level of scope: NOAA NCRMP accession versus the SEFCRI partner-agency baseline report. Document the differences rather than forcing a single count.
4. Verify survey completion and the zero-fill denominator at SSU/species/length level before approving zero-only SSUs as surveyed non-detections.
5. Only after those gates, prepare the research-only Yellowtail evidence note. Keep it separate from Bonefish, Permit, Snook, and Tarpon evidence streams.

**Interpretation status:** extraction reproducible; PSU/site denominator unresolved; zero-only SSU validation unresolved; production eligibility false.


## 7. NOAA site-crosswalk sources located and diagnostic added

A further metadata review located the official corrected 2014 SEFCRI 100 m boat-log table (InPort item 37118). NOAA describes it as containing divers, sampling locations, time and site IDs from Miami to North Martin County. Its documented fields include:

- `siteid`: four-digit site ID referring to a randomly allocated grid.
- `STATION_NR`: station number (stage) in the two-stage survey design.
- `fieldid`: five-character field ID composed of site ID, station and replicate.
- Latitude/longitude at the sampling location, date, replicate, diver and comments.

NOAA's item notes that `SEFCRI_boat_logs-boatlog_corrected.csv` is an intermediate processing version of the corrected 100 m boat-log table. The crosswalk diagnostic therefore targets the corrected 100 m table first. Metadata: https://www.fisheries.noaa.gov/inport/item/37118

Additional accession sources located:

- Sampling-point inventory, InPort item 66421: https://www.fisheries.noaa.gov/inport/item/66421. NOAA describes one longitude/latitude pair per line, longitude first. The documented format does not provide a site ID, so line order will not be treated as a PSU crosswalk.
- Accession journal, InPort item 66423: https://www.fisheries.noaa.gov/inport/item/66423. It records interactions with NCEI about the accession and may document version or processing history.
- STRAT dictionary, InPort item 37076: https://www.fisheries.noaa.gov/inport/item/37076.
- Raw fish-sample dictionary, InPort item 66382: https://www.fisheries.noaa.gov/inport/item/66382.

Implemented a research-only acquisition and diagnostic script, `scripts/audit_sefcri_yellowtail_site_crosswalk.py`, with focused tests in `tests/test_audit_sefcri_yellowtail_site_crosswalk.py`. The manual workflow now downloads and preserves these source files, inventories the boat-log and sampling-point records, and tests one explicitly provisional candidate join: numeric H/U PSU stem = NOAA four-digit `siteid`, plus exact station and date. It reports coordinate differences for candidate matches. The diagnostic preserves four-digit site IDs (including leading zeros) and does not rewrite, merge, or canonicalize any PSU identifiers.

The candidate join is not an authoritative crosswalk. A successful match would still need review of NOAA source definitions, field IDs, replicate structure, and coordinate agreement. The H/U suffix meaning remains unknown. The sampling-points file is treated only as a coordinate inventory, not as an ID-bearing table.

**Validation state:** source-acquisition/crosswalk workflow extension and tests have been committed; the next manual workflow run must produce the source hashes, actual row counts, candidate-match metrics and logs. No actual boat-log or sampling-point rows have yet been inspected in this session because direct downloads were inaccessible here. Until the artifact is reviewed, the 308/320/339 discrepancy and zero-only SSU validation remain unresolved. No production/model changes or `data` exports.


## 8. Run #48446802769: source connection failure and retry hardening

Manual run: https://github.com/markeetox/LUPITA/actions/runs/48446802769

- Focused tests passed: 17/17.
- Existing Yellowtail source audit completed successfully and reproduced the prior metrics: 287,786 source rows; 1,062 Yellowtail rows; 509 positive rows; 553 explicit-zero rows; 339 literal PSU IDs; 605 SSUs; 156 positive-observation SSUs; 449 zero-only SSUs; 92 SSUs containing both positive and zero rows.
- The new site-crosswalk step failed on its first NOAA source request with a RemoteDisconnected / requests ConnectionError. The log shows the remote server closed the connection before a response; this is a transport failure, not a schema or crosswalk result.
- GitHub uploaded artifact 16354652524, but it contains only the original six Yellowtail audit files. It contains no downloaded boat log, point inventory, dictionaries, journal, or crosswalk diagnostic. Its SHA-256 is c4490f5c806e619a87c5f96b8b9fd1652817a46237537a17c28b54a12aa0eeaa.

The failed request used NOAA's official InPort 37118 download URL for the corrected 2014 SEFCRI 100 m boat log. NOAA's InPort record documents siteid as a four-digit randomly allocated grid ID, STATION_NR as the stage/station in a two-stage design, and fieldid as site + station + replicate. NOAA's metadata confirms the boat-log download URL and notes that a separate SEFCRI_boat_logs-boatlog_corrected.csv is an intermediate processing version. The sampling-point file's official record documents longitude-first coordinate pairs, one point per line. Journal and raw sample dictionary URLs are also listed in NOAA InPort metadata.

Hardening committed after the failed run: the crosswalk downloader now uses a persistent session with bounded retries for connection/read failures and HTTP 429/5xx responses, exponential backoff, and a descriptive User-Agent. A regression test checks that retry policy. This is a transport resilience fix only; no source data, identifier semantics, model logic, or production eligibility changed.

**Next validation:** let push-triggered focused/full Python CI complete, then manually rerun the South Florida Yellowtail SEFCRI audit. The retry policy must first pass CI; the next manual artifact must include source downloads and the JSON diagnostic before any crosswalk interpretation is attempted. Keep the 308/320/339 discrepancy and zero-only SSU validation unresolved until that artifact is inspected.


## 9. Run #48571458936: crosswalk input schema check defect

Manual run: https://github.com/markeetox/LUPITA/actions/runs/48571458936

- Focused tests passed: 18/18.
- The original Yellowtail audit completed and reproduced its previous counts.
- The NOAA source downloads progressed far enough for the crosswalk script to begin loading the Yellowtail sample-status CSV. The crosswalk then failed before diagnostics because `load_target_samples()` compared uppercase required field names against a header map whose keys had already been case-folded to lowercase.
- This was an internal schema-validation bug, not a NOAA transport failure and not evidence about the candidate crosswalk.
- Artifact 16418401373 was uploaded (2,092,446 bytes; SHA-256 `077d9406c546633381e7a7776230ec3c75eb0bff4a7ab1a3aad3e5dcc5505c26`). It includes the audit output and acquired source files, but no completed crosswalk diagnostic JSON.

Fix committed to `main`: `1963ae401d1628405a1ca910076f9e642f79fd80` changes the required header set to lowercase, matching `normalized_columns()`. Regression test commit: `711e1afe4f840f73c59b09eb8b06d949480bf9ec`, which exercises the uppercase NOAA-produced status CSV header. Await push-triggered validation before another manual acquisition run. No PSU normalization, crosswalk acceptance, model changes, or data export occurred.


## 10. Push-validation failure #48574026402 / #48574026526 and fixture correction

The push-triggered focused audit workflow [#48574026402](https://github.com/markeetox/LUPITA/actions/runs/48574026402) and full Python CI [#48574026526](https://github.com/markeetox/LUPITA/actions/runs/48574026526) both failed at the newly added uppercase-header regression test. The fixture used literal escaped backslash-n sequences, not actual newlines, so the test CSV header was malformed and `load_target_samples()` reported `lon_degrees` missing. Results were 18 passed / 1 failed in the focused suite and 537 passed / 1 failed in full CI. Corrected the fixture in commit [7cecdb3](https://github.com/markeetox/LUPITA/commit/7cecdb39661afc7278a2962b94602cd5444a3db6). This does not indicate a NOAA source, transport, or production parser failure. Await fresh push validation; only after both workflows pass should the manual source-acquisition workflow be run again. No crosswalk diagnostic was generated by these push runs, and no source/model/data export changes occurred.


## 11. Push validation after fixture correction

The corrected fixture commit `7cecdb39661afc7278a2962b94602cd5444a3db6` passed both push-triggered validations:

- Full Python CI [#48574458942](https://github.com/markeetox/LUPITA/actions/runs/48574458942): **538 passed, 0 failed, 115 warnings**.
- Focused Yellowtail/site-crosswalk workflow [#48574458932](https://github.com/markeetox/LUPITA/actions/runs/48574458932): **19 focused tests passed**.

The full CI species-profile audit inspected 130 profiles: 130 structurally valid, 0 model compatibility issues, 130 needing research or model rebuilding. Artifact 16419700363 is a general species-profile audit and does not contain Yellowtail crosswalk results.

Inspection of `.github/workflows/south-florida-species-data-audit.yml` confirms NOAA data acquisition, crosswalk diagnostics and the research artifact upload are conditional on `github.event_name == 'workflow_dispatch'`; they are intentionally skipped on push. The next required step is a manual dispatch of the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). Then inspect the uploaded artifact and verify source inventory, candidate key matches and coordinate deltas. No new NOAA crosswalk data or diagnostic JSON exists from these push runs. No production/model behavior, PSU normalization or `data` export changed.

## 12. Manual run #48575334204: source artifact inspected and candidate crosswalk quantified

Manual workflow: [#48575334204](https://github.com/markeetox/LUPITA/actions/runs/48575334204)  
Commit audited: `f7868807f82b7d977a5bcf29b98a1ae710acf74a`  
Artifact: `yellowtail-sefcri-2014-audit`, ID `16418584015`, 2,094,468 bytes  
Artifact SHA-256: `c3de586282aac646031abb865210b9f059b67d79d072779d48763aa0628277dc`

All workflow steps completed successfully. The 19 focused tests passed. The artifact contains 12 files: the Yellowtail audit outputs, the five downloaded NOAA crosswalk sources, the crosswalk diagnostics JSON, and source manifest.

### 12.1 Reproduced source inventory

| Source | Rows / size | SHA-256 |
|---|---:|---|
| Analysis-ready SEFCRI CSV | 28,394,284 bytes | `5eac7f2c9fd736b67cdd6946b4b26e95545a0dfc856cea91864f44e254256fb2` |
| Corrected 2014 SEFCRI boatlog | 1,213 rows / 104,188 bytes | `6f00c878b6ff606830a776fd8ff89a81faabdb224933cd73bf8df8ed19c63563` |
| Accession sampling-point inventory | 287,870 coordinate lines / 5,955,077 bytes | `e545390c4c9c53f49c79aedc1e2e3af2e2c648ad2e4f879d57d944a96f5c0974` |
| Accession journal | 8,886 bytes | `9dd5d2a51477da08a5c68879dba112989976120cf3ffb46fcbb4b5c85215b3db` |
| Raw fish-sample dictionary | 1,695 bytes | `d9881ce2b36452907bda485444faf885d01f28ca800b79472d3019f0d4d8870d` |
| STRAT dictionary | 1,484 bytes | `14ae02e085c740ffe3758e8fd8d999c935cd8855150ec7e0a6dad626dce6533b` |
| Species dictionary | 21,633 bytes | `b3fce94c142c1c907e5dde41b1e86e2ba9cdb56ab0f4d672457ac0021010c037` |

The sampling-point inventory contains 824 unique coordinate pairs and 287,046 duplicate coordinate rows. All 287,870 parsed points fall within the accession's South Florida bounds; no malformed coordinate lines were found. NOAA documents this file as a coordinate inventory, not an ID-bearing crosswalk, so line order remains unusable as a PSU key.

The accession journal explicitly states that version 3.3 replaced `sefcri2014_dat1.csv` with `sefcri2014_dat2.csv` because the earlier file had a processing issue. The downloaded analysis-ready CSV is the revised v3.3 file. This version history must remain attached to interpretations of the analysis-ready data.

### 12.2 Candidate join results

The diagnostic tests this candidate key only:

`numeric stem of PRIMARY_SAMPLE_UNIT = boatlog siteid` + exact `STATION_NR` + exact calendar date.

| Measure | Result |
|---|---:|
| Analysis-ready target SSU rows | 605 |
| Target rows with H/U numeric stem | 605 |
| Target rows matching a candidate boatlog key | 605 |
| Target rows unmatched | 0 |
| Distinct literal PSU strings matched | 339 |
| Distinct numeric stems | 305 |
| Boatlog rows | 1,213 |
| Distinct boatlog site IDs | 308 |
| Unique boatlog site/station/date keys | 614 |
| Unique boatlog field IDs | 1,213 |

Every target SSU has a candidate key match. However, the boatlog key is not one-to-one at the row level because it contains diver replicates:

- 590 of the 605 target keys have two boatlog candidates, replicates A and B.
- 15 target keys have one candidate, replicate A.
- Across the complete boatlog, 599 site/station/date keys have A/B and 15 have A only.
- The 605 target keys therefore resolve to 1,195 candidate boatlog rows, not 605 unique boatlog rows.

This matters because a key hit is not itself a unique sample-row linkage. The diagnostic was expanded to inspect every candidate replicate rather than comparing only the nearest coordinate.

### 12.3 Coordinate agreement across all candidate replicates

For 604 of 605 target SSUs, every candidate boatlog replicate has exactly the same latitude/longitude as the analysis-ready SSU. The only exception is `3290U`: both boatlog replicate candidates differ from the analysis-ready coordinate by 0.000003 degrees. This is a very small discrepancy, but it is retained rather than silently rounded away.

The earlier nearest-candidate-only result reported a maximum of 0.000003 degrees. The replicate-aware check confirms that the discrepancy is not hidden by selecting one of two candidates: the same one SSU differs for both A and B.

### 12.4 The 308 / 305 / 339 count relationship

The boatlog contains **308 distinct four-digit site IDs**, which numerically matches the **308 sampled PSUs** reported for 2014 in the SEFCRI 2012–2016 partner-agency report. All 305 numeric stems found in the analysis-ready file appear in the boatlog. Three boatlog site IDs do not appear among the target numeric stems:

- `3291`
- `3313`
- `3900`

The boatlog contains nine site/station/date keys without a corresponding target SSU:

| Site ID | Station | Date |
|---|---:|---|
| 3057 | 2 | 2014-08-11 |
| 3102 | 1 | 2014-08-15 |
| 3149 | 2 | 2014-10-20 |
| 3291 | 1 | 2014-10-21 |
| 3291 | 2 | 2014-10-21 |
| 3313 | 1 | 2014-08-29 |
| 3313 | 2 | 2014-08-29 |
| 3900 | 1 | 2014-09-16 |
| 3900 | 2 | 2014-09-16 |

This narrows the count discrepancy but does not explain why the analysis-ready file omits these nine boatlog keys or why the accession abstract reports 320 SEFCRI sites. The 308 boatlog site IDs are consistent with the 308 sampled-PSU figure, but the 305 analysis-ready stems and 339 literal identifiers still need a source-backed explanation. Do not assume the three boatlog-only sites are failed surveys, excluded sites, or zero-detection sites.

### 12.5 H/U suffix pattern

The analysis-ready table has 339 literal PSU strings and 305 numeric stems. Thirty-four stems have both H and U forms. Each of these 34 paired stems has exactly one target SSU record per suffix, on the same date, with different station numbers:

| H station | U station | Paired stems |
|---:|---:|---:|
| 2 | 1 | 29 |
| 1 | 2 | 5 |

This pattern is consistent across all 34 pairs, but it does not establish what H or U means. The strings must remain intact. Do not strip suffixes, merge PSU identifiers, or claim that the two literal identifiers are equivalent PSUs without an authoritative definition.

### 12.6 Boatlog field-ID metadata discrepancy

NOAA InPort item 37118 describes `fieldid` as a five-character identifier composed of site ID, station and replicate. In the downloaded corrected boatlog:

- All 1,213 field IDs are six characters.
- All 1,213 values match the observed concatenation of four-digit `siteid` + `STATION_NR` + `REPLICATE_CD`.
- Replicate codes are A for 614 rows and B for 599 rows.

This is a discrepancy between the published field description and the actual file structure. The downloaded values are preserved as supplied; the audit does not rewrite them.

The 2009 multi-agency RVC protocol separately documents `PRIMARY_SAMPLE_UNIT` as a four-character field, with separate one-character `STATION_CD` and `REPLICATE_CD` fields. This is useful historical schema context, not proof of the 2014 H/U suffix semantics: https://repository.library.noaa.gov/view/noaa/546/noaa_546_DS1.pdf

### 12.7 What is and is not resolved

**Supported now:**
- The 605 target SSU keys all have candidate boatlog key matches under the stated numeric-stem/station/date rule.
- Candidate multiplicity is known and is dominated by A/B diver replicates.
- Coordinate agreement is extremely close across all candidate replicates.
- The boatlog has 308 distinct site IDs, matching the published 308 sampled-PSU figure.
- The 34 paired H/U stems have a consistent same-date/different-station pattern.
- The source journal documents the v3.3 analysis-ready file replacement.

**Still unresolved:**
- The authoritative meaning of H and U.
- Why 339 literal identifiers reduce to 305 stems.
- Why three boatlog site IDs and nine boatlog station/date keys have no analysis-ready target SSU.
- How the 308 sampled-PSU count relates to the broader 320-site accession abstract.
- Whether zero-only SSUs can be validated as completed surveyed non-detections.

The accession's published child-item inventory lists the corrected SEFCRI boatlog and generic raw fish dictionaries, but does not list a separate SEFCRI 2014 raw sample/species/substrate table comparable to the raw DRTO sample tables. That limits the available direct raw-record route for resolving suffix semantics from this accession package.

### 12.8 Code follow-up and decision

Expanded `scripts/audit_sefcri_yellowtail_site_crosswalk.py` to report candidate key multiplicity, all replicate coordinate deltas, H/U pair patterns, boatlog keys/site IDs without target SSUs, and actual field-ID component structure. Added regression tests for each new diagnostic. Commits:

- `7c8363fbf7e1e8d5ab542a632688102cf92c94b9`
- `9d8119ccb8bd25064975b28135e6dddbbc2b76cb`
- `1350fccf6a3e0647f9b5301cd0391a7c39a3e69e`

Await push-triggered focused and full CI. Once green, manually rerun the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) to generate the expanded diagnostics from a fresh NOAA acquisition.

**Decision remains research-only:** no H/U suffix interpretation, no PSU normalization or merging, no zero-only SSU absence labels, no production model/scoring/prediction changes, no fish-location geometry, and no `data` branch export.



## 13. Intermediate versus final corrected boatlog comparison (implemented; acquisition pending)

NOAA InPort item 37108 describes the intermediate SEFCRI boatlog as a processing version of the final corrected 100 m boatlog. The audit now downloads both files independently and preserves them under distinct source filenames. The manifest records separate byte counts, content types and SHA-256 hashes.

The new comparator inventories actual row counts and headers. If both versions expose fieldid, it reports exact shared/unique field-ID counts and compares common-column values for unique shared IDs. It reports changed fields and a bounded set of examples. If either schema lacks fieldid, it falls back to schema/row inventory rather than inventing a join. No field-ID parsing, site/station/replicate reconstruction, row-order matching, or authoritative-version selection is performed.

**Pending:** CI validation and a fresh manual NOAA acquisition. The actual intermediate file contents have not yet been inspected in this session; no claims are made about whether the nine unmatched keys or three site IDs appear in that version. Existing crosswalk and all production/data-export guardrails remain unchanged.

## 13. 2026-12-11 | NOAA identifier reconciliation: authoritative definitions and remaining gaps

Research was expanded using the uploaded artifact from manual workflow [#48687723902](https://github.com/markeetox/LUPITA/actions/runs/48687723902), artifact ID `16476815390`, plus NOAA InPort metadata and the SEFCRI 2012–2016 methods report.

### 13.1 What NOAA actually defines

The NOAA InPort record for the 2014 analysis-ready table (item 66420) defines:
- `PRIMARY_SAMPLE_UNIT`: primary sampling unit.
- `STATION_NR`: secondary sampling unit within a primary sampling unit.
- `LAT_DEGREES`, `LON_DEGREES`, and `DEPTH`: SSU-level attributes.
- `NUM`: number of individuals of a given species and length observed in an SSU.

Source: https://www.fisheries.noaa.gov/inport/item/66420

The corrected 2014 boatlog (item 37118) defines:
- `siteid`: four-digit site ID referring to a randomly allocated grid.
- `STATION_NR`: station/stage number in a two-stage survey design.
- `REPLICATE_CD`: diver number for one of two divers in a buddy pair; allowed values include A, B, and rarely C.
- `fieldid`: described as a five-character concatenation of site ID, station and replicate.

Source: https://www.fisheries.noaa.gov/inport/item/37118

The intermediate boatlog (item 37108) repeats the five-character `fieldid` description and says it is an intermediate processing version of the corrected 100 m boatlog. Its download was unavailable in the latest cached run, so no intermediate/final file comparison is available.

Source: https://www.fisheries.noaa.gov/inport/item/37108

The 2018 SEFCRI analysis-ready table metadata (item 66509) describes `PRIMARY_SAMPLE_UNIT` as **Character**, while the 2014 table metadata (item 66420) calls it **Numeric**. This is a schema-description contrast only. The 2018 metadata still does not define the 2014 H/U suffixes.

Source: https://www.fisheries.noaa.gov/inport/item/66509

### 13.2 The six-character fieldid discrepancy is confirmed

In the supplied final corrected 2014 boatlog:
- 1,213 rows were examined.
- All 1,213 `fieldid` values have six characters.
- All 1,213 equal the concatenation of the four-character `siteid`, one-character `STATION_NR`, and one-character `REPLICATE_CD`.
- There are 614 unique site/station/date keys, with 599 keys having A/B diver records and 15 keys having only A.
- No duplicate `fieldid` values were found.

The NOAA metadata description says five characters, but the observed six-character structure is internally consistent with the actual columns. Do not truncate, rewrite, or use a five-character assumption in a join. Preserve the raw field and its components separately.

### 13.3 H/U suffix: still unresolved

The artifact's analysis-ready data contains:
- 339 distinct literal `PRIMARY_SAMPLE_UNIT` strings: 304 ending in U and 35 ending in H.
- 305 distinct numeric stems after removing the final letter.
- 34 stems with both H and U forms; each pair occurs on the same date and has different station numbers.
- 29 paired stems have H at station 2 and U at station 1; five have H at station 1 and U at station 2.
- One H-suffixed stem has no U counterpart.

The SEFCRI methods report explains the two-stage sampling structure: 100 m grid cells are PSUs/sites; each PSU is divided into four 50 × 50 m cells; two SSUs are selected; the SSU is the diver sampling location. This explains why station number is meaningful within a PSU, but it does **not** define H or U.

Source: https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf

No authoritative source located in this review defines H/U. The suffixes must remain literal parts of the identifiers. Do not strip them, merge H/U pairs, infer habitat classes from them, or promote the 305 numeric stems as a corrected PSU denominator.

### 13.4 Three boatlog site IDs absent from the analysis-ready table

The final boatlog has 308 distinct four-digit `siteid` values. The 2012–2016 SEFCRI report also states that 308 PSUs/sites were sampled in 2014. The analysis-ready table contains only 305 distinct numeric stems, leaving three boatlog site IDs with no corresponding PSU stem in the analysis-ready table:

| siteid | Date | Stations | Boatlog map habitat | Notes |
|---|---|---|---|---|
| 3291 | 2014-10-21 | 1, 2 | SAND | Both stations have boatlog records; mapped habitat is unconsolidated sediment. |
| 3313 | 2014-08-29 | 1, 2 | DPRC | Both stations have boatlog records; no corresponding analysis-ready PSU stem. |
| 3900 | 2014-09-16 | 1, 2 | DPRC | Station 1 has the comment “REPEAT WITH FWC”; station 2 comment is blank. |

These observations do not explain why the sites are absent from the analysis-ready data. In particular, the comment on site 3900 is not enough to conclude that the site was a duplicate, excluded, or otherwise invalid. Site 3291's SAND map-habitat code is not proof of why it was omitted. The two DPRC sites are also unexplained.

The 308 boatlog site IDs and 308 report-level sampled sites agree as counts, but this does not reconcile the three site IDs absent from the analysis-ready table. Keep the 320-site figure from the broader NOAA accession abstract as a separate scope/count until NOAA clarifies its denominator.

### 13.5 Raw SEFCRI files are referenced inside the archive, despite missing child records

The 2014 InPort hierarchy does not list individual SEFCRI raw fish sample/species/substrate tables as child records. However, the accession's own `journal.txt` (included in the recovered source artifact) explicitly describes:

`DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/`

as the directory containing raw data collected in the Southeast Florida Coral Reef Initiative region. The journal says those files were preserved in their original format in the earlier archive description and converted to archival file format in the later package description. Therefore, the earlier conclusion that the 2014 accession has no SEFCRI raw tables was too strong: the files may be present inside the complete 115.736 MB version 3.3 archive even though they are not separately represented as InPort child records.

The recovered workflow artifact contains the journal and selected dictionaries, not the complete archive or the contents of this raw directory. We have not yet confirmed the exact filenames, schemas, row counts, or whether the raw tables contain the records needed to resolve H/U and the three unmatched sites.

Sources:
- 2014 accession InPort record and archive package: https://www.fisheries.noaa.gov/inport/item/35417
- Accession journal, archive version 3.3: included in the recovered run #48687723902 artifact.
- InPort hierarchy: https://www.fisheries.noaa.gov/inport/hierarchy/1631/details?select=1631

A related but separate lead exists in the 2016 fish accession 0169400. Its published raw SEFCRI directory lists sample, species, substrate, boatlog, and three `verify_4_psu` files. The 2016 metadata says raw and verification datasets were used to create the analysis-ready datasets and recommends that users interested in raw data contact the submitter before using them. This is a different survey year and cannot define 2014 identifiers by itself, but it may help us understand the provider's verification workflow. The 2014 accession identifies Jeremiah Blondeau as data steward and point of contact.

Sources:
- 2016 fish accession: https://www.fisheries.noaa.gov/inport/item/66424
- 2016 raw SEFCRI directory inventory: https://www.fisheries.noaa.gov/inport/item/66445
- 2014 data steward/contact: https://www.fisheries.noaa.gov/inport/item/35417

### 13.6 Current reconciliation decision and next action

- The candidate crosswalk remains exploratory: 605/605 SSU keys match by numeric stem + station + date, but this is not approval to merge PSU identifiers.
- H/U meanings remain unknown; identifiers stay literal.
- The six-character `fieldid` observation is recorded without rewriting NOAA's source.
- The three missing site IDs remain unresolved, not assumed to be invalid or unsampled.
- Zero-only SSUs remain unvalidated non-detections, not confirmed absences.
- No species profiles, production model inputs, factors, weights, scoring, predictions, APIs, or `data` branch exports changed.

**Next step:** manually dispatch the new [NOAA SEFCRI 2014 raw archive inventory workflow](https://github.com/markeetox/LUPITA/actions/workflows/noaa-sefcri-2014-raw-archive.yml). It downloads the published 0156445 version 3.3 archive, inventories its members, and selectively extracts the SEFCRI raw directory plus fish data dictionaries and relevant original source files. It records archive and extracted-file hashes and does not modify the analysis-ready CSV, production inputs, or the `data` branch. After inspecting the artifact, determine whether raw sample/species/substrate/verification rows provide an authoritative link for H/U or the three unmatched sites. If the archive still lacks the needed evidence, ask the NOAA data steward for the original verification/crosswalk documentation.

**Interpretation status:** candidate join reproducible; site count partially reconciled; archive raw-data availability newly identified but not yet inspected; H/U semantics unresolved; three site omissions unresolved; zero-only SSU validation unresolved; production eligibility false.

## 14. 2026-12-11 | Raw archive inventory workflow implemented and validated

Added a dedicated manual-only acquisition path for the complete 2014 NCEI accession archive:
- Script: `scripts/audit_sefcri_2014_raw_archive.py`
- Tests: `tests/test_audit_sefcri_2014_raw_archive.py`
- Workflow: `.github/workflows/noaa-sefcri-2014-raw-archive.yml`

The workflow downloads the published accession 0156445 version 3.3 archive (115.736 MB), inventories archive members, and selectively extracts the SEFCRI raw-data directory plus relevant fish dictionaries and original source files. It records the archive SHA-256 and per-file hashes, applies download/extraction size limits, rejects unsafe paths, skips links, and does not modify the analysis-ready CSV, production model inputs, or `data` branch. The full archive itself is not retained in the artifact; extracted source files and the inventory manifest are.

Validation:
- Focused workflow push run [#48695897598](https://github.com/markeetox/LUPITA/actions/runs/48695897598): **4 tests passed**. The archive-download step was correctly skipped because this was a push event.
- Full Python CI [#48695890950](https://github.com/markeetox/LUPITA/actions/runs/48695890950): **553 passed, 0 failed, 115 warnings**.
- Earlier script-only push CI [#48695887071](https://github.com/markeetox/LUPITA/actions/runs/48695887071): 549 passed, 0 failed, 115 warnings.

The manual archive acquisition has **not** been dispatched. The next step is to open the workflow and manually run it once, then inspect the uploaded archive inventory and extracted SEFCRI raw files. No new 2014 raw sample/species records have been inspected yet; H/U semantics and the three unmatched site IDs remain unresolved.
