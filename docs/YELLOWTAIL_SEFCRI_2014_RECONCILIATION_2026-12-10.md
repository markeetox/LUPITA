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
