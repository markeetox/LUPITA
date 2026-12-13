## 2026-12-13 | Five 2014 H/U reverse-pattern sites identified

Reopened the original 2014 crosswalk artifact [16418584015](https://github.com/markeetox/LUPITA/actions/runs/48575334204/artifacts/16418584015) and identified all five paired stems where H is station 1 and U is station 2: 3048 (2014-08-07), 3052 (2014-06-10), 3115 (2014-05-07), 3266 (2014-06-12), and 3277 (2014-07-11). All five have A/B boatlog rows at both stations and exact analysis-ready site/station/date matches. They are not missing candidate joins. Site 3052 has different mapped habitat codes between stations (CPSH/RGSH); the other four have the same mapped habitat at both stations. Site 3115 has a training-diver comment on both stations; 3277 has a high-current/low-visibility comment on both. These are context, not explanations for H/U assignment.

Added the exact site/date/habitat/comment evidence to the 2014 dictionary review and 2016 process audit. The five cases remain unexplained; do not swap H/U, infer meanings from habitat/comments, or normalize PSU identifiers. No production/model/scoring/data export changes.

## 2026-12-13 | 2016 SEFCRI verification chain inspected; H/U suffix assignment located

Manual workflow [#49129316822](https://github.com/markeetox/LUPITA/actions/runs/49129316822) succeeded: 7/7 focused tests passed, NOAA accession 0169400 v2.2 was acquired, 125 archive members were inventoried, and 28 files were extracted. Artifact [16682202647](https://github.com/markeetox/LUPITA/actions/runs/49129316822/artifacts/16682202647); archive SHA-256 `d595444a2ca30c1bd36f7ee9bd35fec9849aa5823d5004899e24c59a2bb06172`.

The 2016 package contains 1,140 corrected boatlog rows, 1,140 sample rows, 1,140 substrate rows, 22,425 species rows, and three 1,140-row PSU-verification/import stages. Sample and boatlog `fieldid` sets match exactly; sample and substrate `MASTER_SAMPLE_CD` keys match exactly; every species-table sample key belongs to the sample table.

The three verification stages show the assignment path: initial `verify_4_psu`, corrected `verify_4_psu_corrected`, then `verify_psu_import`. The initial `mod` is U for all rows. The corrected file changes 38 rows to H, representing A/B replicates at station 2 for 19 sites. The import file constructs `PRIMARY_SAMPLE_UNIT` from `siteid` + `mod`, producing 19 H-coded PSUs and 285 U-coded PSUs (19 sites have both; 266 have U only). The metadata does not define what H/U stand for. This is a concrete 2016 process analogue, not proof of 2014 rules.

The 2016 raw species table has no zero individual-count rows, while the analysis-ready CSV contains 138,608 `NUM=0` rows. This confirms the distinction between raw observation rows and the analysis-ready zero-valued layer; it does not independently validate 2014 zero-only SSUs as absences. NOAA's 2016 metadata describes four QA stages: observer training, immediate diver datasheet cross-checks, datasheet/database review, and final statistical checks. NOAA explicitly notes data/protocols are year-specific.

Updated the 2014 dictionary review with the comparison limits and added [the full 2016 process audit](SEFCRI_2016_PROCESS_AUDIT_2026-12-13.md). Next: compare the 2014 34 H/U paired stems to the 2016 pattern, isolate the five reverse cases, and continue looking for a public 2014 verification/correction layer. No H/U labels are expanded or normalized; no 2014 data, production logic, model, scoring, or `data` export changed.

## 2026-12-13 | Separate-year 2016 SEFCRI process archive workflow prepared

NOAA InPort accession 0169400 describes a 2016 Florida reef fish dataset with analysis-ready, boatlog/station, and raw QA/QC'd sample data products. Its SEFCRI raw directory lists sample, species, substrate, boatlog, and three PSU-verification files. The metadata also documents four QA stages: observer training, diver cross-checks immediately after dives, diver/reviewer comparison of datasheets with database entries, and statistical checks before distribution. This is 2016 process evidence only; it does not define 2014 H/U identifiers or replace missing 2014 raw observations.

Added a separate manual-only inventory workflow and bounded extractor for accession 0169400 version 2.2. It uses the published archive name and the versioned NCEI download-route pattern validated on the 2014 accession; if NCEI returns an OAS HTML page rather than a TAR, the workflow retains bounded diagnostics and fails safely. The extractor selects SEFCRI raw files and data dictionaries, hashes extracted sources, and leaves all analysis-ready/production data untouched. Focused tests run on push; live acquisition runs only on manual dispatch.

Next: wait for push-triggered focused validation, then manually dispatch the 2016 workflow and inspect the artifact. Compare only schemas, correction/import tables, and documented QA process. Do not apply 2016 identifiers or records to 2014. No model, scoring, species profile, production data, or `data` export changed.

See [the 2014 dictionary structure review](SEFCRI_2014_RAW_DICTIONARY_STRUCTURE_REVIEW_2026-12-13.md) and [NOAA InPort accession 0169400](https://www.fisheries.noaa.gov/inport/item/66424).

## 2026-12-13 | NOAA 2014 raw dictionary structure recovered; independent 2016 process lead

Inspected the actual 0156445 v3.3 archive copies of `RawDataDictionary_Fish-Sample.csv`, `RawDataDictionary_Fish-Species.csv`, `RawDataDictionary_Fish-Substrate.csv`, `RawDataDictionary_Fish-Boatlog.csv`, and `AR_DataDictionary.csv`. These are schema dictionaries, not raw observation tables.

The 2014 sample dictionary lists `MASTER_SAMPLE_CD` as the unique primary key and describes `fieldid` as a five-character site/station/replicate ID. The species and substrate dictionaries also contain `MASTER_SAMPLE_CD`; their row-level cardinality and join behavior cannot be verified because the corresponding SEFCRI observation tables are absent from the full 2014 archive. The sample dictionary documents additional diver, date/time, habitat, depth, water-temperature, current, and sample-description fields.

The 2014 boatlog dictionary independently documents `siteid` as a four-digit randomly allocated grid ID, `STATION_NR` as the station/stage in a two-stage design, and `REPLICATE_CD` as one of two divers in a buddy pair. Its own `fieldid` description also says five characters. This conflicts with the documented four-digit site ID plus station and replicate components and with all 1,213 observed corrected boatlog field IDs, which are six characters and exactly match the component concatenation. The discrepancy is now confirmed in both the sample and boatlog dictionaries; it is not resolved.

NOAA InPort item 66445 separately lists the 2016 SEFCRI raw sample, species, substrate, boatlog, and three PSU-verification files. These are a separate survey year. They may help us understand the later data-entry/QA workflow and table relationships, but they cannot establish 2014 H/U semantics or replace missing 2014 records.

No email or external request is planned. Next: inspect the 2016 files and their contemporaneous dictionaries as a process-only comparison, then document exactly which questions that comparison can and cannot answer. Keep the 2014 candidate join exploratory and all data/model/export guardrails unchanged.

See [the 2014 dictionary structure review](SEFCRI_2014_RAW_DICTIONARY_STRUCTURE_REVIEW_2026-12-13.md).

## 2026-12-13 | NOAA SEFCRI archive contents and boatlog validation confirmed

Manual archive run [#49126022719](https://github.com/markeetox/LUPITA/actions/runs/49126022719) succeeded after run [#49027803548](https://github.com/markeetox/LUPITA/actions/runs/49027803548) exposed the OAS page rather than the TAR. The successful run passed **7/7 focused tests**, acquired the versioned 0156445 v3.3 archive (19,174,705 bytes; SHA-256 `8929dd2d442f2d8f0a0f3d781a83458534d850f10f9ba1b6ae4c782e3a3e4c59`), inventoried 63 members, extracted 25 files, and uploaded artifact [16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612).

The full inventory confirms there are no separate 2014 SEFCRI raw sample/species/substrate or verification tables in this archive. The SEFCRI raw directory contains the boatlog workbooks and corrected CSVs; raw fish sample/species/substrate files for DRTO and Florida Keys belong to different survey areas and cannot substitute.

A value-level comparison of the corrected 100 m boatlog workbook sheet and corrected CSV found **all 19 columns identical across all 1,213 rows**, after sorting by `fieldid` and normalizing parsed numeric/null representations. The archive's corrected workbook independently confirms the exploratory candidate key join: 605/605 distinct analysis-ready PSU/station/date keys match a boatlog site/station/date key (590 with A/B replicate candidates, 15 with A only). The one coordinate discrepancy is `3290U`, station 1, 2014-05-28: analysis-ready latitude 26.995333 versus boatlog 26.995330, a difference of 0.000003 degrees (about 0.33 m), not a multi-degree offset.

This strengthens the boatlog/key consistency check but does not explain H/U, the three boatlog-only site IDs (3291, 3313, 3900), the five-versus-six-character fieldid metadata discrepancy, or zero-only SSU interpretation. The crosswalk remains exploratory. Next evidence gate: ask the NOAA data steward for the missing underlying SEFCRI raw tables/verification records and authoritative identifier definitions. No model, scoring, source CSV, production data, or `data` export changed.

See [the detailed archive inventory review](SEFCRI_2014_RAW_ARCHIVE_INVENTORY_2026-12-13.md).

## 2026-12-12 | NOAA archive endpoint returned non-TAR response
## 2026-12-12 | Capture NOAA OAS directory-view links

Run [#48986447851](https://github.com/markeetox/LUPITA/actions/runs/48986447851) passed 6/6 focused tests but the accession download endpoint returned HTTP 200 `text/html` (21,247 bytes), specifically the OAS download-accessions page, not a TAR. The artifact contains no archive or scientific results. Added bounded HTML diagnostics to preserve the page title and up to 50 anchor hrefs/labels, with resolved URLs for HTTP(S) links. The parser does not follow links. Added a directory-view-link regression fixture. Next: validate with push CI, inspect the exact captured directory-view href, then implement a narrowly scoped individual-file acquisition only after the route is confirmed. No science, production, model or `data` export changes.


Manual run [#48984451295](https://github.com/markeetox/LUPITA/actions/runs/48984451295) passed 5/5 focused tests. The acquisition step received a response that passed HTTP status handling but failed `tarfile.is_tarfile`; the always-run upload succeeded and preserved failure artifact [16621106552](https://github.com/markeetox/LUPITA/actions/runs/48984451295/artifacts/16621106552). Manifest: `download_failed`, no archive downloaded, no scientific results. It did not record response headers/body, so the precise response type is unknown.

Added `ArchiveResponseError` diagnostics to record HTTP status, final URL, content type, declared content length, downloaded byte count and a sanitized body preview limited to 500 characters. Added a simulated HTML-response regression test. NOAA's NCEI Search/Data Access notice currently warns that its cloud migration is causing temporary delays and many data folders are unavailable; this may explain the behavior but is not confirmed for this request. Await push-triggered focused and full CI before another manual acquisition attempt. No science, production, scoring, identifier normalization or `data` export changed.

## 2026-12-11 | Preserve NOAA raw-archive acquisition failures

Run [#48781221905](https://github.com/markeetox/LUPITA/actions/runs/48781221905) confirmed the raw archive workflow's four tests pass but NOAA NCEI returned HTTP 502 during the full archive request. No archive or artifact was produced. Added a failure manifest (`raw_archive_acquisition_failure.json`) that records the failed acquisition, endpoint, exception/HTTP diagnostics when available, retry policy and research-only guardrails, while preserving the failed process exit status. Added a regression test. This lets the existing always-run artifact upload retain diagnostic evidence on future failed attempts. Validation is pending. No scientific interpretation or production data changed.

## 2026-12-10 | NOAA crosswalk inspected: 605/605 candidate SSU keys matched

Manual run [#48575334204](https://github.com/markeetox/LUPITA/actions/runs/48575334204) completed successfully. All 19 focused tests passed. Artifact 16418584015: 2,094,468 bytes, SHA-256 `c3de586282aac646031abb865210b9f059b67d79d072779d48763aa0628277dc`. It contains the Yellowtail audit, crosswalk JSON, and five acquired NOAA sources with hashes.

Findings from the artifact:
- Corrected boatlog: 1,213 rows; 308 distinct `siteid`; 614 unique site/station/date keys; 1,213 distinct `fieldid`; no duplicate field IDs; dates 2014-05-06 through 2014-10-31.
- All 605 analysis-ready target SSUs match a candidate key using numeric H/U stem + exact station + date. No target SSUs are unmatched.
- Candidate multiplicity matters: 590 target keys have two boatlog candidates (replicates A and B); 15 have one candidate (A only). Across the full boatlog, 599 keys have A/B and 15 have A only.
- Coordinate check across all candidates: 604 target SSUs have exact coordinate agreement for every candidate; the remaining SSU, `3290U`, differs by 0.000003 degrees from both candidate replicates. This corrects the earlier nearest-candidate-only interpretation.
- The boatlog has nine station/date keys without a target SSU: `3057/2/2014-08-11`, `3102/1/2014-08-15`, `3149/2/2014-10-20`, both stations for site IDs `3291`, `3313`, and `3900`. Three boatlog site IDs (`3291`, `3313`, `3900`) do not appear among the 305 target numeric stems. All 305 target stems are present in the boatlog.
- The analysis-ready table has 339 literal PSU strings but 305 numeric stems. Thirty-four stems have both H and U identifiers. Each of these 34 pairs has one SSU record per suffix on the same date, with different station numbers: H=2/U=1 for 29 pairs and H=1/U=2 for five. This is descriptive only; suffix meanings remain unknown.
- The boatlog metadata describes `fieldid` as five characters, but every downloaded field ID is six characters and all 1,213 values match the observed concatenation of four-digit site ID + station + replicate code. Preserve this as a source-metadata discrepancy, not a reason to rewrite IDs.
- Accession journal states v3.3 replaced `sefcri2014_dat1.csv` with `sefcri2014_dat2.csv` because of a processing issue. Source-version lineage remains relevant.

Count comparison: 308 boatlog site IDs match the 308 sampled PSUs in the SEFCRI five-year report. This is useful corroboration, but does not by itself reconcile 339 literal identifiers, 305 stems, three boatlog-only site IDs, or the broader 320-site count in the NOAA accession abstract. Do not force these into one denominator.

Updated the diagnostic to retain all replicate candidates, report full candidate-coordinate distributions, count unmatched boatlog keys/site IDs, summarize H/U pair patterns without interpreting them, and compare actual fieldid composition. Commits: `7c8363f`, `9d8119c`, `1350fcc`. Focused tests were expanded; await push-triggered CI before manually rerunning the NOAA acquisition workflow.

No H/U semantics established; no PSU IDs normalized or merged; zero-only SSUs not validated as absence; no production eligibility, model changes, spatial points, or `data` export.

## 2026-12-10 | Full Python CI and focused Yellowtail tests pass

After correcting the malformed CSV fixture in [commit 7cecdb3](https://github.com/markeetox/LUPITA/commit/7cecdb39661afc7278a2962b94602cd5444a3db6), full Python CI [#48574458942](https://github.com/markeetox/LUPITA/actions/runs/48574458942) passed **538 tests, 0 failures, 115 warnings**. The species audit step inspected 130 profiles: all 130 structurally valid, zero model compatibility issues, and all 130 marked as needing research or model rebuilding. General profile-audit artifact 16419700363 is not evidence for the Yellowtail site crosswalk. Focused Yellowtail audit run [#48574458932](https://github.com/markeetox/LUPITA/actions/runs/48574458932) passed 19/19 tests. Verified workflow YAML: NOAA source acquisition, crosswalk diagnostics and artifact upload run only on `workflow_dispatch`; push validation intentionally skips them. Next: user manually dispatches the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). No NOAA source rows or crosswalk output have yet been produced by these validation runs. No production/model changes or `data` export.

## 2026-12-10 | Crosswalk regression-test fixture corrected

Inspected push-triggered audit run [#48574026402](https://github.com/markeetox/LUPITA/actions/runs/48574026402) and full Python CI [#48574026526](https://github.com/markeetox/LUPITA/actions/runs/48574026526). Both reached the same newly added regression test and failed because its CSV fixture contained literal escaped backslash-n sequences rather than actual newline characters. Consequently, the parser read the second row as part of the header and reported only `lon_degrees` missing. The focused suite had 18 passes and one failure; the full suite had 537 passes and one failure. Fixed the fixture to write actual line breaks in commit [7cecdb3](https://github.com/markeetox/LUPITA/commit/7cecdb39661afc7278a2962b94602cd5444a3db6). No application parser changes were needed for this failure. Await fresh push-triggered validation before another manual NOAA acquisition run. No NOAA source data, crosswalk result, PSU identifiers, production/model behavior or `data` export changed.

## 2026-12-10 | NOAA SEFCRI site-crosswalk diagnostic implemented

Located NOAA InPort metadata for the corrected 2014 SEFCRI 100 m boat log (item 37118). NOAA defines `siteid` as a four-digit randomly allocated grid ID, `STATION_NR` as the station in the two-stage design, and `fieldid` as site + station + replicate. NOAA notes that the separate `SEFCRI_boat_logs-boatlog_corrected.csv` is an intermediate processing version. Also located the accession sampling-point inventory (item 66421; longitude then latitude, one point per line), journal (item 66423), STRAT dictionary (item 37076), and raw fish-sample dictionary (item 66382).

Added `scripts/audit_sefcri_yellowtail_site_crosswalk.py` and focused tests. The manual Yellowtail audit workflow now acquires these NOAA sources, preserves them in the artifact, inventories source records and runs an explicitly provisional candidate join using H/U numeric stem + exact boatlog site, station and date. It preserves four-digit site IDs and does not normalize or merge PSU IDs. The sampling-points file is not treated as an ID crosswalk because its documented format contains coordinates only. The H/U suffix meaning remains unknown.

**Next:** manually run the updated [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml), inspect the focused-test result and download the new artifact. Review boatlog row counts, site/station/date key matches, coordinate deltas, sampling-point inventory and journal/dictionary contents before drawing conclusions. No actual source rows have been inspected yet in this session; no production/model changes or `data` exports.

See [Yellowtail SEFCRI 2014 reconciliation](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md).

## 2026-12-10 | Yellowtail SSU/PSU metric clarification validated

The research audit now reports primary sampling units (PSUs) and secondary sampling units (SSUs) separately, labels zero-filled analysis-ready values explicitly, and counts SSUs that contain both positive and zero rows. Added a regression test for mixed positive/zero rows within one SSU. Commits: [audit script](https://github.com/markeetox/LUPITA/commit/3e01d941e44976c7656231e160290c39ab341e88), [initial metric tests](https://github.com/markeetox/LUPITA/commit/b56389a668b3d720ad24b8f1c57802286a4e323a), [mixed-row regression test](https://github.com/markeetox/LUPITA/commit/b3018cb04aaac89e3964dd1ae31d2ee3d7e16b4d). Focused workflow [#25](https://github.com/markeetox/LUPITA/actions/runs/48440841235) passed **11/11** tests; full Python CI [#811](https://github.com/markeetox/LUPITA/actions/runs/48440841218) passed **530 tests, 0 failures, 115 warnings**. Push-triggered runs skipped NOAA acquisition. The earlier intermediate full-suite run #809 failed because the script's metric rename landed before the paired test update; the subsequent test commit and final validation are green.

Next: manually rerun the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) once to regenerate the artifact with the clarified PSU/SSU and zero-fill fields. Then continue reconciling the 339 CSV PSU identifiers against the published 308/320 site counts. No production/model changes or `data` exports.

## 2026-12-10 | NOAA Yellowtail 2014 full-source audit completed

Manual workflow [#48439788370](https://github.com/markeetox/LUPITA/actions/runs/48439788370) succeeded on `main` at commit `0bff972bec5f2cf25fb4932503d680317cd8db90`. The focused suite passed **10/10**; the workflow downloaded and audited the complete NOAA NCEI accession 0156445 2014 SEFCRI analysis-ready CSV and species dictionary. Artifact `yellowtail-sefcri-2014-audit` ID `16351511131`, size 1,969,633 bytes, SHA-256 `321ce19509d38feb2201ff36cac1607732571e4c6a2a2ed077acd7170448dadc`. The source CSV is 28,394,284 bytes with SHA-256 `5eac7f2c9fd736b67cdd6946b4b26e95545a0dfc856cea91864f44e254256fb2`; dictionary SHA-256 `b3fce94c142c1c907e5dde41b1e86e2ba9cdb56ab0f4d672457ac0021010c037`.

Audit findings:
- 287,786 source rows; one region value (`SEFCRI`); year 2014.
- Dictionary mapping: Yellowtail Snapper, `Ocyurus chrysurus`, `OCY CHRY`, species number 133.
- 1,062 target-species rows: 509 with positive NUM and 553 with NUM=0; no missing target NUM values; no exact duplicate source rows.
- 605 distinct secondary sampling unit (SSU) keys across 339 distinct primary sampling unit (PSU) identifiers.
- 156 SSUs have at least one positive Yellowtail row; 449 SSUs are zero-only. Ninety-two positive SSUs also contain zero rows. Therefore, the 553 zero rows cannot be interpreted as 553 independent negative samples.
- All 605 SSU keys have a Yellowtail record; there are no missing-target-row SSUs in this particular file. This does not make missing rows zero in other sources or samples.
- Sum of NUM values is 481.0. Do not call this raw total abundance: NOAA describes NUM as individuals by species and length at SSU, and parent RVC lineage says the analysis-ready data averages replicate samples at SSU.

Method/source review: NOAA InPort defines `STATION_NR` as the secondary sampling unit within a PSU, and coordinates/depth as SSU-level attributes ([file metadata](https://www.fisheries.noaa.gov/inport/item/66420)). Parent RVC lineage explicitly says analysis-ready files average replicates at SSU and add all zeros for calculations ([parent metadata](https://www.fisheries.noaa.gov/inport/item/8585)). The SEFCRI 2012–2016 report describes 15 m diameter (177 m²) stationary point counts, a 10-minute observation period, target species including snappers enumerated as soon as seen, and averaging data collections at an SSU (usually two, rarely one or three). It reports 308 sampled PSUs for 2014 ([official report](https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf), pp. 8–10). The CSV contains 339 distinct PSU identifiers. This mismatch must be reconciled against source-version/site inclusion rules before treating the 605 SSUs as a validated denominator.

Zero interpretation remains conservative: NUM=0 rows are source-generated analysis-ready zero values, not independent raw diver observations. The 449 zero-only SSUs are candidate surveyed non-detections, not approved absence labels until sample completion and denominator reconciliation. The 92 mixed positive/zero SSUs reinforce why row-level zeros must not be counted as separate station-level non-detections. No production eligibility, profile changes, model/scoring/prediction/API changes, spatial point creation, or `data` branch export.

Next: investigate the 339-versus-308 PSU discrepancy; verify all sample keys represent completed SSUs and understand the zero-fill construction; then write a bounded research-only Yellowtail evidence note. Keep this reef RVC evidence separate from inshore flats, seagrass, recreational catch, and current fish presence.

---

## 2026-12-09 | Species-profile audit baseline generated and inspected

Manual workflow [#48388057651](https://github.com/markeetox/LUPITA/actions/runs/48388057651) succeeded. JavaScript syntax validation passed and the Python suite reported **509 passed, 0 failed, 115 warnings**. Artifact `lupita-species-audit` ID `16326949329`, SHA-256 `0e31080a28f58ba0045089ee50bceede4ff4837a16801ddb4b9f25c88a15c796`; files: `species-audit.csv`, `species-audit.json`, `species-audit.md`.

Audit summary: 130/130 profiles parsed and structurally valid; zero JSON parse errors and zero model-compatibility issues. All 130 still need biological research or model rebuilding (127 `NEEDS MODEL REBUILD`, 3 `NEEDS RESEARCH`). There are 23 temperature-only site pilots, 68 elevated active-evidence profiles, 590 warnings and 120 info findings. Evidence quality is low for 124 profiles, moderate for 5 and source-documented for 1. The six biological dimensions are a structural review proxy only, not a scientific completeness score; source metadata presence does not prove source credibility or interpretation, and prediction scores/confidence are not calibrated probabilities.

Bonefish and Permit, the initial South Florida habitat-validation pair, each have one active temperature factor, only 1/6 biological review dimensions represented, low evidence quality, elevated evidence risk, provisional SST contribution and no timing source support. This establishes a research baseline, not permission to change model factors or weights. No profiles, scoring, prediction behavior, production inputs or `data` exports changed.

Next: prioritize source-backed Bonefish and Permit research, then review other South Florida species. Record source, date, geographic/ecological scope, life stage, method and limitations for each claim; distinguish habitat suitability from observed occurrence and catch.

---

## 2026-12-09 | Miami-Dade ParkFinder full-field diagnostic added

Implemented an unfiltered ParkFinder diagnostic in `scripts/audit_miami_dade_parkfinder.py`. It obtains the total layer count, pages through all OBJECTID/FISHING values, checks for duplicate IDs and count mismatches, distinguishes null from blank values, reports normalized Yes/No/unknown/other counts, and preserves the source coded-value domain. The existing bounded native/WGS84 FISHING='Yes' query is unchanged.

Commits: `c5b8372fdccbba147fc692f22f0140c417a1c559`, `46c57278e43f4cf02a1d64712ab288bb508ba373`, `268ddf2eab480bb60f9c738e3ee911a8af1956d6`.

Validation passed: [Coastal source audit #42](https://github.com/markeetox/LUPITA/actions/runs/48374740231) passed all focused audit tests; [Python tests #774](https://github.com/markeetox/LUPITA/actions/runs/48374740051) passed **495 tests, 0 failures**. Next, manually run the source audit to collect the actual distribution. No production or `data` export changes.

---

## 2026-12-09 | Coastal source audit completed; ParkFinder zero-match diagnostic pending

Manual run [#48371315428](https://github.com/markeetox/LUPITA/actions/runs/48371315428) completed all 21 substantive steps successfully and uploaded artifact `coastal-access-research` (ID `16316682754`, SHA-256 `0ea2cff6ac6ef468a44ef9f2cf2ac33b584904ce7d56f3ef594f072b93b7914c`). FWC returned 133 South Florida structures (106 piers, 16 bridges, 10 jetties, 1 fishing-fingers feature); DEP returned 644 beach-access references and 24 inlet-management points. The verification matrix and source-preserving bulk inventory rebuilt successfully.

Miami-Dade ParkFinder `FISHING='Yes'` returned zero features in native and WGS84 output. This is not evidence that no fishing parks exist. Although service metadata defines FISHING as coded Yes/No, the audit did not capture the full layer's value distribution. Next: query total records and distinct/count distribution of FISHING without filtering, then decide whether a usable candidate subset exists. Keep ParkFinder unresolved until then.

All results remain research-only; no production/model/`data` export changes. See [source discovery report](SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md).

---

## 2026-12-09 | Miami-Dade ParkFinder WKID validation correction

Manual run [#48366684578](https://github.com/markeetox/LUPITA/actions/runs/48366684578) passed the focused tests and reached source metadata, but failed before feature extraction: the service reported current ArcGIS `latestWkid=2236`, while the audit accepted only legacy WKID 102658. Corrected the audit to accept the documented equivalent pair (102658/2236), query native geometry using 2236, retain the full source spatial-reference metadata, and fail closed on other WKIDs. Added three tests covering the alias pair, current-only WKID, and rejection of an unrelated WKID. Commits: audit `b43e1cea508f06ac64bdf44f275fd8bfb75e06ec`; tests `18bb8ce210129eb1343bda9bb06d70c8a5cf5ec3`. No records or artifact were produced by run #48366684578. Live extraction remains pending; no production or `data` export changes.

See [source discovery report](SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md).

---

## 2026-12-09 | Miami-Dade ParkFinder audit implementation

Added a research-only bounded source audit for the official Miami-Dade ParkFinder Parks layer. It queries `FISHING='Yes'` twice: native ArcGIS JSON at WKID 102658 to preserve source attributes and geometry, and GeoJSON transformed by the service to EPSG:4326. The audit requires unique and identical OBJECTID sets, validates both geometry representations, preserves metadata and writes SHA-256 hashes. Partial pagination fails closed.

Added six focused tests and wired the audit into the manual Coastal access source workflow. Push-triggered Coastal audit [#33](https://github.com/markeetox/LUPITA/actions/runs/48362417718) passed, including the Miami-Dade test step. First manual extraction [#48362805608](https://github.com/markeetox/LUPITA/actions/runs/48362805608) reached the live service but failed before querying records because the validator used uppercase `MUNICIPALCOUNTY` while the source field is `MunicipalCounty`. No source records or artifact were produced. Corrected the expected field casing in commit `f645008670e414e43e590aca4d0469725c14b1bb`; Coastal source audit push run [#35](https://github.com/markeetox/LUPITA/actions/runs/48363922919) passed all focused steps, including the ParkFinder tests. The manual source query remains pending. No production inputs or `data` exports changed.

See [source discovery report](SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md).

---
## 2026-12-09 | South Florida coastal source discovery

Reviewed four new official county/municipal sources and one lower-priority park inventory candidate. Full findings: [SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md](SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md).

- Miami-Dade ParkFinder Parks layer: point geometry, WKID 102658, FISHING Yes/No, park identity/address/manager fields, JSON/GeoJSON/PBF query formats, pagination and maxRecordCount 1,000. No feature query or count claimed yet.
- West Palm Beach Water Resources: point layer, WKID 2881, fishing-site/boat-launch/marina categories, metadata says no update workflow. Browser direct-open redirected to login; public query availability remains a gate.
- Palm Beach County official Fishing page: named freshwater and saltwater shore/pier/jetty locations, with guarded-swimming-area fishing restriction.
- Broward County official Parks Fishing section: updated August 12, 2026, named sites and site-specific shore/pier/dock/boat restrictions.
- Broward QAlert merged parks layer: general park inventory, effective 2021-08-03 and updated as needed; no fishing-specific attribute verified.

Registered four new sources in `data/spatial/coastal-fishing-access-sources.json`. No features ingested, no coordinates inferred, no production or `data` branch changes.

Next: bounded Miami-Dade FISHING=Yes query; test West Palm Beach public query from Actions; build PBC/Broward named authority candidates while retaining environment and access mode.

---

## 2026-12-09 | Coastal structure bulk inventory v1 validated

Manual workflow [#32](https://github.com/markeetox/LUPITA/actions/runs/48358322238) passed all steps and uploaded artifact `coastal-access-research` (ID `16311417530`, SHA-256 `0d52872a566e05bb33e0d5ea9cc2783cc8d639d430affe29fc83df652290f061`). The bulk inventory contains 801 records: 133 FWC structures, 644 DEP public-access references and 24 DEP inlet-management references. All source IDs are unique and match their source GeoJSON sets; all 801 embedded source features match the original input features exactly. Input hashes and FWC audit metadata are retained. Two FWC co-location groups (85/86 and 168/169) are flagged without merging.

Verification matrix output contains 133 structures, 36 named candidates and 644 public-access references. Every bulk record and every structure/named candidate remains production-ineligible. No production or `data` branch changes. Detailed audit: [COASTAL_STRUCTURE_BULK_INGESTION_RUN_2026-12-09.md](COASTAL_STRUCTURE_BULK_INGESTION_RUN_2026-12-09.md).

---

## 2026-12-09 | Source-preserving coastal bulk ingestion v1 implemented

Added a research-only bulk inventory builder for the three audited South Florida source layers: FWC fishing structures, DEP public beach-access references, and DEP inlet-management references. Each record has a namespaced source identity, a limited normalized view, and the complete original GeoJSON feature with all source attributes and geometry preserved. The source manifest records input SHA-256 hashes and source metadata. The builder validates Point/WGS84 geometry and unique source IDs, flags exact co-located points without merging, keeps source roles distinct, and makes every record production-ineligible. Blank source attributes are preserved verbatim while normalized fields remain unknown.

Integrated focused tests and a manual-dispatch build step into the existing Coastal access source audit workflow. Push run [#31](https://github.com/markeetox/LUPITA/actions/runs/48357640804) completed successfully, including the new focused bulk-inventory tests. Full Python CI [#766](https://github.com/markeetox/LUPITA/actions/runs/48357612534) passed 484 tests, 0 failures, 115 warnings. The earlier #765 test failure was a test expectation error for normalized blank values; #766 verifies the corrected behavior and supersedes it. Manual extraction/build/upload steps were skipped by design on the push event, so no bulk inventory artifact exists yet. No production model or `data` export changes.

See [COASTAL_STRUCTURE_BULK_INGESTION_2026-12-09.md](COASTAL_STRUCTURE_BULK_INGESTION_2026-12-09.md).

---

## 2026-12-09 | FWC Fishing Pier Finder app item identified

Confirmed the official FWC GIS page links to the Florida Fishing Pier Finder ArcGIS Web AppBuilder item `bd38784e43d74550b682e448ef1f7a71`. FWC describes the inventory as publicly accessible fishing piers, jetties, fishing-specific bridges and fishing fingers, with filters for county, feature name, city, feature type and whether the owner provides a fishing license. The underlying operational service URLs, layer schema and downloadable records have not yet been recovered; no service endpoint or feature count is claimed. The source registry now records the verified app item and its scope. References: [FWC GIS page](https://myfwc.com/research/gis/fisheries/) and [FWC launch announcement](https://myfwc.com/news/all-news/pier-finder-521/).

---

## 2026-12-09 | DEP coastal access extraction inspected

Manual run [#48313031245](https://github.com/markeetox/LUPITA/actions/runs/48313031245) completed successfully and uploaded `coastal-access-research`. Artifact contents: 644 DEP Public Beach Access Sites points and 24 DEP Coastal Inlet Management points. Beach-access county counts: Broward 180, Collier 53, Lee 55, Martin 18, Miami-Dade 131, Monroe 48, Palm Beach 156, St Lucie 3. The four core counties (Miami-Dade, Broward, Palm Beach, Monroe) contain 515 points; the rectangular envelope also includes 129 neighboring-county records. `FISHING_PIER=Yes` appears on 23 records total, 20 in the four core counties; blank/unspecified values are not No, and the field is not a complete pier inventory. Access status values are 355 Full Access With Parking, 250 Full Access, 39 Limited Access. DEP inlet records: 24 points, 18 managed and 6 unmanaged. All source IDs are unique and point geometries passed validation. These are access/management reference data, not fishing permission, exact casting positions, fish observations or production model inputs. Raw artifacts were inspected but not committed or exported to `data`.

---

## 2026-12-09 | DEP public beach-access extractor implemented

Identified FDEP's official Coastal Access Guide feature layer at [Public Beach Access Sites, MapServer/1](https://ca.dep.state.fl.us/arcgis/rest/services/External_Services/ORP_APP/MapServer/1), item ID `449259d6e7f64156880397939e7552f2`. Verified Point geometry, source WKID 102967/latest 6439, EPSG:4326 output, pagination, and the layer's access/amenity schema. The schema includes `ACCESS_STATUS`, address, fees, parking, ADA, lifeguard, restroom, shower, boat ramp, `FISHING_PIER`, marina, notes and URL attributes.

Added `scripts/audit_dep_coastal_beach_access.py` and `tests/test_dep_coastal_beach_access.py`; extended the manual coastal access audit workflow to extract both DEP inlet-management points and public beach-access points into a combined research artifact. The extractor preserves original IDs and attributes, validates Point/WGS84 geometry and explicitly prevents public-access or `FISHING_PIER` attributes from being interpreted as fishing permission.

The new extraction is awaiting manual workflow execution. No feature count or current-access claim is made until the artifact is inspected. No production species, access permission, scoring, prediction, API or `data` branch changes.

Implementation commits: `16cb57c768a084d61956fdcae889d49530496a20`, `0c4b7d2e2f005622481156a99d2894525c9e6421`, `3b9e8908e0087822bbe3cd51077cae07938fee5b`, `ac65019d675d7fcbdc23aa2dca9f7f6fc40d18f2`.

---

## 2026-12-08 | Full CI revalidated after coastal candidate test correction

The earlier Python CI run [#746](https://github.com/markeetox/LUPITA/actions/runs/48161597355) failed during test collection because of a malformed newline in a newly edited test. The follow-up correction was validated by Python CI [#747](https://github.com/markeetox/LUPITA/actions/runs/48161757169) and [#748](https://github.com/markeetox/LUPITA/actions/runs/48161922966). Latest full CI #748 passed: **442 tests passed, 0 failed, 115 warnings**; JavaScript syntax checks, species profile audit and artifact upload also completed. The #746 failure is superseded; current test file on `main` is syntactically valid.

## 2026-12-08 | FDEP coastal inlet extraction reviewed

Manually dispatched [Coastal inlet source audit run #13](https://github.com/markeetox/LUPITA/actions/runs/48162602147) on `main` at `ff9dc407c88b7d19196c28aceba2b417f5777dbb`. The workflow completed successfully; all 15 focused tests passed, the extraction completed, and artifact `coastal-inlet-research` (ID `16220305187`) was uploaded.

The artifact contains 24 DEP Coastal Inlet Management reference points in one page. Source metadata and all source OBJECTIDs were retained; all 24 features passed Point-geometry, source-ID and WGS84 coordinate checks. County counts: Collier 8, Lee 5, Dade 4, Palm Beach 4, Broward 2 and Martin 1. Management attributes: 18 `Yes`, 6 `No`.

The requested county list in the report is descriptive metadata; the actual extraction is an envelope query, not a county-filtered query. The envelope therefore returns Collier, Lee and Martin records as well. No Monroe County feature was returned. Miami-Dade is labelled `Dade` in the DEP source. The four Dade points are Bakers Haulover Inlet, Government Cut, Norris Cut and Bear Cut; Broward points are Hillsboro Inlet and Port Everglades Entrance.

These are DEP inlet-management reference points only. They do not establish public access, fishing permission, safe access, navigation boundaries, habitat suitability, fish presence or connectivity. Keep the artifact research-only and do not feed it to production scoring or predictions.

Next: inspect the FWC Florida Fishing Pier Finder's ArcGIS item and operational service/layer schema, then extract South Florida fishing structures with original IDs and attributes. Separately identify the DEP Coastal Access Guide's raw data endpoint. Cross-check candidates with current managing-authority rules before any access record is promoted.


## 2026-12-08 | Permit reef habitat inventory and USGS archive audit executed

Reviewed [Biscayne Bay GIS geometry audit run 47946717081](https://github.com/markeetox/LUPITA/actions/runs/47946717081) and downloaded artifact [16117126408](https://github.com/markeetox/LUPITA/actions/runs/47946717081/artifacts/16117126408). Workflow conclusion was success; all 15 steps completed, including FWC extraction, USGS metadata/archive-header audit, candidate generation, candidate validation, persistence to `main`, and artifact upload.

FWC URM v2.2 inventory over the published USGS FRT lidar envelope: 10 source-map footprints, 16 reef zones, and 37,673 unified Level 1 habitat polygons across 38 pages. All polygon rings were closed and all coordinates passed EPSG:4326 bounds checks. Level 1 Level-0 categories: Coral Reef and Hardbottom 16,270; Seagrass 11,419; Unconsolidated Sediment 5,771; Mangrove 1,921; Land 886; Artificial 751; Not Classified 649; Dredged/Excavated 6. Level 2 contains 143 Tidal Flats. The separate reef-habitat detail view returns the same 37,673 polygons and is overlapping/non-additive. Retain source and ClassLv0–ClassLv4 fields; Level 4 descriptions vary by provider. These are mapped benthic classes, not Permit occupancy or aggregation evidence. Missing mapped polygons remain unknown, not habitat absence.

USGS DOI 10.5066/P9CHC95D metadata audit: collection windows July 21, 2016–February 20, 2017 and November 20, 2018–March 23, 2019; 939.4 km2 reported analysis area; 1 m binning; NAD83 / UTM Zone 17N source transformed to NAD83 NSRS2011; NAVD88 with GEOID12B. HEAD returned 200 and byte-range support for LidarFiles.zip (3,454,578,636 bytes), ProcessedTINs.zip (5,294,985,171 bytes), and HabitatClips.zip (22,778,994 bytes). No archive contents or raster metadata have yet been inspected; no raster data downloaded. Historical partial coverage only.

The same workflow persisted `data/spatial/biscayne-tidal-flat-patches.geojson` (219 FWC Level 1 source polygons, Level 2/3/4 Tidal Flats) and `data/spatial/biscayne-subregion-habitat-audit.json` to `main` in workflow commit `014bdd7cf854c30bada3c5bace05e2738b627698`. Tidal-flat candidate status explicitly disclaims named-flat or current-habitat evidence. No production model inputs, scoring, species profiles, weights, predictions, Permit aggregation nodes, or movement edges changed.

Next: implement/read-only bounded ZIP member inventory (HTTP range/central directory) for the three archives; prioritize the 22.8 MB HabitatClips archive, then identify relevant lidar/TIN tile members without downloading multi-GB archives. Inspect actual raster metadata before selecting any depth data. Keep aggregation-site and connectivity evidence separate from mapped habitat geometry.

## 2026-12-04 | Expanded NOAA RVC API coverage and documented NUM semantics

Expanded scripts/probe_noaa_rvc_api.py from three anchor years to the full 2014–2024 window. The output now reports each downloaded year's sample SSU universe, White Grunt SSU coverage, positive SSUs, explicit zero-only SSUs, missing target rows, and invalid NUM values. Invalid target NUM values are kept unknown. Added focused tests for the SSU summary and fail-closed handling.

Source review of NOAA InPort item 8585 confirms that analysis-ready RVC files are produced after QA/QC, replicate samples are averaged at the SSU, and zeros are added for unobserved species. InPort item 69165 defines YEAR as calendar year and NUM as the number of individuals by species and length at an SSU. SEDAR 80 RVC-SPC metadata describes diver-pair averaging across length bins, explaining why fractional NUM values are valid. This confirms general field semantics but does not identify the cause of the 2021 discrepancy.

Verified run #19 raw logs and artifact: the ERDDAP extraction command returned HTTP 404 and exit code 1; the Actions step summary reports conclusion=success only because continue-on-error is enabled. No ERDDAP CSV was included in the artifact, and the legacy parent validator was skipped. The migrated API diagnostic passed. The API's example PSU 3004 / station 1 / 2021-08-19 has NUM 0.5, 0.5, 0 across length bins and sample_year=2020 while YEAR=2021. NOAA documents YEAR as calendar year; use YEAR/MONTH/DAY for matching and do not use sample_year as the key.

The 94 SSUs whose 2021 positive/zero-only classifications disagree remain unresolved. Do not promote them to absences or adapt the validator to select one source until the archived NCEI analysis-ready file or NOAA source-version confirmation resolves the discrepancy. No production/model/scoring/source endpoint changed.

Code commits: probe 72569c85552620e57ca61e8eeca6148c8f1c751e and sample_year diagnostics 432207360819d29023edc18a6c957c6b8f94ca19; tests 4961e621d044363acd55d158cfd34c5c5af19011 and cd9b4391e0e389383a9355afe5b5ba2a4b768986. Python tests workflow #675 ([run 47398118441](https://github.com/markeetox/LUPITA/actions/runs/47398118441)) passed with 376 tests, 0 failures, and 115 warnings; JavaScript syntax checks and species profile audit passed. The live 2014–2024 API acquisition is still pending manual dispatch. A follow-up commit added optional sample_year QA counts (missing, zero, mismatched, invalid) without using that field for keys; tests workflow #678 ([run 47398503352](https://github.com/markeetox/LUPITA/actions/runs/47398503352)) passed with 377 tests, 0 failures, and 115 warnings. Documentation commits: evidence report fb7b93b5e283247d34383720dc815224cd10b7d5; project status 2554bb483d9a0c9ef9505dd2c5d545de673aad51.

Next: run the expanded probe using the existing manual White Grunt RVC audit workflow and inspect 2014–2024 coverage and failures. Then obtain the exact archived 2021 NCEI analysis-ready file or confirmation from the NOAA data steward before any absence-label validation.

## 2026-12-04 | White Grunt migrated NOAA API run #19 reviewed

Inspected [workflow run 47381225091](https://github.com/markeetox/LUPITA/actions/runs/47381225091), job logs, and artifact [15864660719](https://github.com/markeetox/LUPITA/actions/runs/47381225091/artifacts/15864660719). The workflow completed successfully: ERDDAP extraction still returned HTTP 404, but the workflow continued; pytest installation and the migrated API diagnostic test passed; the migrated NOAA RVC API probe downloaded and inspected the 2014, 2016, and 2021 SEFCRI sample ZIPs. Legacy NCEI parent CSV probes timed out, and the legacy parent validator was skipped because ERDDAP extraction did not succeed.

The migrated API returned HTTP 200 for all three years. CSV row counts were 287,786 (2014), 190,423 (2016), and 170,580 (2021); White Grunt rows were 1,356, 1,480, and 797. The source code appears as `HAE PLUM`; the probe's normalization to `HAEPLUM` correctly captures it. Required PSU/station/date/species/NUM/region fields were present with no nulls in the tested files.

Crosswalked the complete API CSVs against the previously saved 5,250-row ERDDAP White Grunt extract. Composite SSU keys (PSU, station, calendar date, region) match exactly for all 605 2014 SSUs, 570 2016 SSUs, and 305 2021 SSUs. There were no API-only or ERDDAP-only keys. YEAR/MONTH/DAY reproduces the ERDDAP Date_UTC calendar date exactly for every matched key. Every unique SSU in each complete API file has an explicit White Grunt row.

Critical discrepancy: positive/zero-only SSU classifications agree for all 2014 and 2016 SSUs (2014: 261 positive / 344 zero-only; 2016: 298 positive / 272 zero-only). In 2021, the API has 164 positive / 141 zero-only, while ERDDAP has 70 positive / 235 zero-only. There are 94 SSUs classified zero-only by ERDDAP but positive by the migrated API, with no reverse disagreements. The row counts and keys match; NUM differs. Example PSU 3004, station 1, 2021-08-19: API NUM values are 0.5, 0.5, 0 across length rows, while ERDDAP reports 0, 0, 0 for the same rows. Cause is not established; do not infer whether this is a revision, processing difference, or representation issue.

Full methods, tables, and limits: [WHITE_GRUNT_NOAA_RVC_API_RUN_2026-12-04.md](WHITE_GRUNT_NOAA_RVC_API_RUN_2026-12-04.md).

Next: investigate NOAA's 2021 NUM discrepancy and confirm analysis-ready explicit-zero semantics; extend the crosswalk to the remaining years in 2014–2024; only then adapt the research-only parent validator. No production source, scoring, species profile, model, habitat factor, or prediction output changed. Do not treat the disputed 2021 ERDDAP zero-only SSUs as absences.

## 2026-12-01 | White Grunt parent retrieval run #15

Inspected [workflow run 46749959377](https://github.com/markeetox/LUPITA/actions/runs/46749959377), its logs, and artifact [15542428616](https://github.com/markeetox/LUPITA/actions/runs/46749959377/artifacts/15542428616). The corrected diagnostic script now executes. ERDDAP extraction reproduced 5,250 rows, 2,066 SSUs, 944 positive SSUs, and 1,122 zero-only candidates. All four diagnostic targets (2014 CSV, 2016 CSV, 2021 CSV, and 2016 TAR) timed out on HEAD and bounded ranged GET requests. The parent validator independently retried all three CSVs three times; all failed with read timeouts. Workflow conclusion `success` means the job completed and artifact uploaded; internal parent-validation status is `failed` with 0/3 years validated.

NOAA InPort RVC item 8585 (updated 2026-03-04) identifies the SEFSC RVC analysis portal as the official download landing page and names Jeremiah Blondeau as data steward/contact. NOAA InPort RVC project item 3803 also lists NCEI, ERDDAP, OBIS USA, and ScienceBase as potential distribution channels. These records document alternate routes but do not yet verify a direct SEFCRI parent-file download or schema.

Next: inspect the official portal UI for exact year-specific SEFCRI analysis-ready files; if unavailable, request those files or a stable download route from the NOAA data steward. Schema-check any retrieved files before using the existing validator. All 1,122 zero-only candidates remain provisional. No validator logic, production endpoint, model, or scoring changes.


## 2026-12-01 | White Grunt parent validation runner test

Reviewed Actions run [46737132153](https://github.com/markeetox/LUPITA/actions/runs/46737132153) and its job logs. ERDDAP extraction succeeded and reproduced 5,250 rows, 2,066 SSUs, 944 positive SSUs, and 1,122 zero-only candidates. The parent validator attempted official NCEI CSV downloads for 2014, 2016, and 2021; all three timed out after three attempts. Validation report: `overall_status=failed`, 0 successful years, 3 failed years, no validated results. GitHub marked the workflow green because the job completed and uploaded the artifact, not because validation passed. Artifact ID 15535368837. Keep all zero-only candidates provisional. No code, endpoints, retry settings, workflow, or production model changed.

## 2026-12-01 | White Grunt parent-file retrieval follow-up

Continued the source retrieval audit without changing the validator or its source URLs.

- Identified the specific NOAA SEFSC RVC portal path `/rvc_analysis20/samples/index`, which a 2025 research report describes as the public analysis-ready dataset page. NOAA InPort item 8585 independently identifies the portal homepage as the RVC data-download program. Both routes timed out when opened in this session; the portal is not proven down and no direct download endpoint/API was verified.
- Confirmed exact NOAA InPort file records: 2014 item 66420 (`sefcri2014_dat2.csv`, 27 MB), 2016 item 66430 (`SEFCRI_2016_AnalysisReady.csv`, 18 MB), and 2021 item 69165 (`NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv`, 17 MB). The records document the SSU/date/species/count fields needed by the current validator.
- The 2016 parent accession record lists a 127.988 MB TAR package. This is an alternate packaging candidate only; contents and retrieval have not yet been tested.
- Direct NOAA file links returned web cache-miss errors, while this session's container could not resolve NOAA hosts. Do not interpret these tool/network failures as evidence of file removal or change the official URLs based on guesses.

Updated [WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md](docs/WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md) and [PROJECT_STATUS.md](docs/PROJECT_STATUS.md). Next: use the existing GitHub Actions runner for a transfer-diagnostic test against the official NCEI URLs; if unsuccessful, inspect accession package indexes for the exact analysis-ready CSV. Keep all 1,122 zero-only SSUs provisional. No production changes.

Sources:
- https://www.fisheries.noaa.gov/inport/item/66420
- https://www.fisheries.noaa.gov/inport/item/66430
- https://www.fisheries.noaa.gov/inport/item/69165/full-list
- https://www.fisheries.noaa.gov/inport/item/8585/full-list
- https://s3.amazonaws.com/na-st01.ext.exlibrisgroup.com/01UOML_INST/upload/1763281726790/Willard%2C%20Rachel%20-%20Final%20Report%20-%2001.13.2025.pdf

## 2026-12-01 | White Grunt parent SSU validation source audit

Reviewed NOAA InPort and NOAA/NPS documentation for the authoritative parent data needed to validate White Grunt zero-only candidate SSUs.

- NOAA InPort item 69165 documents the 2021 Florida SEFCRI analysis-ready parent CSV and all required SSU/date/species/count fields. Its NCEI distribution URL is the same 2021 URL already configured in the existing validator.
- NOAA InPort item 69160 states analysis-ready datasets are produced after QA/QC, replicate samples are averaged at the Second Stage Unit, and zeros are added for appropriate calculations. This supports the existing explicit-zero validation approach, but each candidate still requires a matching SSU key and explicit target-species zero row.
- The accession also contains a PSU-level sampling-point text file, sampling map, SEFCRI shape files, NTOT/raw materials, and related metadata. The sampling-point text is not an SSU/date-level universe and must not be used as a substitute.
- NOAA/NPS documentation identifies the SEFSC RVC analysis portal as a distribution route for analysis-ready, stratum, and taxonomic datasets. The portal timed out during this research session; its status and direct URLs remain unverified.
- Existing validator logic already correctly compares the year/date/PSU/station/region key and separates explicit zeros, missing target rows, and SSUs outside the parent universe. Previous NCEI runner timeouts remain the blocker. No retry policy, endpoint, or validator logic was changed.

Added [WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md](docs/WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md) with the source audit and retrieval decision.

Next: investigate the documented SEFSC portal for a direct route to the exact year-specific parent analysis-ready files. If no usable route exists, inspect the official accession's alternative materials without substituting PSU-only points for SSUs. The 1,122 zero-only candidates remain provisional. No production changes.

Sources:
- https://www.fisheries.noaa.gov/inport/item/69165/full-list
- https://www.fisheries.noaa.gov/inport/item/69160
- https://www.fisheries.noaa.gov/inport/item/69163
- https://www.fisheries.noaa.gov/inport/item/8585/full-list
- https://irma.nps.gov/DataStore/FileSource/Get/2309701?filename=SOP+RF05+Analyses+Reporting_v1.1_Final_508.pdf

## 2026-12-01 | White Grunt FWC source-family provenance clarified

Followed up the positive-SSU overlay's `SE Florida NSU, v2015` attribution against FWC's official Unified Reef Map service and archived source metadata.

Findings:
- The FWC Source Map Footprints layer groups multiple NSU footprint source values under the common legend label `SE Florida NSU (All Maps)`: Biscayne/Miami-Dade, Broward-Miami, Deerfield, Martin, North Palm Beach, and South Palm Beach NSU.
- The polygon attribution `SE Florida NSU, v2015` is consistent with the archived regional source product `SE_FL_Benthic_Habitats_10Nov2015_PBuni` / `Southeast Florida Benthic Habitat Update 2015`, with Nova Southeastern University identified as originator.
- Archived metadata describes a combined regional product with content dates 2002-06-01 through 2012-12-30, Government Cut to Hillsboro Inlet coverage, 1:1,000 mapping scale, and 0.1 ha minimum mapping unit. It references imagery collected March 8, 2013, 2008 Broward LiDAR, and 2009 NOAA bathymetry.
- Metadata is internally mixed: one archived record lists a 2013 publication date while FWC's later URM v2.2 source citation labels the regional update 2015 and narrative details include later component updates. Therefore `v2015` is retained as a source-product/version label, not treated as a uniform per-feature survey date.
- The regional source-family mismatch is explained, but no reliable feature-level crosswalk assigns each positive White Grunt SSU to a specific NSU sub-footprint. Do not infer a more precise mapping vintage or local footprint.

Updated `docs/WHITE_GRUNT_FWC_POSITIVE_SSU_OVERLAY_2026-12-01.md` with the evidence, caveats, and official source references. Provenance status: regional source family identified; exact component-footprint assignment and per-feature acquisition date remain unresolved.

Next: continue the existing plan by validating the White Grunt parent survey station/SSU universe. The 1,122 zero-only candidate SSUs remain provisional, not absences. No production model, profile, factor, score, NOAA endpoint, or prediction output changed.

Sources:
- FWC Source Map Footprints layer: https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/0
- FWC Unified Reef Map v2.2: https://myfwc.com/research/gis/fisheries/unified-reef-map/
- Archived SE Florida benthic metadata: https://archive.myfwc.com/archive/Research/GIS/se-fl-benthic-habitats.pdf
- URM v2.2 source metadata: https://archive.myfwc.com/archive/Research/GIS/metadataunifiedfloridacoralreefmap_v22.pdf

## 2026-12-01 | First successful South Florida FWC habitat geometry extraction

Manually dispatched [Biscayne Bay GIS geometry audit run 46733586869](https://github.com/markeetox/LUPITA/actions/runs/46733586869). The workflow completed successfully. Its research-only FWC inventory step returned all five requested sources with zero source errors:
- Source-map footprints: 8 features.
- Unified Reef Map Level 0: 11,487 features.
- Unified Reef Map Level 1: 11,487 features.
- Reef-habitat detail: 11,487 features.
- Artificial reef deployment events: 660 points.

The three Unified Reef Map classification/detail layers are overlapping views of one integrated mapping product and are not independent evidence sets. Artificial reef records are deployment-event points, not verified current reef boundaries or evidence of fish occupancy. Exact class/source/date distributions and geometries still require inspection.

The existing Biscayne extraction also completed: 7,222 Level 1 benthic polygons, 2 contributing source footprints (Biscayne Bay FWC and Biscayne Bay NPS), and 2 distinct FDEP aquatic-preserve polygons. The candidate builder retained 3 literature-defined bay subregions without fabricating cross-bay polygons, 14 named chart contexts, and 219 tidal-flat source patches. The three subregion boundary geometries remain pending validation.

The first run's uploaded artifact omitted `artifacts/fwc-south-florida-habitat/` even though the FWC extraction succeeded. Fixed the existing workflow's artifact path in commit [ff28a77](https://github.com/markeetox/LUPITA/commit/ff28a77addd7c0aa84fbade47b8404426f1387c0). Rerun the same manual workflow to retain the GeoJSON files and `inventory-summary.json` for row-level and spatial review.

Candidate audit outputs were persisted to `main` by workflow commit [f036138](https://github.com/markeetox/LUPITA/commit/f036138). The workflow passed its extraction and candidate tests (8 passed, then 13 passed). A Shapely deprecation warning remains non-blocking. No White Grunt overlay has been computed yet; no fish occurrence labels, production habitat factors, species profiles, scoring, weights, gates, thresholds, NOAA endpoints, or prediction outputs were changed.

Next: rerun the GIS workflow after the artifact-path fix, inspect the five source GeoJSONs and detailed inventory summary, then perform a positive-SSU-only White Grunt overlay using authoritative `YEAR`, `Date_UTC`, and survey coordinates. Keep the 1,122 zero-only SSU candidates out of absence labels until parent SSU validation succeeds.

## 2026-12-01 | Added South Florida FWC habitat source inventory tooling

Added:
- `data/spatial/fwc-south-florida-habitat-sources.json`: machine-readable catalog of five source layers and their provenance/limitations.
- `docs/FWC_SOUTH_FLORIDA_HABITAT_SOURCE_INVENTORY_2026-12-01.md`: source fields, class detail, vintage, CRS, scale caveats, extraction review protocol, and White Grunt comparison rules.
- `scripts/audit_fwc_south_florida_habitat_sources.py`: research-only ArcGIS REST extraction for FWC source footprints, Unified Level 0, Unified Level 1, reef-habitat detail, and artificial reef deployment points.
- `tests/test_fwc_habitat_source_inventory.py`: geometry-type, coordinate-range, and study-envelope tests.

The extraction envelope is WGS84 lat 25.65–27.30, lon -80.35–-79.85, selected to bracket the current SEFCRI White Grunt survey extent. The script preserves returned service geometry and source attributes, requests EPSG:4326, and does not simplify, dissolve, buffer, or reclassify features.

Updated the existing manual `biscayne-gis-audit.yml` workflow to run the new source inventory and include its output in the existing GIS review artifact. The new step is non-blocking to avoid breaking the already-established Biscayne extraction if one FWC service is unavailable. No new workflow was created.

Important metadata findings:
- URM v2.2 was released January 2025, but component map dates vary and must be read from source footprints.
- Level 0, Level 1, and reef-detail are overlapping representations of the same integrated map, not independent evidence.
- Artificial reef layer 12 represents deployment events, not reef polygons. FWC metadata states most records have not been independently confirmed and are not for navigation.
- Source service metadata reports WKID 6439; extraction outputs EPSG:4326.

CI runs [46731491722](https://github.com/markeetox/LUPITA/actions/runs/46731491722) and [46731499118](https://github.com/markeetox/LUPITA/actions/runs/46731499118) both passed. The regional extraction has not yet been executed; it is included in the existing manual workflow. Next: run that workflow, inspect feature counts/source vintage/geometry QA, then overlay positive White Grunt SSUs only. Candidate zero-only SSUs remain excluded from absence analysis. No production scores, species profiles, weights, gates, thresholds, NOAA endpoints, or API behavior changed.

## 2026-12-01 | White Grunt RVC row-level audit inspected

Inspected the downloaded NOAA ERDDAP artifact from [run 46703339084](https://github.com/markeetox/LUPITA/actions/runs/46703339084), plus the parent-validation JSON. Added [WHITE_GRUNT_RVC_ROW_AUDIT_2026-12-01.md](docs/WHITE_GRUNT_RVC_ROW_AUDIT_2026-12-01.md).

Verified extract summary:
- 5,250 rows; 2,066 SSUs; 944 positive SSUs; 1,122 zero-only candidate SSUs.
- Years in source YEAR: 2014, 2016, 2021, 2022, 2024; dates 2014-05-06 through 2024-11-15.
- 11 named survey habitat classes plus 9 SSUs with blank/unknown class.
- Fractional NUM values are present (2,640 rows); summed NUM is an analysis-ready abundance value, not a literal fish total.
- The helper `sample_year` field is inconsistent with source YEAR (zero/missing values and 677 mismatches); do not use it for grouping until its meaning is resolved.

Critical validation result: the parent-file report from run 46703339084 has overall_status `failed`, 0 successful years, and 3 failures (2014/2016/2021) caused by NOAA read timeouts. The workflow conclusion was green because it handled the source errors and uploaded the report, not because validation passed. Later run [46709459973](https://github.com/markeetox/LUPITA/actions/runs/46709459973) repeated extraction but failed at the optional legacy archive probe and skipped parent comparison.

Therefore all 1,122 zero-only SSUs remain unvalidated. Positive observations can support descriptive presence analysis, but no absence labels, negative training examples, prevalence rates, or scoring weights are derived. ERDDAP habitat labels are kept distinct from FWC Unified Reef Map classes.

Latest Python CI [46730058369](https://github.com/markeetox/LUPITA/actions/runs/46730058369) passed, including full tests and species-audit artifact generation. Audit summary: 130/130 profiles structurally valid, 0 compatibility issues, 127 NEEDS MODEL REBUILD, 3 NEEDS RESEARCH, 23 temperature-only pilots, 68 elevated active-evidence profiles.

Next: research-only FWC natural reef/hardbottom, artificial reef, seagrass, and sediment geometry inventory with source IDs/provenance/scale/CRS; then descriptive spatial comparison against positive White Grunt SSUs. No profile, score, factor, weight, gate, NOAA production endpoint, or published output changed.

## 2026-12-01 | Named-site longitude eligibility filter corrected

Implemented the approved minimal production correction in `pipeline/sites.py`: `score_sites()` now applies each profile's configured `lon_range` in addition to its existing `site_kinds` and `lat_range` filters. Longitude bounds are inclusive, matching the latitude-boundary behavior. Profiles with no `lon_range` retain their prior eligibility behavior.

Added regression tests in `tests/test_species_v2.py` covering west/east out-of-range candidates, both exact boundary values, an in-range candidate, and a profile without a longitude restriction. The tests isolate eligibility by replacing the scoring function, so they verify filtering rather than biological score behavior.

Commits: implementation `ff706114fc925216ef4fbd40333210e27c7eb2ba`; regression tests `bc7f4c5eac6c2a246d7d92960f7b2142e30efd42`.

Expected impact: the 52 out-of-range species-site rows identified in the 2026-11-30 published snapshot should no longer be eligible when the current profile bounds are applied. This must be confirmed by the next regenerated data export; the old published `data` branch snapshot is not changed by this `main`-branch code correction alone.

Verification: Python CI runs [46714349878](https://github.com/markeetox/LUPITA/actions/runs/46714349878) and [46714377129](https://github.com/markeetox/LUPITA/actions/runs/46714377129) both completed successfully. The full suite reports **363 passed**; the species audit reports 130 structurally valid profiles, 0 model-compatibility issues, and 130 still needing research/model rebuilding. The successful CI run uploaded audit artifact [15522193725](https://github.com/markeetox/LUPITA/actions/runs/46714349878/artifacts/15522193725).

No profile ranges, factors, weights, gates, source endpoints, NOAA ingestion, or habitat-scoring behavior were changed. The correction is on `main`; the published `data` branch and live app do not change until the existing hourly/manual `Pull ocean data` workflow runs and republishes predictions. That workflow runs hourly at 10 minutes past the hour and can also be started manually at https://github.com/markeetox/LUPITA/actions/workflows/pipeline.yml. Next: run that existing export workflow, then compare per-species site counts against the prior 185-row snapshot and verify that the 52 out-of-range rows are gone. Continue White Grunt geometry and validation research independently.

## 2026-12-01 | White Grunt audit run #46709459973: legacy archive probe timed out; alternate NOAA distribution route identified

Manual workflow [46709459973](https://github.com/markeetox/LUPITA/actions/runs/46709459973) completed with failure at the isolated 2021 legacy archive probe. ERDDAP extraction succeeded again with 5,250 rows, 2,066 SSUs, 944 positive SSUs, and 1,122 zero-only candidate SSUs. The probe's HTTP read timed out after its 25-second timeout; it did not establish that the URL is invalid. Parent comparison was skipped by design because the probe input was enabled. Artifact [15522140064](https://github.com/markeetox/LUPITA/actions/runs/46709459973/artifacts/15522140064) uploaded successfully.

The tested legacy URL is the same NOAA archive accession/version and file documented by InPort item 69165, but under the historical `nodc.noaa.gov/archive/arc0201` host. NOAA InPort's current distribution points to the NCEI host:

`https://www.ncei.noaa.gov/archive/accession/0253454/1.1/data/0-data/NCRMP_Florida_2021_Fish/Data_Sets/Analysis_Ready_Data/NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv`

That NCEI-hosted URL is already the configured 2021 parent source and also timed out in the earlier full-download attempt. NOAA's parent dataset record describes accession 0253454 as historical archive content and lists a 189.904 MB full-accession TAR download. A more promising independent route surfaced in NOAA/academic references: the SEFSC RVC analysis portal `https://grunt.sefsc.noaa.gov/rvc_analysis20/samples/index`, cited as a publicly available analysis-ready dataset portal. Direct web retrieval of that portal timed out during this research, so its current availability and whether it exposes the exact SEFCRI 2021 parent file remain unverified.

Decision: do not simply increase timeouts or keep retrying the same hostnames. Next investigate the SEFSC RVC analysis portal and its published data interface, then consider the 189.9 MB accession TAR only if the portal cannot provide the parent file. No NOAA production endpoint, validator source configuration, species scoring, or data was changed. The 1,122 zero-only SSUs remain unvalidated; missing target-species rows remain unknown, never zero.

Sources: NOAA InPort item 69165 / distribution metadata and NOAA InPort item 69160 (accession 0253454, archive package size and metadata); NOAA 2025 research report citing the RVC analysis portal, https://floridadep.gov/sites/default/files/FDOU%2051%20Phase%202B%20-%20Final%20Report%20-%2006-25-2025.pdf.

## 2026-12-01 | NOAA InPort distribution audit: 2016 alternate route not documented

Inspected the exact NOAA InPort record for the 2016 SEFCRI parent file, reached through the official SEFSC catalog hierarchy (item 66430). The record identifies `SEFCRI_2016_AnalysisReady.csv`, 18 MB, and documents the same NCEI URL already configured in `scripts/validate_white_grunt_parent_rvc.py`:

`https://www.ncei.noaa.gov/archive/accession/0169400/2.2/data/0-data/NCRMP_Florida_2016_Fish/NCRMP_Florida_2016_Fish/Data_Sets/Analysis_Ready_Data/SEFCRI_2016_AnalysisReady.csv`

The InPort item documents all required validator fields, including PSU, SSU, date, species code, NUM, and region. No legacy NODC alternate is listed in this record. Therefore, do not invent or construct an alternate 2016 URL from the 2021 directory pattern. The current 2016 source is catalog-confirmed; its GitHub-runner download remains unverified because the previous NCEI request timed out.

The isolated 2021 legacy URL probe is implemented and wired into the existing manual workflow, but has not yet been executed. The GitHub tool connection available in this session exposes read and file-write operations but no workflow-dispatch operation. The next external action is to run the existing [White Grunt RVC audit workflow](https://github.com/markeetox/LUPITA/actions/workflows/white-grunt-rvc-audit.yml) with `probe_2021_legacy_archive=true`. This probes only the first 64 KiB, validates the initial CSV header/row, and does not replace the configured NCEI source.

No code or source configuration changed during this metadata audit. No production endpoints, profiles, scoring, or data changed. The 1,122 zero-only candidate SSUs remain unvalidated; missing target-species rows remain unknown, never zero.

Source: NOAA InPort item 66430, https://www.fisheries.noaa.gov/inport/item/66430 (distribution lines 428-440; schema lines 70-115).

## 2026-12-01 | Added isolated probe for the catalogued 2021 legacy NOAA archive URL

Added `scripts/probe_noaa_archive_url.py` and five regression tests. The probe sends a bounded HTTP Range request (first 64 KiB, 25-second timeout), records HTTP status/content type/content length/content range, and checks the expected parent CSV columns plus the first data row. It rejects HTML responses, wrong schemas, incomplete rows, and unexpected HTTP statuses. It does not download the full 17 MB file or modify the configured parent source.

Extended the existing manual `White Grunt RVC audit` workflow with optional boolean input `probe_2021_legacy_archive`. When enabled, the workflow runs only the legacy URL probe and skips the three-year parent comparison; the existing ERDDAP extraction and artifact upload remain in place. Default behavior is unchanged. This is not a new workflow and does not change production data, NOAA endpoints, species scoring, or zero semantics.

Commits:
- Probe utility: [6ab09ba](https://github.com/markeetox/LUPITA/commit/6ab09baead3ff60e524b4a445af4747a626b588a)
- Probe tests: [53125ed](https://github.com/markeetox/LUPITA/commit/53125ed2e282ba2b231752e0b71874f9f680d756)
- Existing workflow input/conditional step: [8ec0758](https://github.com/markeetox/LUPITA/commit/8ec075817e8d8f0fa72208c04799024d5743ac3b)

Next: trigger the existing workflow manually with `probe_2021_legacy_archive=true`. A successful probe will establish that the candidate URL is reachable and its initial CSV schema matches the validator; it will not prove the entire file is intact or validate any White Grunt SSUs. Only after that should we consider a separate full-file download and parent comparison. The 1,122 zero-only candidate SSUs remain unvalidated; missing target-species rows remain unknown, never zero.

## 2026-12-01 | White Grunt audit rerun #46703339084: code healthy, NOAA parent downloads still unavailable

Manual workflow [46703339084](https://github.com/markeetox/LUPITA/actions/runs/46703339084) completed successfully in 5m43s. ERDDAP extraction succeeded and returned the expected 5,250 rows. Parent-validation step completed its bounded attempts for all three years, then emitted an overall `failed` report with 0 successful years and 3 failed years. Artifact [15517721870](https://github.com/markeetox/LUPITA/actions/runs/46703339084/artifacts/15517721870) uploaded successfully.

The failure mode has changed from the prior 502/redirect-loop pattern to read timeouts on every attempt:
- 2014 `sefcri2014_dat2.csv`: three attempts timed out.
- 2016 `SEFCRI_2016_AnalysisReady.csv`: three attempts timed out.
- 2021 `NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv`: three attempts timed out.

This confirms the duplicate-entrypoint fix and bounded retry logic are working. The workflow's green conclusion means the research step handled unavailable external sources as designed; it does not mean parent validation passed.

Official NOAA InPort record 69165 explicitly lists the 2021 parent file's NCEI download URL and separately gives a legacy NODC archive directory: `https://www.nodc.noaa.gov/archive/arc0201/0253454/1.1/data/0-data/NCRMP_Florida_2021_Fish/Data_Sets/Analysis_Ready_Data/`. The filename is `NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv`. This is a catalog-grounded alternate candidate, but direct access has not yet been verified; do not replace the configured source until a runner test confirms it returns the expected CSV. NOAA InPort record 66420 confirms the 2014 parent file and its 27 MB size, but lists only the NCEI download URL in the available record. The 2016 alternate route remains unverified.

Current scientific status unchanged: 1,122 zero-only candidate SSUs remain unvalidated. Missing target-species rows are unknown, not zero. No production NOAA endpoints, species scoring, or profiles changed.

Next action: use the existing manual workflow to test the exact catalogued 2021 legacy NODC file URL (and inspect 2016's InPort distribution metadata separately). Only promote a source URL after a successful download and basic CSV/schema validation. Do not retry all three NCEI URLs unchanged.

Sources: NOAA InPort 2021 distribution record https://www.fisheries.noaa.gov/inport/item/69165/full-list ; NOAA InPort 2014 file record https://www.fisheries.noaa.gov/inport/item/66420/full-list .

---

## 2026-12-01 | Validator fix passed CI; NOAA archive route investigation

Both Python CI runs triggered by the validator and regression-test commits completed successfully: [46702070839](https://github.com/markeetox/LUPITA/actions/runs/46702070839) and [46702077735](https://github.com/markeetox/LUPITA/actions/runs/46702077735). The completed test job reports **358 passed, 0 failed**; species profile audit and artifact upload also succeeded.

Further source review confirms the parent files are catalogued by NOAA InPort. The 2021 SEFCRI item (InPort 69165) lists both the NCEI archive file URL and a legacy NODC archive directory (nodc.noaa.gov/archive/arc0201/...) in its distribution description. The 2014 InPort item (66420) confirms the 27 MB CSV and its NCEI archive URL. NCEI's current Access pages warn that cloud migration is causing temporary data-access delays and that many data folders may be unavailable. These are credible leads for the repeated 502/redirect failures, but the legacy 2021 route has not yet been verified from a GitHub runner and no replacement URL has been committed.

Do not assume the NCEI generic Access Data Service can serve these archival CSVs; its documentation explicitly says only some datasets are available through that API. Next, test the catalogued legacy route and archive download options in a controlled runner request before changing source configuration. Keep the existing manual workflow and current per-source timeout/retry cap. Parent validation remains failed for 2014/2016/2021; all 1,122 candidate zero-only SSUs remain provisional. No production changes.

---

## 2026-12-01 | White Grunt validator duplicate execution and retry budget fixed

Inspection of manual run [46693352704](https://github.com/markeetox/LUPITA/actions/runs/46693352704) and the validator source found a concrete execution bug: `scripts/validate_white_grunt_parent_rvc.py` contained two identical `if __name__ == "__main__": main()` guards, causing the complete parent-validation pass to execute twice. This explains the repeated first-year download attempt after the JSON report had already been printed.

Fixed the script to contain exactly one entry-point guard. Also reduced the per-source download budget from five 180-second attempts to three 30-second attempts, retaining retry handling for transient HTTP/network failures. Worst-case connection timeout per source is now substantially bounded, allowing the three independent year checks to finish within the existing 25-minute job limit under ordinary retry delays. Added test assertions for the configured timeout and attempt count.

Commits: validator fix [f015a79](https://github.com/markeetox/LUPITA/commit/f015a796bffd2dfecd0ce524fc96bc82256be0dd); regression test [7beb737](https://github.com/markeetox/LUPITA/commit/7beb737ddecec851c744caf567f11e93be207d19). Python CI is expected to run from the push; result pending at documentation time.

The previous manual run [46693352704](https://github.com/markeetox/LUPITA/actions/runs/46693352704) successfully extracted 5,250 ERDDAP rows but failed to retrieve all three parent CSVs (2014, 2016, 2021) due repeated HTTP 502 responses and redirect loops; its run was cancelled after the job reached its time limit. Artifact [15513314368](https://github.com/markeetox/LUPITA/actions/runs/46693352704/artifacts/15513314368) was uploaded. No parent year was validated. The 1,122 zero-only SSUs remain provisional; missing target rows are still unknown, never zero. No production data, scoring, profiles, or NOAA endpoints changed.

Next: verify CI, then inspect the parent-file redirect chain / official NCEI file access route before another manual run. Do not simply increase the workflow timeout or repeat the same failing URLs.

---

## 2026-12-01 | White Grunt validator fix verified by CI

- Fixed parent-validator handling of alphanumeric NOAA PSU/SSU identifiers (for example, `3001U`); identifiers are preserved as normalized strings, while date fields remain integer-validated.
- Added regression coverage for alphanumeric sampling-unit IDs.
- Python CI runs [46682723819](https://github.com/markeetox/LUPITA/actions/runs/46682723819) and [46682748609](https://github.com/markeetox/LUPITA/actions/runs/46682748609) both passed.
- The expanded White Grunt RVC workflow is manual-only (`workflow_dispatch`) and is ready on `main`, but has not yet been relaunched. The current GitHub connection does not expose a workflow-dispatch action. Parent-file comparison and artifact review remain pending.
- No production scoring, species profiles, runtime behavior, or raw observations changed.

## 2026-12-01 | Fix alphanumeric SSU identifier handling after first parent audit run

Manual run [46681152237](https://github.com/markeetox/LUPITA/actions/runs/46681152237) extracted ERDDAP observations successfully, then failed at the new validator's ERDDAP key load because `PRIMARY_SAMPLE_UNIT` includes alphanumeric IDs (first failing value `3001U`). The validator incorrectly cast PSU and SSU identifiers to integers. Updated both parent and ERDDAP key construction to preserve normalized identifier strings; date fields remain integer-parsed. Added a regression test for alphanumeric PSU/SSU IDs.

Commits: `773047f`, `547a290`. CI runs [46682723819](https://github.com/markeetox/LUPITA/actions/runs/46682723819) and [46682748609](https://github.com/markeetox/LUPITA/actions/runs/46682748609) were still pending at time of entry. Do not rerun the manual audit until tests pass. Parent data have not yet been validated; all candidate zero-only SSUs remain provisional.

## 2026-12-01 | White Grunt parent zero-validation workflow added

Identified NOAA InPort parent analysis-ready files for SEFCRI 2014 (66420), 2016 (66430), and 2021 (69165). Added `scripts/validate_white_grunt_parent_rvc.py` to download each official CSV, construct the year-specific SSU universe, aggregate White Grunt `NUM`, and distinguish explicit target-species zero rows from missing target rows and SSUs outside the parent universe. Extended the existing manual `white-grunt-rvc-audit.yml` workflow rather than creating another workflow. Added unit tests in `tests/test_white_grunt_parent_rvc.py` and documented the method in `docs/WHITE_GRUNT_PARENT_ZERO_VALIDATION_2026-12-01.md`.

Commits: validator `3d1b656`; workflow `9447d04`; tests `79f6041`; validation plan `2e61c7f`. Python CI run [46678047282](https://github.com/markeetox/LUPITA/actions/runs/46678047282) completed successfully; the full test suite passed. Direct NOAA CSV downloads were blocked in the assistant environment, so the parent comparison has not run yet; the GitHub Actions runner will perform the downloads on the next manual audit. The 1,122 candidate zero-only SSUs remain provisional. No raw data or production/model changes.

## 2026-12-01 | White Grunt RVC extraction rerun verified; zero semantics research refined

Manual workflow [46675924219](https://github.com/markeetox/LUPITA/actions/runs/46675924219) completed successfully on `main` and regenerated artifact `white-grunt-rvc-audit` (ID `15502838583`, expires 2026-12-15). Downloaded and independently checked both artifact files: the CSV has 5,250 rows, matching the JSON summary. Corrected summary fields are present: 2,066 SSUs, 944 positive SSUs, 1,122 zero-only candidate SSUs, 2,640 fractional `NUM` rows, and `sum_num=3876.34` (derived abundance-value sum, not literal fish count). All rows have the SSU grouping identifiers. The 2024 extract still has missing `RUGOSITY_CD` on all 833 rows. No raw fish observations were committed.

Zero semantics remain deliberately unresolved for this exact consolidated, multi-year Florida extract. NOAA ERDDAP metadata defines `NUM` as individuals of a species/length observed in an SSU and identifies `STATION_NR` as the secondary sampling unit. The SEFCRI 2012–2016 report describes the two-stage PSU/SSU design and averaging of adjacent buddy-team counts. NCRMP/RVC analysis-ready documentation says zeros are included for species not observed, but this does not yet prove identical zero-row construction across every year in this consolidated table. Keep all 1,122 zero-only SSUs labelled candidate non-detections until the dataset-specific parent/sample universe is matched. No scoring or production profile changes.

Next: compare the consolidated extract against NOAA's year-specific SEFCRI analysis-ready data, sampling-grid/sample metadata, and data dictionary; determine whether every surveyed SSU receives a species-zero row and whether the same processing applies in 2014, 2016, 2021, 2022, and 2024. Preserve survey year and stratum; do not treat absent rows as absences.

Sources reviewed: NOAA ERDDAP schema; FDEP SEFCRI 2012–2016 survey-design report; NOAA/NCRMP RVC analysis-ready metadata. See [workflow run 46675924219](https://github.com/markeetox/LUPITA/actions/runs/46675924219).

## 2026-12-01 | RVC summary semantics corrected; CI passes

Updated `scripts/audit_white_grunt_rvc.py` so the JSON summary uses explicit SSU terminology (`ssu_count`, `positive_ssu_count`, `zero_only_ssu_count`) and `sum_num` rather than mislabeling the sum as literal individual fish. Added diagnostics for fractional NUM values and inconsistent `sample_year` values. Tests cover fractional abundance values, zero/mismatched sample years, and missing SSU identifiers. CI [run 46674253737](https://github.com/markeetox/LUPITA/actions/runs/46674253737) passed: **348 passed, 0 failed, 115 warnings**; species profile audit and artifact upload also succeeded. The first NOAA extraction artifact remains valid as a raw-row snapshot, but its original JSON summary predates these corrected labels. Re-dispatch the manual audit once to regenerate a summary using the corrected extractor. No production scoring/model behavior changed.

## 2026-12-01 | First White Grunt NOAA RVC extraction succeeded and artifact audited

Manual workflow [46673362563](https://github.com/markeetox/LUPITA/actions/runs/46673362563) succeeded after the ERDDAP URL-encoding fix. Artifact `white-grunt-rvc-audit` (ID `15501946539`, 71.4 KB; expires 2026-12-15) contains 5,250 rows and a JSON summary. Exact match: `Haemulon plumierii`, common name `white grunt`, species code `HAE PLUM`, SEFCRI, 2014–2024 query.

Artifact audit: 2,066 SSU keys, 944 positive and 1,122 zero-only candidate SSUs (45.7% provisional positive share); 2,124 zero rows and 3,126 positive rows; survey years 2014, 2016, 2021, 2022, 2024. The extracted footprint spans Broward-Miami through Martin and includes 11 named reef/hardbottom habitat categories plus 21 rows with unknown habitat. 2024 rugosity is missing for all 833 records.

Caught two interpretation issues before modeling: 2,640 `NUM` rows are fractional, consistent with NOAA RVC analysis-ready averaging/distribution methods, so `sum(NUM)=3,876.34` is not a literal fish total; and `sample_year` is inconsistent (677 records say 2020 while `YEAR` and survey date say 2021; 1,617 rows have zero). Use `YEAR`/ `Date_UTC`; treat `sample_year` as flagged. Updated the extractor summary labels/diagnostics and tests to call sample units SSUs and report `sum_num`, fractional counts, and year anomalies. The provisional zero-only SSUs still require verification against the full NOAA sample universe. No raw observations committed; no production profile/scoring/runtime changes.

Next: verify zero semantics and SSU denominator against NOAA sample/boatlog metadata; reconcile `NUM` and `sample_year` processing; compare 2014/2016 subset to the published 2012–2016 SEFCRI report only after matching denominator/method; keep juvenile nursery model separate.

## 2026-12-01 | Fixed NOAA ERDDAP query URL encoding

Manual extraction run [46670842814](https://github.com/markeetox/LUPITA/actions/runs/46670842814) failed with HTTP 400 before CSV parsing. Inspection of the generated URL found unescaped double quotes in string constraints and unescaped comparison operators. Updated the ERDDAP URL builder to percent-encode these characters while preserving query separators, and updated URL tests. Confirmed the requested column names against NOAA's current dataset variable listing. Python CI [46671192714](https://github.com/markeetox/LUPITA/actions/runs/46671192714) is running. Extraction remains unverified; no fish observations or artifacts were produced, and no production model/scoring data changed.

## 2026-12-01 | Corrected NOAA ERDDAP CSV parsing in White Grunt extractor

Reviewed the NOAA NCEI ERDDAP dataset metadata and caught a parser defect before the first data extraction: ERDDAP `.csv` output includes a second row containing units, so passing it directly to `csv.DictReader` would count that row as data. Updated `scripts/audit_white_grunt_rvc.py` to validate and skip the units row, and added regression tests for valid and malformed units rows. Metadata confirms `NUM` is species count within an SSU, `STATION_NR` is the SSU identifier within a PSU, and `RUGOSITY_CD` applies only to SEFCRI. Data coverage is 2014-05-06 through 2024-11-26. CI is pending; no raw data, species profile, scoring, production source, or published output changed.


## 2026-11-28 | Clarified NOAA Table 5 sample-size meaning

Re-reviewed the primary NOAA OAR-AOML-48 report. Table 5 explicitly defines n as site sample size; Southern Flounder n=12 is not an individual-fish count. Methods separately describe all sportfish caught in every tow being identified/measured/counted and a subset of 12 stations per month from 2009 onward where all organisms under 100 mm were preserved for lab identification. Do not conflate the 12-station collection subset with Table 5's species-specific site-sample n. ERDDAP's main species table has nine Southern Flounder sample rows, each SpeciesCount=1, through 2016-11-12; the report spans 2004-2019. Later years are a plausible but unverified explanation for the three-row gap. No rows imputed; no model/profile/mask/scoring/production change. Primary source: https://repository.library.noaa.gov/view/noaa/28764/noaa_28764_DS1.pdf

## 2026-11-28 | Acquisition run 5: workbook still blocked

- Manual run [46168260876](https://github.com/markeetox/LUPITA/actions/runs/46168260876) succeeded on `main`, SHA `97d1c7419d31ae2f1c8aaaa717b67cb83681aa92`.
- Artifact `south-florida-public-evidence`, ID `15272448030`, 28,887,331 bytes; expires 2026-12-12.
- Both standard and browser-header fallback requests for the NOAA/AOML June 2019 XLSX returned HTTP 403. Workbook absent; not audited.
- Re-audited artifact ERDDAP main species table: 11,473 rows; nine exact `Paralichthys lethostigma` rows, each SpeciesCount=1. Distinct name combinations show only Southern Flounder and Gulf Flounder among Paralichthys/flounder taxa; no alternate target alias in this export.
- NOAA report Table 5 n=12 remains unreconciled with nine ERDDAP rows; ERDDAP coverage ends 2016-11-12 while report covers 2004–2019. Do not assume the three-row difference is from later years.
- Next: recover a verifiable current NOAA/AOML workbook link or accessible public copy. If unavailable, preserve the limitation and proceed with the nine-record dataset as its own bounded evidence set. No raw files or model/scoring/profile/mask/production changes.

## 2026-11-28 | NOAA workbook HTTP 403 and browser-header fallback

Inspected successful acquisition run [46160840439](https://github.com/markeetox/LUPITA/actions/runs/46160840439), source SHA 92491226ff379597cb50b1cfcf3b05873f355a4f, artifact 15269970886. NOAA ERDDAP, NPS, FWC/FIM, and Florida Museum sources were acquired; the NOAA/AOML June 2019 workbook returned HTTP 403 after the standard request retries and is absent from the artifact. Updated scripts/acquire_south_florida_public_evidence.py to retry the same public workbook URL with a browser User-Agent, XLSX-compatible Accept header, and official NOAA/AOML data-products Referer. Both request failures are retained in the acquisition summary if the fallback also fails. Next: manually dispatch the workflow, inspect whether the workbook is present and valid, then audit sheets, coverage, taxon aliases, sample keys, and salinity values. If still blocked, locate the current official public download endpoint. No raw data or scientific/model behavior changed.

## 2026-11-28 | NOAA Florida Bay ERDDAP/report coverage gap and 2019 workbook acquisition target

Inspected NOAA Technical Report OAR-AOML-48 and current NOAA/AOML ERDDAP metadata. The report's Table 5 summarizes Southern flounder detections across the 2004–2019 program (n=12 site samples), while the main ERDDAP species-sample table ends on 2016-11-12. The nine exact-name ERDDAP rows therefore do not span the full report period, and the count discrepancy remains unresolved. Located the NOAA/AOML June 2019 workbook URL, independently cited by a 2023 peer-reviewed paper: `Master-Juvenile-Sportfish-NOAA-updated-06.11.19.xlsx`. Updated the read-only acquisition script to download this workbook into the expiring artifact, keeping it distinct from the ERDDAP exports. The workbook has not yet been downloaded/audited in a workflow run. Next: manually dispatch the acquisition workflow and compare workbook coverage, exact taxon/code rows, sample keys, and salinity statistics against ERDDAP and report Table 5. No species profile, mask, scoring, confidence, ingestion, production-source, or publishing behavior changed.

## 2026-11-27 | Later FWC annual reports confirm Florida Bay FIM period and identify original reports

Reviewed the official 2021 and 2023 FWC/FWRI FIM annual data summary reports. Both independently identify Florida Bay sampling as a historical 1993–1997 program; the later routine monitoring areas listed in these reports do not include Florida Bay. The 2023 report bibliography identifies the original 1994, 1996, and 1997 FIM annual data summary reports (published 1995, 1997, and 1998 respectively). The 1994 report is separately cited as 451 pages in a NOAA technical memorandum. These are now explicit retrieval targets for the next acquisition request. None of these later summaries provides the underlying Southern flounder sample-level catch/zero-catch records. No species profile, mask, scoring, confidence, ingestion, production-source, or publishing behavior changed.

## 2026-11-27 | Florida Bay FIM survey design and data-access review

Reviewed the 2019 FWC/FWRI-authored SEDAR64-DW-03 paper on Florida Bay FIM surveys. It reports fixed-station sampling at 31 stations in Everglades National Park from 1994–1997, with three samples/site/month Aug 1994–Dec 1995, then one/site/month; one station dropped Jan 1997 and 30 stations continued through Oct 1997. It reports 2,636 fixed-station samples (1,367 seine, 1,269 trawl). SRS monitoring also began in 1997, with 27 sets/month across five ecological zones; 130 seines and 140 trawls were completed in 1997. Sampling ended after October 1997 because the ENP collecting permit was not renewed. The paper concerns yellowtail snapper and does not publish a Southern flounder catch table.

GSMFC Publication 247's statement of no Southern flounder in 1994–1997 Florida Bay FIM samples remains a secondary report of unpublished FWC/FMRI data. The 2019 paper establishes survey effort/design context, not the species-specific zero-catch count. FWC's public statewide SRS GIS export is filtered to records with CNT > 0, so absence from that layer cannot establish zero catch or the sample denominator. The original FIM sample/gear and species catch records, including zero-catch and invalid samples, are still required.

The Florida Museum BioGator public listing provides core metadata for UF 164232 (Buttonwood Canal, 1962), UF 142820 (Port Everglades, 1960), and UF 233907 (Port Everglades, 1959). The museum's collection database contact page directs complete-record/locality requests to Collection Manager Rob Robins (rhrobins@flmnh.ufl.edu). Collection standards say specimen lots are linked through collector field numbers and that former labels and collector/determiner inserts are retained. Full labels and identification history remain unverified.

Added `docs/FLORIDA_BAY_FIM_EFFORT_REVIEW_2026-11-27.md` and updated the current project status. Next acquisition tasks are to request full specimen records/label images from the Florida Museum and the original Florida Bay FIM sample-level data and methods/QA documentation from FWRI FIM. No profile, mask, scoring, confidence, ingestion, production-source, or publishing behavior changed.

## 2026-11-27 | Florida Museum and South Florida distribution review

Reviewed the public UF FLMNH Ichthyology collection search and GSMFC Publication 247. The UF collection listing includes exact *Paralichthys lethostigma* entries at Port Everglades (UF 233907, 1959; UF 142820, 1960) and Buttonwood Canal in Everglades National Park (UF 164232, March 1962), plus southwest Florida records near Sanibel, south of St. Petersburg, Boca Grande, Old Tampa Bay, and Placida. GSMFC Publication 247 separately summarizes two Caloosahatchee River estuary specimens, two Florida Bay specimens reported by Tabb and Manning (1961), no Florida Bay detections in routine monthly FWC/FMRI monitoring from 1994–1997 (as unpublished data cited by GSMFC), and a 1998 specimen approximately 16 km north of Marathon.

Interpretation: the historical records reject a hard South Florida absence boundary, but they do not establish a dense, continuous, or currently established population. Range summaries and a peer-reviewed population-genetics paper describe a southern Florida distribution/connectivity break; this can coexist with rare historical records and local survey non-detections. Keep museum records, published historical reports, and survey non-detections as separate evidence classes. Do not create an absence polygon or change species scoring/profile behavior.

Added `docs/FLORIDA_SOUTHERN_FLOUNDER_VOUCHER_REVIEW_2026-11-27.md` and updated the project status. Remaining evidence work: obtain original specimen labels/full metadata for the South Florida catalog entries and locate the underlying FWC/FMRI Florida Bay monitoring dataset or methods report.

## 2026-11-27 | SEAMAP haul quality and 56-minute tow review

GSMFC's March 2010 SEAMAP Subcommittee minutes state that HAULVALUE indicates whether a trawl was good or bad. The archive contains G (38,220), B (39), and null (23,721); within the 4,805 NOAA Gulf matches, 161 are G and 4,644 are null, with no B values. Thirty-six of 39 B records have comments describing gear/tow problems, and two explicitly say “BAD TOW.” However, some G records also have comments about unrepresentative tows or serious gear problems, so HAULVALUE is not a standalone validity guarantee and the formal codebook is still needed.

One 2024 sample (017-2401-00018) records a single 56-minute tow; its timestamps span 56m21s. Current public survey descriptions document standardized 30-minute tows. This is flagged for data-steward review, not automatic rejection. No profile, scoring, mask, ingestion, production-source, or publishing behavior changed.

## 2026-11-27 | Ten NOAA SampleID cruise discrepancies resolved

Revisited the ten vessel-35 records previously excluded because the NOAA SampleID cruise segment was `2001` while the literal SEAMAP match pointed to a December 2020 cruise. The mismatch is isolated to that cruise-number segment: all ten NOAA points independently match vessel 35, station numbers 12–18 and 20–22, and SEAMAP cruise `2101` in 2021. All ten match survey year and exact depth; NOAA point positions are 18.5–61.7 m from the SEAMAP tow midpoints. Each corrected station has ST shrimp-trawl gear, 30 minutes fished, no operation code, positive total live catch (3.3–33.6 kg), and 7–38 biological records for other taxa, with no Southern flounder BGS record.

The corrected crosswalk now covers all 4,805 NOAA Gulf samples: 277 positive WTCPUE samples have matching Southern flounder BGS records, and all 4,528 zero-CPUE samples have other-taxa catch records but no Southern flounder BGS record. The NOAA source SampleID strings were not rewritten; their cruise-component discrepancy remains documented for the data steward. Updated the crosswalk analysis and current project status. No species profile, geographic mask, scoring, confidence, ingestion, production-source, or publishing behavior changed.

## 2026-11-27 | SEAMAP original haul metadata and data-access review

Identified the original survey programs behind the DisMAP Southern flounder layers and documented their methods, effort standards, quality-control implications, and data-access paths in [NOAA_SEAMAP_HAUL_METADATA_REVIEW_2026-11-27.md](NOAA_SEAMAP_HAUL_METADATA_REVIEW_2026-11-27.md).

- Gulf layer: SEAMAP Gulf Summer Shrimp/Groundfish bottom-trawl survey. Published protocol documents 30-minute bottom-time tows (post-2010 design), a 42-foot trawl, target speed 2.5–3 knots, random station selection with proportional allocation by bottom area, and station/catch fields. Original haul validity, actual tow distance, swept area, operation codes, and source-to-DisMAP SampleID crosswalk still need to be requested.
- Southeast seasonal layers: SEAMAP South Atlantic Coastal Trawl Survey. Published methods document daytime 20-minute tows, target 2.5-knot speed, paired 75-foot Falcon trawls, inner-stratum depth limits, and a swept-area formula using 13.5 m net opening width multiplied by tow distance. The method says to omit tows whose swept area cannot be estimated accurately. Beginning in 2021, only one net's catch was processed while the other net's tail bag was untied; in 2023 the survey moved from three seasonal cruise windows to two combined windows.
- SEAMAP-SA data access requires an account after reviewing the Intellectual Property Protocol. Gulf SEAMAP verified, non-confidential records are conditionally available by request.

This establishes a much clearer interpretation framework, but it does not independently validate each zero-CPUE sample. Request original station/tow records, validity flags, tow duration/distance, gear/net mensuration, swept-area values, operation codes/comments, full catch records, and verified SampleID crosswalks. Preserve the zero-CPUE interpretation as sample-level no-catch only. No raw haul data were acquired and no species profile, mask, scoring, confidence, ingestion, production source, or publishing behavior changed.



## 2026-11-27 | NOAA extractor CI regression suite passes

GitHub Actions run [46018451314](https://github.com/markeetox/LUPITA/actions/runs/46018451314), including the compound common/scientific-name matching test, completed with **336 passed, 0 failed** and 115 warnings. The subsequent commit 848ad0fbcbd375742da8dbcad7637bfaa72226c2 changes zero-match behavior so the workflow preserves/uploads the diagnostic report instead of failing before artifact upload; its CI run 46018508487 was still in progress at this log update. The manual NOAA extraction workflow has not yet been dispatched and no observations have been downloaded.
## 2026-11-27 | NOAA extractor false-positive fix and CI verification

The first CI attempt for the initial extractor failed the new test that rejects generic "flounder" matches; the existing species profile contains that one-word alias. Corrected matching to ignore generic one-word aliases and match full common/scientific names, including combined name strings. Fixed distinct-value pagination so it does not assume the query result includes ObjectID. Changed zero-match behavior to retain/upload the diagnostic report rather than failing before artifact upload. Added a compound-name regression test.

Corrected CI run 46018358533 passed 335 tests, 0 failed; species audit and artifact steps succeeded. The newest run includes the additional compound-name test and latest no-match behavior and was still in progress at log time. Latest extractor hardening commit 848ad0fbcbd375742da8dbcad7637bfaa72226c2. Manual NOAA extraction has not yet been dispatched; no NOAA observations have been downloaded.
## 2026-11-27 | NOAA Southern flounder read-only extractor implemented

Added a manual GitHub Actions workflow and read-only Python extractor for the four NOAA DisMAP Gulf/Southeast seasonal point layers. The script reads the common/scientific name from the existing Southern flounder profile, discovers distinct NOAA values in Species/CommonName/SpeciesCommonName/CommonNameSpecies, and matches complete target names (not generic "flounder"). No separate species-filter table was found in the repository tree, so the existing profile is used as canonical taxon-name source.

Outputs are target observation CSVs, same-SampleID context CSVs, and an extraction report with matched field values, year/season/stratum counts, coordinate/depth/WTCPUE completeness and summary statistics. Same-SampleID context is not interpreted as complete tow effort or valid non-detection coverage. Workflow uploads a 14-day artifact and does not commit raw records. Added six focused unit tests for exact-name matching and false-positive rejection. CI inclusion updated.

Commits: extractor d48a6d6d13f041f1bd6b2a7245943790c0f4808b; hardening 5932d4cad7a31b9be562ead6ab0e2b37a91db532; manual workflow 2190ff34d86e9f5869a45af72650c5bd48ad1f0a; Python CI path update d0a3b7100211e012b22e662e1321affc9fad3df0. Python CI runs 46018349544 and 46018358533 were in progress when logged. The manual extraction workflow has not yet run; no NOAA observations have been acquired. No production, profile, scoring, confidence, mask, ingestion or published data changed.

Next: verify Python CI, manually dispatch the NOAA extraction workflow, inspect its temporary artifact, then determine whether independent tow-effort/non-detection data are available.
## 2026-11-27 | NOAA Southern flounder survey coverage and point layers identified

Confirmed from NOAA Fisheries' June 2026 DisMAP technical report that Southern flounder (Paralichthys lethostigma) is listed for the Gulf of Mexico and Southeast U.S. Shelf Fall, Spring, and Summer survey products. The report documents the survey-year/stratum filters: Gulf summer series 1982–2025 with years before 2010 excluded, 2022 dropped, and strata retained when sampled in 13 years from 2010–2025; Southeast Fall 1989–2025 with strata sampled >33 years; Spring 1989–2025 with 1989 dropped and strata sampled >=30 years; Summer 1989–2025 with 2021 dropped. DisMAP species inclusion thresholds depend on catch frequency in tows and survey years, so module inclusion is not an occupancy polygon or proof of absence elsewhere.

Identified NOAA InPort 69743, Survey Catch-per-unit-effort CURRENT, and its current ArcGIS point-level survey layers for Gulf of Mexico and Southeast Fall/Spring/Summer. The point schemas expose species, common-name fields, sample ID, year/time, WTCPUE, stratum, latitude, longitude and depth. The separate Indicators service is a summary table, not the raw survey point layer. NOAA metadata lists CC0-1.0. The query endpoint could not be retrieved in this session, so no species-specific records/counts were downloaded. DisMAP IDW uses a 200 km search radius, 10–15 sampling sites, a five-year time window and 2 km grid cells; interpolated surfaces fill unsampled space and must not be used as hard occupancy masks. Species Persistence remains flagged as a preliminary pilot.

Florida Museum IPT currently reports 241,689 collection records under CC-BY-NC 4.0; archive records still have not been acquired. Updated the geographic mask design review and project status with the NOAA coverage, layer schema, limits and next acquisition steps. No raw records, profiles, masks, scoring, confidence, ingestion or production behavior changed.

Next: retrieve/query the four NOAA point layers, resolve the Species string value using the current Species Filter table, obtain survey tow-effort footprints, then audit Southern flounder observations by region, season, year and stratum. Do not draw a mask until observations and sampling effort have been reviewed together.

## 2026-11-25 | Occurrence-data acquisition routes identified

Identified Florida Museum Ichthyology's Darwin Core Archive as the leading candidate for georeferenced voucher records (CC-BY-NC 4.0), and NOAA Fisheries DisMAP as a candidate for survey-informed distribution context. Clarified that the USGS NAS occurrence API is for its Nonindigenous Aquatic Species database; the NAS species fact sheet can inform range review, but its occurrence API is not a primary source for native Florida southern flounder occurrence and missing records cannot indicate absence. No raw records downloaded or committed; no mask or model behavior changed. Research details added to `docs/SPECIES_GEOGRAPHIC_MASK_DESIGN_REVIEW_2026-11-25.md` in commit `7ecb97d91d9cbe9cd6c4736f083510b5c9e2ece2`. Next: inspect Florida Museum records and verify DisMAP survey coverage/effort.

## 2026-11-25 | Species-specific geographic mask design review

Reviewed authoritative and agency sources for Southern flounder and white sturgeon and documented the evidence and spatial-mask requirements in [SPECIES_GEOGRAPHIC_MASK_DESIGN_REVIEW_2026-11-25.md](SPECIES_GEOGRAPHIC_MASK_DESIGN_REVIEW_2026-11-25.md), commit `8c08aabb032386b2c9cad169e49059a8c23490b8`.

Southern flounder: SCDNR and USGS NAS support a discontinuous Florida range (Atlantic occurrence to the Loxahatchee/Jupiter Inlet area, a gap south and around the peninsula tip, and a separate Caloosahatchee Estuary/Gulf occurrence). Seafood Watch 2023 repeats the gap but is not an independent geospatial dataset. FWC supplies habitat context but no polygon; Florida Museum's broad Florida distribution summary requires reconciliation against underlying georeferenced records; the 2021 NC FMP supports distinct Atlantic/Gulf population contexts. No source reviewed supplies a ready-to-use authoritative coastal occupancy polygon. Do not infer coordinates from named endpoints or turn occurrence-point convex hulls into occupancy boundaries.

White sturgeon: CDFW, CA Marine Species Portal and WDFW describe a broad coastal range but dominant riverine/estuarine use and only occasional open-coast movements. The current SST/ETOPO marine grid lacks river flow, channel hydraulics and estuary habitat. A geographic mask alone would not correct this model-domain mismatch. Evaluate exclusion from the marine-grid product versus a separately designed river/estuary model; no deactivation or catalog change made.

Documented future mask requirements: optional/backward-compatible, versioned WGS84 geometry with provenance, multiple disjoint polygons and holes, explicit edge semantics, synthetic tests, before/after eligible-cell audit, and no change to scoring factors/weights/gates/confidence. No profile, scorer, data-source, ingestion, or publication behavior changed. Browser smoke test passing was user-reported; the exact run/artifacts have not yet been independently inspected in this update.


## 2026-11-25 | No-favorable-areas assertion moved to correct UI scope

Manual browser run [45707532332](https://github.com/markeetox/LUPITA/actions/runs/45707532332) again timed out in both desktop and mobile at the Gopher rockfish check. Artifact screenshots show the correct status rendered in the **Target Predictions** panel as “Gopher rockfish: No favorable areas right now.” The test incorrectly searched only `#opportunityContent`, the separate modeled-opportunities card container, which instead says there are no modeled areas for the selected species in the region. No uncaught browser errors or failed API-v1 responses were recorded. Changed the assertion to inspect rendered page text for both the species and no-favorable-areas meaning. This is a test scope fix only; no application behavior, species data, scoring, or model logic changed. Next: rerun the manual frontend live smoke workflow and review desktop/mobile artifacts. Browser QA remains pending.

## 2026-11-22 | Live desktop/mobile browser QA harness

Added `scripts/frontend_live_smoke.mjs` and manual workflow `.github/workflows/frontend-live-smoke.yml`. The workflow uses Playwright 1.55.0 + Chromium against the public LUPITA URL in desktop (1440×1000) and mobile (390×844) browser contexts. Checks cover published species catalog load, Spanish mackerel opportunity ranking and measured buoy context, card-to-detail-sheet navigation, Gopher rockfish no-favorable-area messaging, opportunity distance refresh after map panning, explicit non-catch-probability disclaimer and prediction-time versus current-buoy separation, mobile control-sheet viewport/scroll behavior, uncaught browser errors and failed API-v1 responses. Separate opportunity, area-detail and final-state screenshots plus JSON results are uploaded for 14 days. The workflow has not yet been dispatched; the user must run it from GitHub Actions. Python CI run [45037948643](https://github.com/markeetox/LUPITA/actions/runs/45037948643) passed all three JavaScript syntax checks and 329 Python tests, 0 failures. The follow-up run [45038221665](https://github.com/markeetox/LUPITA/actions/runs/45038221665) passed the JavaScript syntax-check step but its Python test suite remained in progress at last inspection. The regular Python CI now syntax-checks the smoke script. Commits: script `365a8616324010204200f8d880b487407ac7b197`; workflow `4662991784fd5405a2ee7246223fed5f00f68626`; corrected workflow expression `b77303d62115d1a129830c2829a9dab1674b96f2`; panning assertion `1b609964dd21d79eca013b06ad2828130a809d9f`; screenshot coverage `65b5652b1671b1d34aa40a3687723b8ae0ef3d40`; CI syntax check `de09ff09161cdae1e2b62a6ad05d170995f7f855`; CI trigger path `a8aba194f3dedbfc7aa18e121631d7941ce1346f`.

## 2026-11-22 | API v1-backed species opportunity shortlist

Found that the published `data` branch has an empty root `fish.json`, while `api/v1/index.json` contains the live prediction catalog: 130 species, 125 with modeled areas, 5 with no favorable areas and 960 areas total (snapshot generated 2026-11-22 11:06:59 UTC). This meant the existing frontend's legacy `fish.json` dependency could leave the map without modeled areas even though the versioned API was populated.

Added `web/lupita-data-adapter.js` to normalize API-v1 species detail files for the existing MapLibre spot/map/detail components and rank by habitat-match score, then distance from map center for ties. The frontend now falls back to `api/v1/index.json` when legacy `fish.json` is empty/unavailable, lazily loads only selected species detail files, caches them in memory, and shows up to three top habitat-match areas per selected species in the current region. Opportunity cards show model confidence, distance, declared profile evidence labels and any measured buoy input/station/time attached at prediction; selecting a card opens the existing detail sheet and centers the map. The nearby-conditions panel remains a separate live buoy view.

Added `tests/test_frontend_opportunity_adapter.py` for API-v1 normalization, coordinate rejection, species scoping and score/distance ranking. Updated `.github/workflows/python-tests.yml` to syntax-check the standalone adapter as well as the inline map client. Commits: adapter `805535ae01f7e5d5bd2b967aa65624cbdc101d83`; tests `f06a44db267bb95eaec68f2899e86381fe65fa6e`; UI integration `11566d3090aa1bdf95aca55d9432a1b490d9e41c`; robustness `c0059d7851a154055dce2f6f474cbde025087ea2`; CI `0b2fa1be968a823dacf69990526a52daf04f6a53`. No scoring, species profiles, production ingestion or source configuration changed. Vercel reports a successful deployment for final web commit `51ce8e128c76c29b9fedae2f8c13172662142626`. Node smoke checks of the adapter normalization and score/distance ranking passed. Python CI run [45037594236](https://github.com/markeetox/LUPITA/actions/runs/45037594236) then completed successfully: inline map-client and standalone adapter JavaScript syntax checks passed; **329 Python tests passed, 0 failed, 115 warnings**; species audit artifact 14760391654 was uploaded. The audit reports 130 structurally valid profiles, 0 compatibility issues, and all 130 still needing research or model rebuilding. Desktop/mobile interaction QA remains pending.

The follow-up web commits `c0991020cd6a19ffbdb5d4025198298a135096a3` and `51ce8e128c76c29b9fedae2f8c13172662142626` also refresh opportunity distances after map panning, constrain the top sheet to a scrollable 88vh maximum, and fetch selected-species detail records in batches of eight to avoid bursting 130 simultaneous requests in Nola Mode. Vercel reports successful deployments for both changes.\n\n**Next:** verify the Python tests workflow, then manually inspect desktop/mobile behavior with Spanish mackerel and one multi-factor species, including a no-favorable-area species and map pan/region change.

## 2026-11-22 | Nearby marine conditions panel

Added a user-facing **Nearby conditions** panel to `web/index.html`, using the already-published `latest.json` buoy array. No new external feed or production ingestion was introduced.

- Shows the three nearest reporting stations with usable water-temperature, wind, or wave observations, ranked by haversine distance from the current map center.
- Displays water temperature in °C and °F, wind speed/direction, gusts, wave height in metres and feet, station distance, and separate ages for water-temperature and wind/wave observations.
- Refreshes the nearest-station ranking when the map view changes; the map center is the explicit reference point, not the user's device location.
- Clicking a station card opens the existing full buoy detail sheet.
- Missing fields remain marked unavailable; no interpolation or inferred values are shown. Future/invalid timestamps are handled explicitly.
- The panel uses the existing NOAA buoy publication path and retains station-level provenance through station ID and observation timestamps.

Frontend commits: `11c530fb21e74678d21487ce61fc238a3e5b0681` and `468c6dc089803e8a3238aae2a6a331ee74e5a9e3`. CI and deployment checks are triggered by the frontend update; results to be recorded after completion.

No prediction scores, species profiles, environmental source configuration, or production data were changed.

---

## 2026-11-22 | South Florida first-visit map region

Added a dedicated **South Florida & Florida Keys** region to the map selector (24.0–28.5°N, 83.5–78.0°W) and made it the default for first-time visitors. Existing saved region preferences are retained, and the broader US Southeast, Gulf, Pacific, Northeast, Canada, and all-coasts options remain available. No scoring, species, or environmental data behavior changed. Frontend commit: `85bcbccb50cc4e4286414f07c973db257642f2e3`. Vercel deployment completed successfully, and [CI run 45035145928](https://github.com/markeetox/LUPITA/actions/runs/45035145928) passed the JavaScript syntax check and full suite (**326 passed, 0 failed, 115 warnings**).

---

## 2026-11-22 | First user-facing model diagnostics and factor explanations

Inspected the actual published `data` branch snapshot before editing the map. The API index generated at 2026-11-22T11:06:59Z reports 130 catalog species, 125 with modeled areas, 5 with no favorable areas, and 960 modeled areas. The paired `latest.json` snapshot reports a degraded refresh with predictions refreshed, SST delayed by 50.1 hours (55.2% aligned grid validity), chlorophyll stale by 167.1 hours (21.6% aligned grid validity), and NOAA HF Radar fresh by 8.1 hours but covering only 1.5% of its local query grid (152/10,101 cells). ETOPO depth coverage is 53.2%; FWC habitat inventory contains 49,903 source features and 514 mapped query cells; reef inventory contains 4,548 artificial reef records and 25,362 natural reef polygons.

Updated `web/index.html`:
- Added a collapsible Data health panel driven by published `latest.json` diagnostics, with prediction snapshot counts, freshness, and spatial coverage.
- Corrected prediction status messaging so a degraded refresh is not presented as fully healthy.
- Removed the fabricated hardcoded sample species/spot fallback. When live prediction data is unavailable, the UI now reports that rather than inventing fishing areas.
- Added factor-level detail to mapped-area cards: factor match score, model weight, declared evidence status, notes, source links, input coverage, and confidence limitations.
- Clarified that the percentage is a habitat-match score, not catch probability, and that evidence status/source links do not establish that every numeric claim is validated.

Updated `.github/workflows/python-tests.yml` so changes under `web/**` run the CI workflow and the inline map JavaScript is checked with `node --check`. The syntax-check step passed and the full suite completed with **326 passed, 0 failed, 115 warnings** on [run 45034880374](https://github.com/markeetox/LUPITA/actions/runs/45034880374). The species audit artifact was also generated. Vercel reported successful deployment for frontend commit `febb87d59fe111eca570b975e9371b7079ccf225`.

Updated README, Project Status, and Roadmap. No prediction/scoring behavior, species biology, factor ranges, weights, gates, production environmental sources, or experimental Copernicus research inputs were changed.

Next: inspect the deployed UI at desktop/mobile sizes, refine the selected-area panel from actual use, then prioritize region-first navigation and a compact nearby-conditions view. Continue scientific validation as a separate workstream.

---



## 2026-11-19 | Pinned wodpy installation succeeded; NOAA source delivery returned HTTP 503

Dispatched actual-parser workflow [44531684748](https://github.com/markeetox/LUPITA/actions/runs/44531684748). GitHub Actions successfully installed the exact IQuOD wodpy commit 116480b257a227ce38281d3836c40812246e5156 (wodpy==2.0.0b0; the built wheel hash is omitted because the commit pin is the stable provenance identifier). The NOAA GLD download step then received HTTP 503 on every retry. The ETOPO download, actual package parser run, full join, and comparison were skipped. This is not parser parity and produced no scientific join result.

The NCEI Alerts page reports broader data-access delays through Nov 30 during its cloud migration, including intermittent degraded order fulfillment; this is consistent with the observed failure but does not establish its specific cause. Sources: https://www.ncei.noaa.gov/alerts and https://www.ncei.noaa.gov/access.

Next: retry the exact original WODSelect GLD archive after NCEI recovery, verify its expected SHA-256 c75b110c4eba09c0a55aed34cf31d12f2693d3053fad09216d2794ff370fb0e3, then run the exact pinned parser and compare every cast/level to the preliminary join. Do not substitute another dataset or call the preliminary transcription verified. No production behavior changed.


## 2026-11-19 | Actual parser runner installed pinned wodpy; NOAA file transfer blocked

GitHub Actions successfully installed IQuOD `wodpy` at commit `116480b257a227ce38281d3836c40812246e5156` in actual-run [44531684748](https://github.com/markeetox/LUPITA/actions/runs/44531684748), but the NCEI WODSelect output URL returned HTTP 503 on repeated attempts. The run did not reach the ETOPO download or actual GLD parsing stages. This is a transfer/service failure, not a parser failure, and does not establish that the WODSelect file expired.

Created temporary branch `research-wod-gld-input-20261119` with a branch-specific workflow that will run automatically when the original GLD gzip is uploaded to `research-inputs/ocldb1794949360.1820758.GLD.gz`. The workflow validates the uploaded file against its known SHA-256 before parsing. Upload page: `https://github.com/markeetox/LUPITA/upload/research-wod-gld-input-20261119/research-inputs`. After the workflow completes, download artifact `wod-gld-actual-parser-parity`, compare actual output to the preliminary local join, and delete the temporary branch. Main workflow is manual-only; no production changes.


## 2026-11-19 | GTSPP identified as parallel NOAA observation-inventory route

After the exact WODSelect GLD output URL repeatedly returned HTTP 503, inspected the official NCEI GTSPP product and user-specified query interface. The interface supports geographic boxes, dates from 1990-present, Best Copy / Real Time / Delayed modes, data-type selection, Argo exclusion, station counts, station DBID lists, and downloadable data files. NCEI documents Best Copy as a curated archive that may replace lower-resolution real-time records with delayed-mode full-resolution CTD/XBT or fully processed QC data.

Created `docs/NOAA_GTSPP_REGIONAL_INVENTORY_PLAN_2026-11-19.md` with the four existing Copernicus candidate boxes, a conservative query protocol, and screening/deduplication requirements. The query page was reachable, but no GTSPP query was submitted and no counts or data files have been retrieved. GTSPP may overlap WOD/IQuOD/other archives and must not be counted as independent until deduplicated. This is a parallel candidate acquisition route, not an asserted equivalent replacement for the original WODSelect GLD file.

Corrected the project record to omit a non-stable built-wheel SHA claim; the exact IQuOD source commit remains the reproducible parser provenance. No production behavior changed.


## 2026-11-19 | GTSPP query unavailable; IOOS Glider DAC alternate source reconnaissance

The user attempted the GTSPP regional query form and received Service Unavailable. NCEI Alerts currently reports intermittent degraded order fulfillment during its cloud migration; the NCEI Access page warns that many portals and data folders are unavailable. No query count or GTSPP file was retrieved. Stop retrying the query interface while the outage notice remains active.

Investigated the independently hosted IOOS National Glider DAC ERDDAP/THREDDS distribution. The DAC catalogs historical and current glider missions and provides profile-level datasets. Verified one University of South Florida/GCOOS deployment, `usf-sam-20240216T0000`: 2024-02-16 through 2024-03-15; 27.588–28.039°N, -84.567 to -83.122°W; maximum depth 140.68 m; CTD; trajectory-profile; QARTOD flags available. It is outside the existing Gulf Copernicus box, so it is only a candidate for a separate West Florida shelf/slope stratum. Maximum depth alone does not prove near-bottom coverage. No observations downloaded, no ETOPO join, no Copernicus pairs or metrics.

Added `docs/IOOS_GLIDER_DAC_REGIONAL_INVENTORY_PLAN_2026-11-19.md` with source metadata, screening requirements, and limits. No production changes.


Inspected the USF Sam ERDDAP variable metadata in detail. Confirmed temperature is measured CTD Celsius (accuracy 0.004°C, resolution 0.001°C); depth is calculated from m_depth, positive down, sea-surface reference, 0.01m accuracy; pressure is measured in bar with documented x10 conversion to dbar. Profile-level and point-level precise time/coordinates are described as calculated/interpolated. Temperature QARTOD primary flags use 1 PASS, 2 NOT_EVALUATED, 3 SUSPECT, 4 FAIL, 9 MISSING; actual row counts by flag not yet retrieved. This corrects an earlier plan statement that described point-level precise fields as measured. No profile data download, ETOPO join, or Copernicus pairing yet.


## 2026-11-19 | IOOS USF Sam profile row inventory workflow

Added `scripts/download_ioos_glider_profile_inventory.py` and manual workflow `.github/workflows/ioos-usf-sam-profile-inventory.yml`. Script dynamically discovers dataset variables from ERDDAP info metadata, verifies required core fields, downloads raw observation rows plus all available QARTOD variables for temperature/pressure/depth/location, and summarizes row count, unique profile IDs, WMO IDs, nonmissing core fields, and QC counts. It preserves the raw CSV and metadata CSV as workflow artifacts with a JSON inventory summary. Workflow has not yet been run; no actual row counts/QC distributions are claimed. No ETOPO or Copernicus join and no production changes.



## 2026-11-19 | IOOS inventory failure traced to ERDDAP metadata header parsing

Inspected failed run [44534528629](https://github.com/markeetox/LUPITA/actions/runs/44534528629). Checkout and Python setup succeeded; downloader failed at the required-variable check because it parsed `rowName`/`variableName`, while standard ERDDAP `info/index.csv` uses `Row Type`/`Variable Name`. The script therefore produced an empty available-variable list before the observation data request. This is a client-side metadata parsing defect, not a dataset or observation-download failure.

Committed a normalized header parser in `scripts/download_ioos_glider_profile_inventory.py` and added `tests/test_ioos_glider_profile_inventory.py` for standard ERDDAP headers, compact legacy headers, invalid headers, and empty responses. Python CI will verify the fix. Next: after CI passes, rerun the manual IOOS inventory workflow. No actual glider rows/QC counts retrieved yet; no ETOPO join, Copernicus pairing, or production behavior change.

The ERDDAP metadata parser fix and test suite passed in Python CI runs [44534825300](https://github.com/markeetox/LUPITA/actions/runs/44534825300) and [44534837360](https://github.com/markeetox/LUPITA/actions/runs/44534837360). The fixture tests confirm standard ERDDAP spaced headers and compact legacy headers are handled. CI does not verify live ERDDAP access or retrieve glider observations. Manual inventory workflow is ready for a fresh run.

## 2026-11-19 | IOOS second run reached data response; CSVp unit header mismatch fixed

Run [44535135692](https://github.com/markeetox/LUPITA/actions/runs/44535135692) passed ERDDAP metadata discovery and fetched the observation response, but the downloader rejected its header because it expected `temperature` exactly. ERDDAP documents `.csvp` as using `name (units)` headers (e.g. `temperature (degree_C)`): https://www.ncei.noaa.gov/erddap/tabledap/documentation.html. The workflow did not upload artifacts and no observation/QC counts were generated.

Updated the downloader to normalize unit-annotated CSVp headers for analysis while preserving the raw response exactly. Added tests for unit-annotated and bare CSV headers. Wait for Python CI before another manual dispatch. No ETOPO join, Copernicus pairing, or production changes.

CSVp header normalization passed Python CI in runs [44535325946](https://github.com/markeetox/LUPITA/actions/runs/44535325946) and [44535361351](https://github.com/markeetox/LUPITA/actions/runs/44535361351). Fixture tests cover unit-annotated and bare headers. This does not itself retrieve observations; manual inventory workflow remains the next step.

## 2026-11-20 | First live IOOS USF Sam profile inventory succeeded

Inspected successful workflow [44737352618](https://github.com/markeetox/LUPITA/actions/runs/44737352618), its job logs, and downloaded artifact ID 14628762755 (`ioos-usf-sam-profile-inventory`; ZIP SHA-256 `15e4149e892813a398187987bda6eddaef96e7aef0b14f03e20bb1bb5ba97a1f`). The workflow successfully downloaded source observations and uploaded all three expected files: dataset metadata CSV, JSON inventory summary, and raw ERDDAP observation CSV.

Counts: 201,645 total ERDDAP rows; 2,387 unique profile IDs; 72,426 rows with temperature/depth/pressure; all 2,387 profiles have some temperature-bearing observations. Temperature 16.8621–21.7797°C; depth 0.5761–140.6833m; pressure 0.58–141.67bar. Time coverage 2024-02-16T16:23:37Z through 2024-03-15T10:52:41Z. Temperature primary QARTOD: 72,382 PASS, 43 SUSPECT, 1 FAIL. Temperature spike QC: 9,954 PASS, 4,774 NOT_EVALUATED, 18 SUSPECT, 1 FAIL, 57,679 absent. NOT_EVALUATED and absent are not PASS. Per-profile max-depth median 35.09m, 90th percentile 59.42m, 95th percentile 68.83m, max 140.68m; maximum deployment depth does not imply typical near-bottom sampling. 129,219 table rows have no temperature/depth/pressure values, so total ERDDAP rows must not be mistaken for usable temperature observations.

No ETOPO join, near-bottom classification, Copernicus pairing, accuracy metrics, or production change. Next action: obtain ETOPO 2022 30-arc-second bathymetry for the glider footprint and calculate per-observation/per-profile bottom separation with coordinate provenance and sensitivity bands before any Copernicus comparison.

## 2026-11-20 | IOOS depth distribution and pressure metadata caveat

Re-read the raw observation CSV from successful IOOS run [44737352618](https://github.com/markeetox/LUPITA/actions/runs/44737352618). Profile maximum-depth counts: 2,376 profiles >=10m; 2,242 >=20m; 512 >=50m; 112 >=75m; 52 >=100m; 10 >=125m; 4 >=140m. These are not near-bottom counts; local ETOPO bathymetry is still required.

Flagged a pressure metadata inconsistency: raw values span 0.58–141.67, ERDDAP says units=bar, and its comment says alias sci_water_pressure is multiplied by 10 to convert bar to dbar. The values look dbar-like relative to depth, but we will not infer a unit correction. Preserve raw pressure and exclude it from bottom-separation calculations pending source-sensor verification. Use the separate depth field (documented as calculated from CTD m_depth) for the preliminary join.

The ETOPO screening will also carry a vertical-datum caveat: ETOPO z uses EGM2008 and is positive up; glider depth is sea-surface referenced. Do not claim exact vertical-datum equivalence. Preserve negative separations and report them rather than clipping. No near-bottom cutoff, Copernicus pairing, or production change.

## 2026-11-20 | Implemented IOOS-to-ETOPO screening workflow

Added research-only `scripts/join_ioos_glider_etopo.py`, manual workflow `.github/workflows/ioos-usf-sam-etopo-screening.yml`, and unit tests `tests/test_join_ioos_glider_etopo.py`. The workflow downloads the prior inventory artifact by run ID, requests ETOPO 2022 30-arc-second cells for the glider track through NOAA ERDDAP, and joins temperature-bearing observations to nearest grid centers. Output includes raw ETOPO subset, joined observations, a per-profile signed min/median/max separation CSV, nearest-cell offsets, signed bottom separation, and 5/10/20/50m sensitivity counts by all rows and primary-QC PASS rows. Pressure is intentionally excluded because source metadata is internally inconsistent. Negative separations are preserved; EGM2008 versus sea-surface vertical datum difference is explicitly a limitation. The workflow is manual-only and has not yet been dispatched, so no live join result is claimed. Input inventory run ID: `44737352618`. No Copernicus pairing or production changes.


## 2026-11-20 | Live IOOS USF Sam ETOPO join completed and reviewed

Successful workflow [44740669528](https://github.com/markeetox/LUPITA/actions/runs/44740669528); artifact ID 14631270203, ZIP SHA-256 `42f2ab838d22946e72f14bbc27874cb28e028fb88cffe06bfe4d66d04e560022`. Job logs confirm the prior inventory artifact (run 44737352618) downloaded with matching SHA, ETOPO_2022_v1_30s subset request completed, join completed, and all four output files uploaded.

The join contains 201,645 coordinate-bearing rows and 2,387 profiles. All point coordinates mapped to ETOPO ocean-class cells. Only 72,426 rows contain finite depth and temperature; 129,219 rows lack those values. For the usable observations, primary temperature QARTOD = 72,382 PASS, 43 SUSPECT, 1 FAIL. Finite-row signed separation range -4.852 to 143.988m, median 20.044m, mean 25.234m. 1,062 negative separations (1,061 PASS, 1 SUSPECT) are preserved and excluded from nonnegative near-bottom sensitivity. Nearest grid-center offset median ~351m, max ~618m.

Nonnegative separation bands: 0–5m = 8,446 observations / 2,180 profiles (8,445 PASS rows); 0–10m = 17,261 / 2,212 (17,260 PASS); 0–20m = 35,075 / 2,250 (35,074 PASS); 0–50m = 63,765 / 2,298 (63,743 PASS, 2,297 profiles). These are nested observations in one deployment, not independent samples or an adopted bottom-proximity cutoff. ETOPO EGM2008 versus sea-surface-referenced glider depth is not established as vertically equivalent; positions are interpolated. Pressure remains excluded. The deployment is outside the current Copernicus Gulf pilot box, so no direct pairing or accuracy validation yet.

Detected NaN summary defect in initial artifact: missing depth/temperature rows were serialized as NaN and contaminated JSON median fields. Finite-row values above were independently calculated from the downloaded joined CSV. Fixed the script to retain coordinate rows but calculate separations only for finite depth+temperature, report finite counts/QC counts, and calculate finite medians; added regression test. First CI run [44741683803](https://github.com/markeetox/LUPITA/actions/runs/44741683803) passed 323 tests and failed one existing longitude assertion because -83.3° converts to 276.7°, not 275°; corrected assertion. Python CI reruns [44741719287](https://github.com/markeetox/LUPITA/actions/runs/44741719287) and [44741832591](https://github.com/markeetox/LUPITA/actions/runs/44741832591) were pending at time of this entry. No Copernicus pairing, species/scoring changes, ingestion changes, or production behavior changes.


## 2026-11-20 | IOOS ETOPO missing-value fix and test suite passed

Full Python CI passed in [run 44741832591](https://github.com/markeetox/LUPITA/actions/runs/44741832591) after fixing the longitude test expectation and adding regression coverage for missing depth/temperature rows. The test confirms position rows remain in the join, missing physical observations produce null separation, finite-only median is calculated correctly, and profile-level counts distinguish joined rows from usable temperature/depth observations. The first failed CI run [44741683803](https://github.com/markeetox/LUPITA/actions/runs/44741683803) had 323 passing tests and one failure in an existing test assertion (expected 275 instead of 276.7 for -83.3° converted to 0–360). The corrected complete test run is green. No production changes.


## 2026-11-20 | Added salinity acquisition for potential-temperature conversion

Reviewed official Copernicus documentation: `bottomT` is sea-floor potential temperature, standard name `sea_water_potential_temperature_at_sea_floor`, and is independent of the vertical depth axis ([Copernicus Help Center](https://help.marine.copernicus.eu/en/articles/4877597-depth-selection-when-downloading-the-bottomt-variable); [GLOBAL_MULTIYEAR_PHY_001_030 product](https://data.marine.copernicus.eu/product/GLOBAL_MULTIYEAR_PHY_001_030/description)). The daily dataset covers the 2024 deployment period; P1D-m denotes daily means ([dataset services](https://data.marine.copernicus.eu/product/GLOBAL_MULTIYEAR_PHY_001_030/services); [dataset nomenclature](https://help.marine.copernicus.eu/en/articles/6820094-how-copernicus-marine-data-nomenclature-is-defined)).

The IOOS dataset metadata exposes `salinity` as calculated practical salinity with a `qartod_salinity_primary_flag` and other salinity QC flags. The original inventory did not request salinity. Updated `scripts/download_ioos_glider_profile_inventory.py` to include salinity and all `qartod_salinity_*` fields, include salinity and its primary QC in nonmissing counts, and document that no conversion is performed by the inventory. Added a test asserting salinity and salinity-QC inclusion. CI runs [44742300164](https://github.com/markeetox/LUPITA/actions/runs/44742300164) and [44742308838](https://github.com/markeetox/LUPITA/actions/runs/44742308838) were pending when this entry was written. No salinity data downloaded yet.

Next: after CI passes, rerun manual IOOS inventory; inspect salinity completeness/QC; resolve whether sea pressure can be derived from CTD depth and latitude without using the unresolved pressure field; evaluate TEOS-10 conversion from in-situ temperature to potential temperature; then extract West Florida Copernicus daily `bottomT` and compare with time-matched near-bottom observations across multiple separation bands. This glider deployment is outside the existing Gulf pilot region. No production changes.

## 2026-11-20 | Salinity inventory extension passed CI

Both salinity-related Python CI runs completed successfully: [44742300164](https://github.com/markeetox/LUPITA/actions/runs/44742300164), job 136308729869, and [44742308838](https://github.com/markeetox/LUPITA/actions/runs/44742308838), job 136308758566. Each job completed the full test suite successfully. The downloader extension to request calculated practical salinity, all available `qartod_salinity_*` fields, and salinity/primary-QC nonmissing counts is now CI-validated.

This does not mean salinity observations have been retrieved. Next action is a manual rerun of [the IOOS USF Sam profile inventory workflow](https://github.com/markeetox/LUPITA/actions/workflows/ioos-usf-sam-profile-inventory.yml), followed by inspection of salinity completeness, QARTOD distributions, and row-level alignment with temperature/depth. The pressure metadata conflict remains unresolved; no pressure-based conversion, TEOS-10 conversion, Copernicus pairing, or production change has occurred.


## 2026-11-21 | Salinity inventory retrieved and QC screened

Manual IOOS inventory run [44956578185](https://github.com/markeetox/LUPITA/actions/runs/44956578185) succeeded. Job 137005919171 succeeded. Downloaded artifact 14727950637, ZIP SHA-256 d38d19b3e87d54629c6bacf181af044d439c5ad21cee99c05be32c4c17e9ebd8. Refreshed inventory: 201,645 rows, 2,387 profile IDs, WMO 4801942. Finite depth+temperature: 72,426; finite salinity: 72,406, leaving 20 rows without salinity. Practical salinity range 35.333313–36.759933, median 36.508830.

Salinity primary QARTOD counts: PASS 72,145; SUSPECT 237; FAIL 24. Temperature primary QC: PASS 72,382; SUSPECT 43; FAIL 1. Same-row intersection among finite depth+temperature+salinity observations: both primary flags PASS 72,138; temperature PASS / salinity SUSPECT 202; temperature PASS / salinity FAIL 22; temperature SUSPECT / salinity PASS 7; both SUSPECT 35; temperature SUSPECT / salinity FAIL 1; both FAIL 1. Salinity spike flag includes 4,771 NOT_EVALUATED; not treated as PASS. All counts are row counts, nested in a single 2,387-profile deployment.

Metadata confirms salinity is calculated practical salinity (sea_water_practical_salinity, unit 1). Pressure remains ambiguous: metadata declares bar but comment says multiplied by 10 to dbar. Do not use raw pressure without resolving this. Candidate TEOS-10 conversion will derive sea pressure from CTD depth and latitude, with explicit assumptions and sensitivity, and begin with the 72,138 rows where both primary temperature and salinity QC pass. Preserve all raw fields and QC flags. No conversion, Copernicus pairing, accuracy claims, or production changes yet.


## 2026-11-21 | TEOS-10 input provenance gate

Checked the exact IOOS deployment metadata: CTD is Sea-Bird Scientific GPCTD serial 9013, calibration date 2012-07-08, factory_calibrated=True, user_calibrated=False; source references a merged DBA file. Published temperature metadata does not identify ITS-90 vs IPTS-68. Since GSW TEOS-10 conversion expects ITS-90, instrument model alone is insufficient to assert the scale. Pressure metadata conflict also remains: declared units bar, comment says multiply by 10 to dbar. Do not convert yet. Obtain source DBA/CTD processing or calibration records; if pressure remains unclear, test a separately labelled GSW p_from_z(-depth,lat) estimate as sensitivity while retaining raw pressure. Docs: [IOOS metadata](https://gliders.ioos.us/erddap/info/usf-sam-20240216T0000/index.html), [GSW-Python conversions](https://teos-10.github.io/GSW-Python/conversions.html). No production changes.


## 2026-11-21 | USF Sam CTD source provenance investigated

Confirmed public ERDDAP lineage: merged DBA path 0000339.dba; example source SBD file usf-sam-2024-046-1-344-sbd(02140344); processing script dba_to_ngdac_profile_nc.py; dataset processing_level Level 0 and product_version 0.0. Public metadata does not identify the temperature scale. Pressure metadata is contradictory (declares bar, comment says multiply by 10 to dbar). IOOS NGDAC states original provider files are archived but not public in original form; GANDALF states raw data access is password-controlled and limited to the PIs. Generic GPCTD docs do not establish the exact configuration of serial 9013. Added docs/IOOS_USF_SAM_CTD_PROVENANCE_REQUEST_2026-11-21.md documenting the evidence needed from USF/GCOOS. Hold TEOS-10 conversion pending temperature-scale evidence and pressure clarification/sensitivity design. No Copernicus comparison or production changes.


## 2026-11-21 | GPCTD manual and pressure/depth consistency

Sea-Bird GPCTD manual revision 004 specifies that engineering OutputFormat 0/1 outputs temperature in ITS-90 °C and pressure in dbar; OutputFormat 2 outputs raw counts. Deployment OutputFormat is not published, so ITS-90 remains unconfirmed for this dataset. Row-level pressure/depth check over 72,426 pairs: correlation 0.9999999964; mean ratio 1.006743; median ratio 1.006735. This is physically consistent with pressure in dbar, not bar, and matches the metadata comment describing multiplication by 10 from bar to dbar. Likely stale ERDDAP units attribute; preserve it as published and obtain provider confirmation. Updated provenance request document with exact confirmation items. No TEOS-10 conversion, Copernicus pairing or production changes.


## 2026-11-21 | Alternative in-situ validation datasets screened

Identified NOAA OMAO Nancy Foster CTD accession 0283250 as the first alternative to inspect: SBE-9 originator data with documented t090C ITS-90, prDM dbar, sal00, altimeter and bottom-depth fields; raw suite requires processing/QC audit and covers western Gulf. Identified SEFSC SEFIS CTD 2010–2024 with explicit ITS-90, psi pressure, PSU salinity and 1-metre bins; station/time/QC/bottom-proximity limitations need review and latest release check. Also recorded SEFSC bottom-longline CTD_PROC_CAST, Argo delayed-mode and CCHDO/GO-SHIP as secondary routes. See docs/ALTERNATIVE_IN_SITU_VALIDATION_DATASETS_2026-11-21.md. No alternative observations downloaded, no TEOS-10 or Copernicus comparison, no production changes.


## 2026-11-21 | NOAA candidate depth audit and reprioritization

Checked NOAA Nancy Foster accession 0283250 against the published cruise report: casts were deep-water stations around 1,043–1,862 m, so this is not appropriate as the primary shelf validation sample. Identified a stronger direct near-bottom NOAA source at Pulley Ridge / Northern and Southern Dry Tortugas: published study documents near-bottom temperature recorders 0.5 m above seafloor at sites with 54.5, 66.7 and 69.5 m bottom depths, with 27–34 months of hourly records. Related accessions 0181331 (ADCP), 0190271 (temperature logger series), 0190533 (CTD casts) must be inspected separately to identify exact raw near-bottom logger file. Also identified SEAMAP 0131259 (1,761 observations, Gulf CTD 2009–2015) for broader regional inventory. See docs/ALTERNATIVE_IN_SITU_VALIDATION_DATASETS_2026-11-21.md. No source files retrieved, no conversion/matchup, no production changes.


## 2026-11-21 | NOAA archive roles clarified and access probe added

Confirmed 0181331 is the direct bottom-temperature candidate: moored ADCP time series explicitly includes hourly bottom temperature at three southwest Florida shelf sites. 0190533 is CTD cast profiles at those mooring sites from 2013/2014; processing details are in file headers. 0190271 is a separate lower Florida Keys shallow (0–10 m) and deep (20–30 m) shelf temperature-logger series, not assumed to be the near-bottom mooring sensor record. Added scripts/probe_noaa_archive_access.py and manual workflow .github/workflows/noaa-archive-access-probe.yml to probe NCEI/legacy NODC endpoints and directory listings for 0181331, 0190271, 0190533 and SEAMAP 0131259. It records status/redirect/content-type/previews only, not payloads. Awaiting user-dispatched workflow; no data retrieved or production changes.


## Legacy archive access result and nested-listing probe | 2026-11-21

Manual workflow [44958887218](https://github.com/markeetox/LUPITA/actions/runs/44958887218) completed successfully and produced artifact `noaa-archive-access-probe` (ID 14728881660; expires 2026-12-05). The report was downloaded and inspected.

The modern NCEI routes remain unavailable or unstable: accession landing pages for 0181331 and 0190271 returned HTTP 503; their modern download routes returned timeout/503. The 0190533 landing and download routes timed out. SEAMAP 0131259 landing timed out and its OAS download returned HTTP 503.

Crucially, all three legacy NODC parent directory listings returned HTTP 206 with complete 1,114-byte HTML indexes. They expose an `1.1/` data directory and an accession XML metadata file:
- 0181331: `https://www.nodc.noaa.gov/archive/arc0139/0181331/1.1/` and `0181331.1.1.xml`
- 0190271: `https://www.nodc.noaa.gov/archive/arc0139/0190271/1.1/` and `0190271.1.1.xml`
- 0190533: `https://www.nodc.noaa.gov/archive/arc0141/0190533/1.1/` and `0190533.1.1.xml`

The 206 responses confirm that legacy directory listings are reachable, but no data files have yet been listed or downloaded. Expanded `scripts/probe_noaa_archive_access.py` to probe each nested `1.1/` directory and XML metadata header using bounded HTTP Range requests; it remains read-only and does not retrieve archive payloads. Commit: 9720d80122387f5f55365c6fadd40018f3b220dd. Next: manually rerun the same workflow and inspect nested file names, sizes, and metadata. Prioritize identifying the actual bottom-temperature logger series within 0181331; keep 0190271 and 0190533 distinct. No Copernicus matchups, conversion, species/scoring, ingestion or production changes.


## Legacy archive discovery update | 2026-11-21

Manual probe run [44962696916](https://github.com/markeetox/LUPITA/actions/runs/44962696916) succeeded; artifact ID 14730466940 (expires 2026-12-05). The artifact confirms that legacy NODC 1.1/ directories and full accession manifests can be read with HTTP Range requests (HTTP 206). The modern NCEI landing/download routes remain unavailable (503/timeouts).

Manifest facts:
- **0181331 (ADCP bottom-temperature candidate):** 42 files, 35,389,302 bytes; manifest 0181331.1.1.xml is 54,374 bytes. The 1.1/ root lists NCEI-Readme.txt, about/, and data/.
- **0190271 (separate temperature-logger series):** 18 files, 8,027,615 bytes; manifest is 22,051 bytes. Its 1.1/ root likewise lists NCEI-Readme.txt, about/, and data/.
- **0190533 (separate CTD profile archive):** 95 files, 48,033,891 bytes; manifest is 121,058 bytes. Its 1.1/ root likewise lists NCEI-Readme.txt, about/, and data/.

These are archive inventory facts, not yet sensor-level metadata or evidence of near-bottom suitability. No scientific data payloads were downloaded. The first probe's nested root listing was not the actual data/ listing; therefore the next probe now checks each accession's 1.1/data/, 1.1/about/, and README, and retrieves complete manifest XML (bounded at 200 KB) so we can identify exact data filenames, sizes, formats, and checksums before downloading anything. Script update commit: 59ab59318e014034e1b6c5148606a32f0f06ffb7. Next: manually rerun the NOAA archive probe workflow at https://github.com/markeetox/LUPITA/actions/workflows/noaa-archive-access-probe.yml. Prioritize 0181331 and keep 0190271/0190533 distinct. No Copernicus matchup, temperature conversion, species/scoring, ingestion or production changes.


## Legacy archive probe follow-up | 2026-11-22

Probe run [44965485719](https://github.com/markeetox/LUPITA/actions/runs/44965485719) succeeded; artifact ID 14730589826 (expires 2026-12-06; SHA-256 `c7f74a5d1a22bd1a2cdb74767d43f3b5eeddc06e4716203536a61e5ef38b6fc9`). The modern NCEI endpoints timed out again. Legacy NODC listings are reachable for all three accessions. The probe confirmed each `1.1/data/` directory contains `0-data/`, and each `1.1/about/` directory contains accession documentation. The generic NCEI README explains `0-data/` contains originator files unmodified; this is archive structure documentation, not proof of the data formats or sensor fields. The current probe had only listed `data/`, not descended into `data/0-data/`, and the JSON stored only a 3,000-character manifest preview despite retrieving full manifests. No scientific payloads downloaded. Script updated in commit `588668c762b65b2709e907ca995d54e786990d25` to inspect `0-data/`, fetch accession journals, and retain complete XML manifest text in the temporary artifact. Next action: manually rerun [the NOAA archive probe workflow](https://github.com/markeetox/LUPITA/actions/workflows/noaa-archive-access-probe.yml), then inspect exact original filenames and journal provenance before choosing a small 0181331 download. Keep 0190271 and 0190533 separate. No Copernicus matchup, conversion, scoring, ingestion, or production changes.


## NOAA Pulley Ridge archive discovery | 2026-11-22

Run [45030930943](https://github.com/markeetox/LUPITA/actions/runs/45030930943) succeeded (artifact 14757504132). Complete legacy NODC manifests and `data/0-data/` listings identify the actual files: accession 0181331 has nine 2012–2015 ASCII ADCP time-series files and a data documentation PDF; 0190271 has one 7.47 MB Florida Keys temperature-logger CSV, documentation PDF and separate coordinate text; 0190533 has 18 processed CTD CNVs, six headers, six XMLCON configuration files and documentation PDF. Journals confirm archive copies were made from provider submissions; they do not themselves establish sensor calibration or near-bottom placement. Added checksum-verified targeted download script and manual workflow (commits 677d336aba0f73f4cf461a7e5b183ca471ab1e4d, fccac6919722c4342ef5e8c7614d50986f0c1f38). It downloads selected source files to a 14-day Actions artifact and verifies byte size/SHA-256 against NOAA manifests; no raw data committed. Next: manually run [NOAA Pulley Ridge Targeted Source Download](https://github.com/markeetox/LUPITA/actions/workflows/noaa-pulley-ridge-source-download.yml), then inspect docs/headers and qualify each source separately. No Copernicus matchup, conversion, species/scoring, ingestion or production changes.


## 2026-11-22: NOAA Pulley Ridge sample inspection
- Verified targeted artifact from run [45032750496](https://github.com/markeetox/LUPITA/actions/runs/45032750496), ID 14757849720, 6,752,796 bytes, SHA-256 `33b568828bfc0ce3afa3ab3547f02c4c7474a859616e14491ba02e2f2a8d016c`; all selected source files passed manifest size/SHA-256 checks.
- Inspected ADCP documentation and nine hourly ASCII deployments. Confirmed `bottom_temperature` and `bottom_40hr_low_pass_temperature` columns; 69,687 finite raw hourly rows; 15.86–28.48°C. Sensor is an internal ADCP thermistor, precision ±0.4°C, resolution 0.01°C. ADCP documentation says bottom-mounted, transducers ~0.5m above seabed, and data preliminary. Treat as promising but not gold-standard until sensor thermal coupling/calibration limitations addressed.
- Inspected CTD documentation and headers. Six unique casts across three mooring sites/two cruises, each represented as WS/dWS/uWS variants (18 files are not 18 independent casts). Sea-Bird SBE9plus; final processed output; ITS-90 temperature, Digiquartz dbar pressure, salt-water depth, potential temperature, GPS position and UTC. WS profile maximum depths 48.68–67.553m. Next parse cast identity and down/upcast, then ETOPO bottom-clearance screening.
- Inspected logger documentation/data: 216,929 records, deep shelf 66,044 (20–30m), shallow shelf 150,885 (0–10m), HOBO U22-001, 5/10-minute cadence, 20.222–31.74°C; sensor bottom clearance unspecified. Supplementary context only.
- Updated alternative dataset and project continuity docs. No Copernicus matchup, TEOS-10 conversion, scoring, ingestion or production changes.

## 2026-11-22 - Browser smoke runner compatibility fix
- Investigated failed live smoke run [#45045780761](https://github.com/markeetox/LUPITA/actions/runs/45045780761).
- Root cause: runner resolved `ubuntu-latest` to Ubuntu 26.04, which Playwright 1.55.0 does not support for Chromium installation (`Install Chromium` failed); browser tests were skipped.
- Pinned `.github/workflows/frontend-live-smoke.yml` to `ubuntu-24.04` in commit `61b0701fa983400050e3eebea01ed73b5586aa46`.
- No frontend application code or production behavior changed. Browser QA remains pending until a new manual run completes and screenshots/results are reviewed.


## 2026-11-22 | Browser smoke test reached site; selector sequencing corrected

Live run [45047547674](https://github.com/markeetox/LUPITA/actions/runs/45047547674) resolved the previous runner issue: Ubuntu 24.04 and Chromium installation succeeded. The browser opened the published site at desktop and mobile sizes. Both contexts found 130 species checkboxes in the DOM, but timed out waiting for a visible checkbox because the species checklist starts collapsed. No page errors or failed API-v1 responses were recorded before the timeout. Reviewed both uploaded failure screenshots; both show the expected closed selector state. Corrected `scripts/frontend_live_smoke.mjs` to click `#selectBtn` before waiting for visible checklist inputs and removed the redundant later click. No frontend application behavior changed. Next: rerun the manual live smoke workflow and inspect the full interaction results/screenshots; do not mark browser QA passed yet.


## 2026-11-25 | Live browser smoke assertion corrected
- Inspected failed run [45703423878](https://github.com/markeetox/LUPITA/actions/runs/45703423878), job logs, JSON results and desktop/mobile failure screenshots.
- Chromium installation and site navigation succeeded on Ubuntu 24.04. Both viewports loaded the catalog and rendered Spanish mackerel opportunity cards.
- The failure was a case-sensitive assertion: the test expected `Spanish mackerel`, while the UI visibly renders `SPANISH MACKEREL`. Both viewports had no captured uncaught page errors or failed API-v1 responses.
- Changed the species-name assertion in `scripts/frontend_live_smoke.mjs` to compare lowercase text. Test-only correction; no app or scientific model changes.
- Next: manually rerun [Frontend live browser smoke](https://github.com/markeetox/LUPITA/actions/workflows/frontend-live-smoke.yml). Desktop/mobile acceptance remains unverified until all checks pass and the new artifact is reviewed.


## 2026-11-25 | No-favorable-areas browser assertion corrected
- Inspected live smoke run [45704137281](https://github.com/markeetox/LUPITA/actions/runs/45704137281), job logs, JSON results and desktop/mobile screenshots.
- Both viewports passed the Spanish mackerel opportunity checks; opportunity cards, distance refresh after map movement, and detail-sheet opening completed.
- Final check timed out because the test expected exact copy: "No favorable areas in the current snapshot for: Gopher rockfish". The live UI instead says "Gopher rockfish: No favorable areas right now." Failure screenshots confirm the selected species and correct no-favorable-areas state.
- No uncaught browser errors or failed API-v1 requests were recorded.
- Updated `scripts/frontend_live_smoke.mjs` to assert that normalized panel text contains both "gopher rockfish" and "no favorable areas", without requiring one exact sentence. Commit: `1ca0a33ac3cde68dfb3f16905d861b3e37cc090a`.
- Test-only correction. No frontend application behavior, species data, scoring or scientific model behavior changed.
- Next: manually rerun [Frontend live browser smoke](https://github.com/markeetox/LUPITA/actions/workflows/frontend-live-smoke.yml). Browser QA remains pending until the full desktop/mobile run passes and its screenshots are reviewed.

## 2026-11-27 | NOAA Southern flounder extraction completed and audited

- Manually dispatched and verified successful workflow [46019958931](https://github.com/markeetox/LUPITA/actions/runs/46019958931) on `main`.
- Downloaded artifact `noaa-southern-flounder-survey-extraction`, artifact ID `15206869499`, 58,180,821 bytes, SHA-256 `dc005fc8558889844f2ad2b8240ed882240d085339e1d2606b7a23f20b9282f7`, expires 2026-12-11.
- Inspected extraction report and all four target observation CSVs plus the four same-SampleID context CSVs. Total: 13,703 target sample records; 1,658 WTCPUE-positive and 12,045 zero-CPUE.
- Verified NOAA's June 2026 DisMAP technical report states the compiled regional dataset is expanded with zeros for trawls where a regionally recorded species was not caught, and survey presence is WTCPUE > 0. This supports treating zero values as sample-level no-catch records, not as absence outside sampled tows.
- Gulf: 4,805 records, 277 positive, 4,528 zero. All 572 records south of 26°N are zero; depths 4.3–103.2m. This is bottom-trawl sample evidence only, not estuary/nearshore coverage.
- Southeast Fall/Spring/Summer: 3,045/2,865/2,988 records; positive counts 564/454/363. Survey coverage begins around 28.75°N and does not reach South Florida.
- All extracted Southern flounder records have `CoreSpecies=No`. Southeast coordinates repeat across seasons/years and must not be treated as independent sites.
- Found a metadata mismatch: current NOAA InPort extents end in 2024 for Gulf/Fall/Spring, while extracted current layers include 2025 rows. Summer ends in 2022. Documented for follow-up.
- Added detailed audit and interpretation limits in `docs/NOAA_SOUTHERN_FLOUNDER_EXTRACTION_ANALYSIS_2026-11-27.md`, and updated project status/research review.
- Latest extractor CI [46018508487](https://github.com/markeetox/LUPITA/actions/runs/46018508487) completed successfully: 336 passed, 0 failed, 115 warnings; syntax checks and species audit passed.
- No raw data committed; no species profile, mask, scoring, confidence, ingestion, source or production behavior changed.
- Next: acquire original SEAMAP haul/effort metadata, audit the 572 southern Gulf zero-CPUE records by location/year/stratum, reconcile 2025 metadata coverage, and compare with Florida Museum voucher records.



## 2026-11-27 | Original SEAMAP record crosswalk

- Inspected the uploaded SEAMAPDATAV3, SEAMAP Bottom Longline, and ichthyoplankton archives. Recorded archive SHA-256 hashes and table counts in [NOAA_SEAMAP_CROSSWALK_ANALYSIS_2026-11-27.md](NOAA_SEAMAP_CROSSWALK_ANALYSIS_2026-11-27.md). Raw archives/CSV files were not committed.
- Crosswalked all 4,805 NOAA Gulf SampleIDs to SEAMAP station/deployment records. The original ten apparent vessel-35 / cruise-2001 anomalies were traced to a malformed NOAA SampleID cruise segment: interpreting that segment as cruise 2101 aligns all ten to the 2021 SEAMAP station records. All 4,805 now agree on survey year and exact depth, and NOAA positions match SEAMAP tow midpoints within about 69.5 m.
- All 277 positive NOAA WTCPUE samples have matching Southern flounder BGS records. All 4,528 zero-CPUE samples have other-taxa BGS catch records and no Southern flounder BGS record. The ten corrected identifiers are documented; they are not quarantined.
- Audited the 572 Gulf samples south of 26°N: all have matching ST shrimp-trawl effort (29–32 minutes), positive total live catch, other-species BGS records, and no Southern flounder BGS record. The 73 shallow eastern samples (4.3–20.1 m) show the same pattern with 29–31 minutes recorded.
- Found one species-level *Paralichthys lethostigma* ichthyoplankton specimen record from 2008 in the northern Gulf (7.8 mm). Other plankton records identified only to *Paralichthys* genus were not treated as Southern flounder.
- Flagged two operation-coded deployments (M retow and B gear-bogged), one 56-minute record for current-protocol review, and the undocumented HAULVALUE=G code. No model/profile/mask/scoring/production changes.
- Next: reconcile the ten vessel-35 / cruise-2001 records, obtain the HAULVALUE codebook/current tow protocol, then compare Florida Museum voucher records and authoritative estuary/coastal sources.


## 2026-11-27 | Public Southern flounder evidence expansion: NOAA Florida Bay, FWC FIM, NPS creel, and Florida Museum

Located and reviewed Kelble et al. (2021), NOAA Technical Report OAR-AOML-48, on Florida Bay juvenile sportfish monitoring from 2004–2019. Table 5 lists *Paralichthys lethostigma* with n=12 site samples, salinity range 33.3–40.4 ppt, and mean 36.7 ± 2.31 ppt. The table explicitly defines n as site sample size; it is not 12 individual fish. The published summary does not provide the 12 event dates/coordinates or year-by-year distribution. Methods say other sportfish of all sizes were identified, measured, and counted in each tow; the program expanded its other-sportfish collection in 2009, with a smaller subset enumerated since 2004. This is independent positive Florida Bay survey evidence, not a population estimate or spatial occupancy boundary.

Reviewed Powell et al. (2007), NOAA Professional Paper NMFS 6. The publication covers selected more-abundant juvenile/small resident fishes and its full text/contents contain no *Paralichthys* or flounder account. This omission is not a verified non-detection and must not be recorded as one.

Verified the live FWC/FWRI Inshore Saltwater FIM Stratified-Random Sampling ArcGIS layer and its fields: gear-deployment Reference, Sampling_Date, coordinates, gear, scientific/common name, total count, and average/minimum/maximum size. The associated metadata reports 1,765,226 features and restricts the public GIS export to records with CNT > 0. Its legacy content range ends in 2016, while a 2025 processing step says data were refreshed from 1996 through the most recent records. This discrepancy needs resolution from returned data. The ArcGIS layer schema was inspected, but species-specific queries were not retrieved; no FWC Southern flounder count or point records are claimed.

Verified the NPS Everglades recreational catch-and-effort public package, covering January 1980 through April 2025, with >270,000 surveys and >4 million fish reported. Identified its catch, QA/QC, fishing-area, trailer-count, and metadata files. CSV download returned an unsupported content type in this session, so the files were not ingested and no target species result is claimed. Verified the current Florida Museum UF Ichthyology Darwin Core Archive endpoint; the archive was not downloaded or filtered in this review.

Added docs/FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md and updated docs/PROJECT_STATUS.md. Next: acquire NOAA event-level records if available; retrieve and filter FWC SRS target records; ingest NPS creel files; download/filter the current museum archive. Keep survey positives, survey non-detections, fisheries-dependent catch reports, and museum vouchers separate. No species profile, geographic mask, scoring, confidence, ingestion, production-source, or publishing behavior changed.


## 2026-11-27 | Read-only public evidence acquisition workflow implemented

Added scripts/acquire_south_florida_public_evidence.py and the manual GitHub Actions workflow .github/workflows/south-florida-public-evidence-acquisition.yml. The workflow is designed to download the NPS Everglades creel source files, query exact-name positive-catch Southern flounder records from the FWC/FWRI Inshore FIM SRS ArcGIS layer, and download/filter the Florida Museum UF Ichthyology Darwin Core Archive. It packages raw sources, exact-name candidate extracts, metadata, and a summary into a 14-day artifact. No raw data are committed. The script was corrected to emit valid GeoJSON Point geometry and to label the ArcGIS layer's maxRecordCount accurately.

The workflow is committed on main but has not been run. The next action is a manual workflow dispatch, followed by inspection of the artifact and source-specific QA. No production code, species profile, geographic mask, scoring, confidence, ingestion, or publishing behavior changed.


## 2026-11-28 | Public South Florida evidence acquisition completed and audited

Manually ran [South Florida Public Evidence Acquisition](https://github.com/markeetox/LUPITA/actions/runs/46154737377) on main (source SHA `ab405884935af33b53434725af7d779d8ed9c06b`). All workflow steps succeeded; artifact `south-florida-public-evidence` (ID `15266424962`, 27.7 MB, expires 2026-12-12) downloaded and inspected. No source failures were reported.

The artifact yielded 6,008 FWC/FWRI positive-catch records (10,482 fish represented in TotalNum), 210 NPS Southern flounder catch rows across 205 interview keys (271 reported fish), and 221 Florida Museum exact-name voucher candidates (170 Florida records). FWC positive catches extend 1996-2023, but only one is south of 27°N and none south of 26.5°N; the public GIS layer is positive-catch-only, so no absence inference is valid. NPS catch candidates are from 1980-1997, almost entirely Flamingo, and are fisheries-dependent. Museum records include historical South Florida vouchers at Port Everglades, Buttonwood Canal / Everglades National Park, and Sands Key / Miami-Dade; they document occurrence, not abundance/current occupancy.

Detailed audit and limitations added to docs/FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md and summarized in docs/PROJECT_STATUS.md. Next research: resolve FWC gear and survey-zone definitions, inspect NPS codebook/QA semantics, and spatially reconcile these positive occurrence streams with NOAA sample-level evidence. No model, species profile, mask, scoring, confidence, ingestion, production source, or publishing behavior changed. Raw source files remain in the temporary Actions artifact and were not committed.


## 2026-11-28 | FWC gear-code and NPS creel metadata audit

- Resolved all FWC gear codes represented in the Southern flounder target extract from the agency's FGDC metadata: 20 = 21.3-m bay-set seine; 23 = 21.3-m river-set seine; 160 = 183-m haul seine; 300 = 6.1-m straight-tow trawl; 301 = 6.1-m arc-tow trawl. The metadata defines average/minimum/maximum size in millimeters and `Reference` as the unique gear-deployment identifier.
- Gear-specific positive-catch rows / fish represented by `TotalNum`: gear 20 = 151 / 284; 23 = 1,365 / 2,194; 160 = 1,562 / 3,338; 300 = 2,723 / 4,135; 301 = 207 / 531. Total remains 6,008 rows / 10,482 fish.
- Southernmost FWC positive record: `TQM1997070901`, 1997-07-09, 26.843167°N, -80.042667°, gear 160 (183-m haul seine), two fish, 85–105 mm. This is the southernmost positive point in the public target extract only, not an occupancy boundary or non-detection.
- FWC's public program overview lists seven current routine estuarine SRS regions and separately notes special-funded Florida Everglades and Florida Bay surveys. The 2023 core SRS annual report's routine study-area table does not list Florida Bay or the Everglades. Keep special-program data distinct until original records are crosswalked; do not assume the public Inshore SRS extract provides a complete Florida Bay sampling frame.
- Resolved NPS fishing-area meanings from the NPS polygon/code file: numeric areas 1, 2, and 3 map to paired later zones 1E/1W (NE/NW Florida Bay), 2E/2W (SE/SW Florida Bay), and 3E/3W (E/W Cape Sable); 4 = Whitewater Bay; 5 = Shark River; 6 = Ten Thousand Islands (later 6N/6C/6S). Candidate rows/fish: area 1 = 86/110; 2 = 8/11; 3 = 39/44; 4 = 34/36; 5 = 42/69; 6 = 1/1.
- NPS metadata says its four-field compound catch key is `interviewLocation + eventDate + interviewNumber + scientificName_catch`, but the 210 Southern flounder rows contain only 205 unique combinations. Five key combinations are split into separate harvested/released rows. Preserve all rows and add disposition to the working key; the published uniqueness statement does not hold for this subset.
- The 538 target-associated QA flag rows occur across 179 of 205 interview combinations. Descriptions concern trip-hours, party composition, species preference, and one high-party-size check. No description directly invalidates the taxon identification or catch count. Retain flags as context; do not auto-exclude records.
- Full audit and citations added to `docs/FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md`. No raw data committed; no profile, mask, scoring, confidence, ingestion, production source, or publishing behavior changed.


## 2026-11-28 | NOAA/AOML Florida Bay juvenile sportfish raw data located

- Located the GCOOS ERDDAP main NOAA/AOML juvenile sportfish dataset: [juvenile_sportfish](https://gcoos4.geos.tamu.edu/erddap/tabledap/juvenile_sportfish.html). Metadata reports 2004-09-21 to 2016-11-12, otter-trawl observations, species-level sample counts, individual lengths, coordinates, station/zone, salinity, temperature, and seagrass metrics. `SpeciesCount` is individuals of a species in a sample; `IndividualLength` is the length in millimeters of a measured individual.
- Located complementary [juvenile_sportfish_collection_stn](https://gcoos4.geos.tamu.edu/erddap/tabledap/juvenile_sportfish_collection_stn.html), covering 2009-06-06 to 2016-11-12. Its metadata says all fish from a subset of 12 stations each month were collected, preserved, and measured. Fields include `Genus_sp`, standard/total length, and weight.
- Important distinction: 12 stations sampled each month is the collection-station design and is not the same as Table 5's n=12 Southern flounder site samples in the 2004–2019 report. The ERDDAP datasets end in 2016 and do not replace the full report period or establish a complete zero-catch denominator.
- Updated `scripts/acquire_south_florida_public_evidence.py` to download both raw ERDDAP CSVs and metadata pages, preserve raw source data in the temporary artifact, and extract exact scientific-name candidates separately for the species-sample and individual-measurement tables. Added recognition of the collection table's `Genus_sp` field.
- Script commits: `8f6bdbe2a2590c6f734d88af5f3dda082b3ef7fe` (NOAA acquisition) and `aa89633a542e37b1880f2b8cb39ef5ffc459e68b` (field alias correction).
- Expanded workflow has not yet been run. Next: manually dispatch [South Florida Public Evidence Acquisition](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-public-evidence-acquisition.yml) and inspect raw CSV schemas, source failures, target row counts, event keys, individual lengths, and date/coordinate coverage. No model/profile/mask/scoring/production changes.


## 2026-11-28 | NOAA/AOML Florida Bay raw-data acquisition and audit

- Workflow [run 46158258337](https://github.com/markeetox/LUPITA/actions/runs/46158258337) completed successfully on `main`, source SHA `d9fd5caaa696951a8b6ec9d49b5e423617eb2b8d`. Artifact `south-florida-public-evidence`, ID `15268192641`, 28,887,077 bytes, expires 2026-12-12.
- Acquired NOAA/AOML main juvenile sportfish table (11,473 rows) and collection-station individual-measurement subset (65,454 rows), plus metadata pages. No source failures.
- Exact-name main-table extraction yielded nine `Paralichthys lethostigma` records, all `SpeciesCount=1`, nine unique `Keyfield` values. Dates 2005-11-11 through 2016-11-10; positions 25.100–25.167°N, 80.967–80.664°W; zones West 6, Crocodile 2, Rankin 1.
- Five main-table rows have individual lengths: 72, 84, 120, 180, and 255 mm. Four length fields are missing. Salinity range 33.3–40.4 PSU, mean 36.82, sample SD 2.43. Temperature range 23.61–32.30°C.
- Reconciliation issue: NOAA 2021 report Table 5 gives n=12 site samples and salinity 33.3–40.4 PSU, mean 36.7 ±2.31. The nine raw rows match the reported range and approximate mean, but not n or exact SD. Keep raw nine-row extract and published n=12 separate until source aggregation/provenance resolves the difference.
- Collection-station subset produced zero exact-name `Paralichthys lethostigma` records and no broader Paralichthys/flounder string matches. This subset is separate from the full main species table; its lack of target rows does not negate main-table detections.
- Detailed nine-row table, environmental fields, discrepancy, and interpretation documented in `docs/FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md`. No raw source files committed; no model/profile/mask/scoring/production changes.


## 2026-11-28 | NOAA/AOML 2019 workbook acquisition blocked

- Manual workflow [run 46160840439](https://github.com/markeetox/LUPITA/actions/runs/46160840439) succeeded on `main`, SHA `92491226ff379597cb50b1cfcf3b05873f355a4f`.
- Artifact `south-florida-public-evidence`, ID `15269970886`, 28,887,271 bytes; expires 2026-12-12. Existing NOAA ERDDAP, NPS, FWC, and Florida Museum source files were acquired successfully.
- The NOAA/AOML 2019 workbook URL was attempted four times and returned HTTP 403 Forbidden. The artifact's `acquisition_summary.json` records the failure; no workbook file is present.
- NOAA/AOML's current [Data Products](https://www.aoml.noaa.gov/data-products/) and [Juvenile Sportfish Survey](https://www.aoml.noaa.gov/juvenile-sportfish-survey/) pages still advertise a downloadable workbook. Next: resolve the current official link target or test a browser-style request/referer, then rerun acquisition and audit the workbook before comparing with the nine ERDDAP rows and report Table 5 n=12.
- The discrepancy remains unresolved. No missing records are imputed; no raw data committed; no model/profile/mask/scoring/production changes.

## 2026-11-28 | NOAA/AOML 2024 Florida Bay report and denominator clarification

- Located and reviewed the 2024 NOAA/AOML annual report *Juvenile Sportfish Monitoring in Florida Bay, Everglades National Park: Monitoring and Assessment Plan Results from 2004 through 2023* (SeFSC-PEMD-HEB 2024-02, August 1, 2024): https://cerp-sfwmd.dataone.org/metacat/d1/mn/v2/object/urn:uuid:8e477b75-cc15-49c4-b009-2d3d5408abae.
- Southern Flounder is included in the report's list of 26 target species observed in the study area since project inception in 2004 and in its Table 5 species list. Figure 14 describes salinity observations across all MAP observations from 2004–2023. This is a newer program-level occurrence source, but the report's rendered Southern Flounder numeric table row and event-level records were not extracted.
- The 2024 Methods section says all sizes of other sportfish and additional fish/macroinvertebrates caught in every tow were identified, measured, and counted. A separate subset of 12 stations per month beginning in 2009 had all organisms under 100 mm preserved and lab-identified. This processing subset is not the same as the 2021 report's Southern Flounder n=12.
- Clarified denominator mismatch: the 2021 OAR-AOML-48 Table 5 caption defines n as site sample size; the 2024 report Table 5 caption defines n as number of individuals sampled. Do not compare these n values directly.
- The 2018 OAR-AOML-54 report's Table 4 caption refers to 25 species, but the individual rows are not exposed in searchable text. A failed full-text search for Southern Flounder/Paralichthys is not evidence of omission or non-detection.
- Latest NOAA workbook acquisition run [46168260876](https://github.com/markeetox/LUPITA/actions/runs/46168260876) succeeded overall, but both standard and browser-header requests returned HTTP 403. Artifact 15272448030 does not contain the workbook.
- Current reconciliation status: nine exact ERDDAP sample rows through 2016 versus 2021 report n=12 site samples remains unresolved. The 2024 report extends program-level context through 2023 but does not currently resolve the event-row discrepancy. No rows imputed; no raw source files committed; no species profile, mask, scoring, confidence, ingestion, production source, or publishing behavior changed.

## 2026-11-28 | FWC full FIM data access routes assessed

- Located FWC Fisheries-Independent Monitoring Program 69 in the Florida SEACAR Data Discovery Interface: https://data.florida-seacar.org/programs/details/69.
- The current program record describes monthly stratified-random monitoring from 1989 to current, approximately 10,000 net deployments annually, and species/catch/length plus water-quality, habitat, and location fields. It lists standardized Nekton and Discrete Water Quality exports updated in September 2026.
- The same portal states that full FIM data are available by request from the FWC program director and that downloads require a valid email address plus name, organization, occupation, and purpose. No form was submitted and no contact details were supplied; no download or outreach was performed. Florida Bay special-program coverage in these exports remains unverified.
- Assessed public SECOORA ERDDAP dataset FIMMAP_Counts: https://erddap.secoora.org/erddap/tabledap/FIMMAP_Counts.html. Its dataset summary lists Tampa Bay, Charlotte Harbor, both Indian River Lagoon sectors, Cedar Key, Apalachicola Bay, and Jacksonville, not Florida Bay. It is not a Florida Bay denominator source. The IOOS schema states individualCount=0 represents absence only when the method for establishing absence is documented.
- No new FWC Southern flounder rows are claimed. The existing positive-catch-only FWC GIS limitation remains. No species/profile/mask/scoring/confidence/ingestion/production changes; no raw data acquired.

## 2026-11-28 | Florida Bay acoustic telemetry source identified

- Located FACT/SECOORA project *How are Fish using Florida Bay: Impacts and Effects of Seagrass Distribution*: https://secoora.org/fact/projects/how-are-fish-using-florida-bay-impacts-and-effects-of-seagrass-distribution/.
- Project description reports 70 listening stations and 250 internal fish tags, with FIU, NOAA, FWC/FWRI, and Everglades National Park involvement. Project marked ongoing under FACT code CELASE.
- OTN public catalog lists dataset V2LCELASE, *Sportfish movement in Florida Bay*, with 20,730,746 catalog records, 100 stations, 478 deployments, last modified 2026-10-16: https://members.oceantrack.org/data/discovery/bypublic.htm.
- Catalog record counts are not unique fish counts, abundance, or target-species detections. Tagged species and Southern Flounder inclusion have not been verified. Do not use as Southern Flounder evidence until animal metadata are checked; possible use is habitat/movement context only.
- No telemetry data downloaded or integrated. No species/profile/mask/scoring/confidence/ingestion/production changes.

## 2026-11-28 | Species-specific Southern Flounder telemetry catalog leads

- OTN/FACT catalog lists SOFLOAR (*Southern Flounder on Artificial Reefs*) and SOFLONC (*ECU Southern Flounder Spawning Study*) as East Carolina University data projects.
- Both entries show Records=NA and LastModified=NA. Their locations, methods, time coverage, sample sizes, and public event-level data access are unverified. They are metadata leads only, not South Florida/Florida Bay occurrence evidence.
- No outreach or download performed; no new species locations claimed.

## 2026-11-28 | Acoustic telemetry species crosswalk and Carolinas Southern Flounder studies

- Florida Bay CELASE: related 3D Fish Telemetry / Coastal Fisheries Research Lab project page names Spotted Seatrout (*Cynoscion nebulosus*), Goliath Grouper (*Epinephelus itajara*), and Grey Snapper (*Lutjanus griseus*) as targets in two fine-scale arrays. Shared Florida Bay seagrass research framing, FIU lab, and Jonathan Rodemann strongly link this to CELASE, but the public page titles differ. Southern Flounder is not named as a target. Sources: https://secoora.org/fact/projects/how-are-fish-using-florida-bay-impacts-and-effects-of-seagrass-distribution/ ; https://telemetry.fish/project/florida_keys/.
- OTN V2LCELASE public listing provides 100 stations and 478 deployments but no Animal release file; the OTN page describes Animal products as tagged-animal release metadata. Do not infer species not listed in the associated project source. https://members.oceantrack.org/data/discovery/bypublic.htm.
- South Carolina Ashley River telemetry: 2016 NOAA-hosted conference abstract reports 119 Southern Flounder (>275 mm TL) tagged; 96% detected, 88% stayed in Ashley River, 12% moved into Atlantic in fall. Later GSMFC synthesis reports 118 analyzed fish and distances 0–263 km; >100 km movements in December/January. Keep 119 and 118 as separate source-specific counts; reason for difference not resolved. Sources: https://repository.library.noaa.gov/view/noaa/12670/noaa_12670_DS1.pdf ; https://www.gsmfc.org/publications/GSMFC%20Number%20310.pdf.
- SCDNR coastal receiver study: 120 VR2W receivers over approximately 100 nm of SC coast; Southern Flounder detections reported in SC/GA coastal waters, with two-thirds of detection days within five miles of shore. Partnership listing names Frederick Scharf, Morgan Hart, and Steve Arnott. Sources: https://dnr.sc.gov/marine/receiverstudy/methods.html ; https://www.dnr.sc.gov/marine/receiverstudy/finfish.html ; https://www.dnr.sc.gov/marine/receiverstudy/partnerships.html.
- North Carolina ECU acoustic project: 210 adult female Southern Flounder tagged in Albemarle, Pamlico, and Core Sounds in fall 2020/2021; 85 had detections reported in the 2022 abstract. Adult telemetry documented southward movements to Georgetown/Charleston SC and Savannah GA. The NC symposium separately describes a larval-dispersal model suggesting episodic connectivity as far south as Florida; this is model-based, not direct adult-tag detection or Florida occurrence. Sources: https://www.deq.nc.gov/about/divisions/marine-fisheries/hot-topics/flounder/southern-flounder-symposium ; https://repository.library.noaa.gov/view/noaa/48077/noaa_48077_DS1.pdf.
- ECU's 2024 dissertation models possible spawning locations for Southern Flounder captured near Beaufort Inlet, NC; not a Florida occurrence source: https://thescholarship.ecu.edu/items/d3015a0c-fe38-4580-9df0-195eec3e578e.
- OTN lists SCSOFL (SCDNR Southern Flounder tracking), SOFLONC (ECU Southern Flounder Spawning Study), and SOFLOAR (Southern Flounder on Artificial Reefs), all with Records=NA and LastModified=NA. Exact project-to-publication crosswalks and public tag-data access remain unverified.
- No raw tag data downloaded, no new South Florida detections or locations added, no occupancy/mask/profile/scoring/confidence/ingestion/production changes.

## 2026-11-28 | Northern Gulf Southern Flounder acoustic telemetry sources

- Galveston Bay Complex, Texas: Steffen et al. 2023 tagged 60 adult Southern Flounder with acoustic transmitters and used 42 receivers. Array recorded 370,918 detections from Nov 2016–Jul 2018. Analysis: 21 migrators, 11 residents, 26 unclassified, 2 never detected. Migrators generally exited through tidal passes in November–December; residents often remained through winter/spring. Separate conventional tagging included one 221-km southward recapture within Texas. No Florida detection documented. Full paper: https://www.tamug.edu/grihms/pdf/Steffen%20et%20al.%202023%20ECSS.pdf.
- Saint Louis Bay, Mississippi: Chee et al. 2025 reports 80 acoustic-tagged Southern Flounder; 11 classified as migrators to offshore spawning locations and 16 as residents overwintering inshore. University of Southern Mississippi repository: https://aquila.usm.edu/fac_pubs/22320/.
- Mobile Bay, Alabama: Dauphin Island Sea Lab CAAMP redesigned in 2019 for Southern Flounder offshore migration, using a 68-receiver array across Mobile Bay and tidal rivers. Public project page gives design but no sample count or event-level results: https://www.disl.edu/who-we-are/spowers/projects/caamp/.
- Alabama DCNR 2025 article describes a broader five-year acoustic/conventional tagging program, offshore residency, and migration research, but supplies no tag-level Southern Flounder records or Florida detections: https://www.outdooralabama.com/articles/research-inshore-species-yields-interesting-revelations.
- These Gulf studies document migration/residency context but do not establish Southern Flounder detections in Florida or South Florida. No raw telemetry data downloaded, no new Florida occurrence points, no occupancy/model/profile/mask/scoring/confidence/production changes.

## 2026-11-28 | NOAA Gray's Reef report: one Southern Flounder detected from SC at Georgia sanctuary

- NOAA Technical Memorandum NOS NCCOS 259 (2019), *Using Acoustic Telemetry to Understand Connectivity of Gray's Reef National Marine Sanctuary to the U.S. Atlantic Coastal Ocean*, reports one Southern Flounder tagged in Ashley River, SC (368 mm TL), detected at Gray's Reef NMS, Georgia, in January 2017. Five detections occurred over ten minutes. The fish had been detected 54 days earlier about 181 km north of Gray's Reef, near its Ashley River tagging area; it was not detected again after leaving the sanctuary.
- This is direct evidence of one SC-to-Georgia movement, not Florida. NOAA explicitly cautions against generalization from one individual and notes receiver coverage gaps. Acknowledgements confirm outside detection data were supplied by FACT and ACT networks, but the Southern Flounder case description reports only the Georgia visit.
- Source: https://nmsgraysreefeus2-dev.azurewebsites.net/media/docs/20200505-grnms-acoustic-telemetry.pdf (Section 3.3.5, Table 3.17, pp. 58–59; discussion p. 66).
- No verified Southern Flounder telemetry detection in Florida/South Florida found in reviewed public sources; do not infer absence from lack of public detections. No raw tags downloaded, no Florida points added, no model/profile/mask/scoring/confidence/ingestion/production changes.

## 2026-11-28 | FACT/iTAG cross-network detection access assessed

- FWC describes FACT as a partnership of 20+ organizations and 850+ receivers across the U.S. South Atlantic, Bahamas, and Caribbean, with 3,000+ tagged individuals from 60 species: https://myfwc.com/research/saltwater/telemetry/fact/.
- SECOORA states FACT members use an online system to match detections across FACT, ACT-MATOS, Migramar, ATAP, and OTN. Its public FAQ does not expose anonymous tag-ID searches or a downloadable full event feed: https://secoora.org/fact/the-facts/.
- FWC describes iTAG's orphan-tag database as a membership benefit for searching cross-array detections and uploading detections: https://myfwc.com/research/saltwater/telemetry/itag/. iTAG describes a collaborative Gulf data node: https://itagscience.com/ ; https://itagscience.com/about/.
- Cross-network matching exists, but the public sources reviewed do not provide open tag-level queries for all Southern Flounder IDs against Florida receivers. No outreach, membership request, or data-access form submitted due to public-source-only/no-outreach constraint.
- Public evidence documents one SC-tagged fish at Gray's Reef, GA, but no Florida detection for that individual or another identified Southern Flounder tag. This is an access/evidence limitation, not proof of absence. No restricted data accessed, no raw files downloaded, no Florida points or model changes.



## 2026-11-29 | Named-site SST profile metadata and validator audit reconciled

The handoff step to update 20 named-site SST profiles was already completed on `main` on 2026-11-16. First 10 profile metadata updates: [ce5fbcd](https://github.com/markeetox/LUPITA/commit/ce5fbcdcea4892b8f7056fea165908db3cb52903); remaining 10: [85070d8](https://github.com/markeetox/LUPITA/commit/85070d8d4c6d65fe88dfeaf9a8d509cdd994c4b5). The evidence report includes the owner-approved classification and a second source pass for Spot, Weakfish, and White grunt: [NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md](NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md).

Verified all 20 current JSON profiles directly from `main`:
- 1 `sourced`: Spanish mackerel.
- 14 `partly_sourced`: Atlantic croaker, blacktip shark, bluefish, bull shark, ladyfish, lane snapper, scup, spot, spotted seatrout, striped bass, summer flounder, weakfish, white grunt, winter flounder.
- 5 `provisional`: American shad, false albacore, spinner shark, tautog, tripletail.
- Every profile retains one active `sst_c` factor, original numeric range/ideal interval, weight 0.35, `gate=true`, and `required=true`. All 20 have species-specific factor and profile source lists plus explanatory `value_notes`.

CI and validator:
- Python tests succeeded for profile-update commits [43948363786](https://github.com/markeetox/LUPITA/actions/runs/43948363786) and [43948441071](https://github.com/markeetox/LUPITA/actions/runs/43948441071).
- Final validation [43952010312](https://github.com/markeetox/LUPITA/actions/runs/43952010312) succeeded and produced audit artifact ID `14269085094`.
- Audit: 130/130 profiles parsed and structurally valid; zero parse errors, zero model-compatibility issues, zero validator errors. Catalog totals: 568 warnings, 123 info findings, 23 temperature-only site pilots, 64 elevated active-evidence profiles, and active uncertain weight total 37.4.
- All 20 named-site SST profiles are classified `NEEDS MODEL REBUILD` because each is a single-factor temperature-only site model. The five provisional factors are active gates/required inputs and each carries 0.35 active uncertain weight. The 14 partly-sourced factors are partial evidence, not validated optima. Spanish mackerel is the only documented SST factor in this set.

No ranges, ideal intervals, weights, gates, required flags, factor activation, scoring, confidence, ingestion, or production behavior changed. No new workflow was dispatched in this review. The next owner decision is whether to review the five provisional active gates and model-scope limitations; do not change runtime behavior without explicit approval.


## 2026-11-29 | Confirmed named-site SST gate runtime semantics

Inspected `pipeline/sites.py` and `pipeline/scoring.py` after reconciling the 20-profile metadata update. For the named-site scorer:
- If an active factor has `required=true` and its input is missing, `score_site` returns `None`; that site cannot be scored.
- If an active factor has `gate=true` and its factor score is `<= 0`, the site returns a gated result and is excluded from the scored set.
- The scorer does not use `value_status` to suppress or soften a factor. That field is surfaced in diagnostics and interpreted by the species validator, but `provisional` does not deactivate the factor.

Therefore the five provisional SST factors in the 20-profile set are not merely marked uncertain: they remain active operational gates. This is especially important because all 20 named-site models have only one active factor. No gate, required flag, active flag, numeric range, ideal interval, weight, or runtime behavior was changed. Next owner decision: review whether any provisional SST gate should remain active while evidence is incomplete, and separately plan the missing biological dimensions needed to move beyond temperature-only pilots.

Code references: [pipeline/sites.py](../blob/main/pipeline/sites.py), [pipeline/scoring.py](../blob/main/pipeline/scoring.py), [pipeline/species_validator.py](../blob/main/pipeline/species_validator.py).


Additional implementation constraint confirmed from `pipeline/sites.py` and `pipeline/species_validator.py`: simply setting a sole active SST factor to `active=false` is not a safe mitigation. The site scorer then has no factor to evaluate and returns no score; the validator reports `no_active_weight`. Any decision to stop relying on a provisional SST gate therefore needs an explicit model-scope/availability treatment or a rebuild with independently supported factors. Do not flip active/gate/required flags as a standalone fix.


## 2026-11-30 | Owner approved rebuild of 20 named-site models before expansion

Created [NAMED_SITE_20_MODEL_REBUILD_PLAN_2026-11-30.md](NAMED_SITE_20_MODEL_REBUILD_PLAN_2026-11-30.md), commit [f8ea101](https://github.com/markeetox/LUPITA/commit/f8ea101c268adfa0be37c6cac5cdf4c230c1aff9). Updated `PROJECT_STATUS.md` to make this the active development priority.

Verified all 20 profiles are currently inlet-only, one-factor site pilots using active `sst_c` with weight 0.35, `gate=true`, and `required=true`. Audited `pipeline/sites.py`, `pipeline/scoring.py`, `pipeline/layers.py`, `data/parameters.json`, and `config/places.json`. The site scorer currently supports SST, tide, light, calendar season, and a structure shortcut that returns site catalog kind. The distance-to-inlet site function is a placeholder constant and cannot be used. Broader pipeline layers include bathymetry, slope/curvature, mapped habitat/structure, and currents, but the site scorer does not sample them yet.

Initial public-source research identified species-specific dimensions for Atlantic croaker (substrate, salinity, depth, seasonal movement), blacktip shark (life-stage-specific nursery conditions), bull shark (salinity/freshwater inflow and shallow habitat), ladyfish (brackish channels/current/eddy habitat), lane snapper (reef/grass/structure and spawning season), scup (structure/depth/seasonal migration), Spanish mackerel (seasonal migration/open water/reef/grass), spotted seatrout (grass/sand, seasonal depth, spawning timing, tide/light context), summer flounder (bottom substrate/depth/seasonal migration), tautog (reef/wreck/rock structure and seasonal movement), tripletail (floating-object association), weakfish (eelgrass edges and seasonal migration), and winter flounder (soft substrate and seasonal inshore spawning). Sources and limitations are recorded in the plan. These are research hypotheses, not activated scoring factors.

No species factors, numerical ranges, ideal bands, weights, gates, required/active flags, scoring, confidence, ingestion, or production data were changed. No new workflow was dispatched. Next step: complete source matrices for the remaining species, then measure layer availability and spatial resolution at each named site before implementing factor sampling.


## 2026-11-30 | Second evidence pass and site-catalog compatibility audit

Expanded `NAMED_SITE_20_MODEL_REBUILD_PLAN_2026-11-30.md` with public source leads for American shad, bluefish, false albacore, spinner shark, spot, and winter flounder, plus follow-up requirements for striped bass and white grunt. Latest plan commit: [db2eecc](https://github.com/markeetox/LUPITA/commit/db2eeccb4e1955ad3f25f955e5fd20362759f5a7).

New evidence highlights:
- American shad's key model dimension is anadromous river migration/spawning, not simply coastal inlet temperature.
- Bluefish and false albacore are highly migratory schooling coastal/ocean species; season and open-water context matter, while prey aggregation is not directly measured.
- Spinner shark needs life-stage separation between juvenile tide-following/nearshore nursery use and adult migration/pupping.
- Spot's life stages use different estuarine salinity, substrate, and depth zones; South Florida presence must be verified rather than assumed.
- Winter flounder uses shallow inshore spawning grounds and soft-bottom habitat, but its distribution is concentrated north of Delaware Bay.

Site catalog audit: all 20 profiles currently specify only `site_kinds: ["inlet"]`; current catalog has inlet, cut, flat, and channel-bridge sites. This is biologically mismatched for several species whose core habitat is river access, reefs/wrecks/shell structure, floating objects, or substrate/depth-defined flatfish habitat. Do not broaden site kinds or activate structure factors until the site geometry and data layer actually represent those habitat classes.

No profile changes, new factor activation, numeric calibration, runtime changes, or production changes. Next work: finish claim-level matrices for all 20 and assess actual spatial coverage/resolution of existing data layers at each named site.


## 2026-11-30 | Striped Bass and White Grunt evidence matrices; scorer/data-layer audit

Added [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [3e2e6a0](https://github.com/markeetox/LUPITA/commit/3e2e6a0446905c17ef476a3e0e0c607113ae2ca8). This completes claim-level source review for two species previously left for follow-up.

**Striped Bass**
- ASMFC's 2026 supplemental material distinguishes northern Atlantic migratory stocks, southern Atlantic populations south of Albemarle Sound that are primarily riverine/potamodromous, and the remnant Gulf population in the Apalachicola–Chattahoochee–Flint system.
- Spawning migration and nursery use are river/estuary connected, not generic inlet phenomena. The current profile's broad Atlantic/Gulf geographic envelope and inlet-only site catalog do not define a coherent stock-specific model scope.
- Existing timing preferences are marked `angler_lore` and cite a generic NOAA landing page; they are not supported for scoring by the reviewed sources.
- Disposition: no single generic coastal-inlet model. Choose the intended stock/region and add suitable river/estuary sites before defining factors.

**White Grunt**
- Florida Museum describes adults over reefs/hardbottom and sandy bottom, juveniles inshore in seagrass and other shallow habitats, nocturnal feeding migrations off reefs onto sandy/muddy/grassy areas, and Florida spawning peaks in May–June over offshore hardbottom/reefs.
- NOAA South Atlantic EFH and FWC profiles corroborate the broad habitat use, but do not provide a local numeric habitat-response curve.
- Disposition: strong candidate for a South Florida habitat-aware model after reef/seagrass site geometry and FWC mapped coverage are audited. Adult, juvenile, spawning, and nocturnal feeding contexts must remain distinct.

**Layer-to-scorer audit**
- FWC Unified Benthic Habitat v2.2 is queried only for lat 24–28, lon -83 to -79 and summarized around sites at 0.25 km (250 m) sampling resolution. It is currently attached to prediction output for display, not used in `score_site`.
- FWC reef/structure layers are loaded but not sampled by the named-site scorer. The current `structure_value()` returns the site's catalog kind.
- ETOPO 2022 is sampled at stride 15 (~3.75 arc-minutes, roughly 6–7 km in South Florida); slope and curvature inherit that coarse grid. Not suitable for reef/inlet microstructure.
- NOAA HF Radar is nominally 2 km/hourly, surface-only, and limited to the South Florida window. The 25 km satellite-altimetry fallback is too coarse for inlet-scale flow. Neither is currently sampled by the named-site scorer.
- Chlorophyll is nominally 4 km daily with cloud gaps and is not sampled by the site scorer.
- Tide, astronomical light phase, and calendar month functions exist, but each must be activated only for a species-specific evidence-backed role. A month lookup is not itself a spawning/migration model.
- `distance_to_inlet_value()` remains a constant placeholder; do not use it.

No profile values, factors, weights, ranges, gates, active/required flags, scorer behavior, production outputs, or raw data were changed. Next: produce per-site source coverage/resolution diagnostics before writing any new spatial sampler.


## 2026-11-30 | Audited latest published data snapshot for all 20 named-site profiles

Read the `data` branch's 20 species prediction JSON files from export commit `d91052bdb7ffde5deb0c0b70bca47585649da431`, deployed from main SHA `e998d586618b7a8c9f6736a16cef247a68050496`. Source run: [46326192547](https://github.com/markeetox/LUPITA/actions/runs/46326192547). Snapshot generation time: 2026-11-29 23:59:34 UTC.

Added [NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md](NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md), commit [67c289b](https://github.com/markeetox/LUPITA/commit/67c289ba741ea5193e1750bed5780c786376e0eb).

- All 20 profiles had prediction output; every returned site had one active factor and Low confidence.
- `environmental_data_coverage: 1.0` is not full ecosystem coverage. It reflects that the only active factor, SST, was available.
- Across the 20 outputs, 18 unique named-site points appeared. FWC benthic habitat was mapped in 8 site buffers and unknown in 10.
- Mapped buffer coverage: Government Cut 93%, Haulover 91%, Port Everglades 48%, Hillsboro 46%, Bear Cut 90%, Boca Raton 63%, Boynton 33%, Lake Worth 53%. Top-class percentages are composition among mapped categories; mapped coverage is a separate denominator.
- NDBC buoy SST inputs include long site distances: Golden Gate 30.62 km, Humboldt Bay 30.34 km, Hillsboro 28.85 km, Boca Raton 30.70 km, and Lake Worth 18.13 km. The nearest source may be a regional buoy rather than a site-local reading.
- MUR SST timestamp was 2026-11-28 09:00 UTC; at snapshot generation it was about 39 hours old and flagged delayed against the 36-hour warning threshold. NDBC freshness is unconfigured.
- FWC habitat is descriptive output only; it is not used by `score_site`. Unmapped buffers remain unknown, never negative habitat evidence.

No profile or production data changed. Next: design and test a site-layer sampling interface, initially exposing FWC habitat coverage and composition as shadow diagnostics. Do not activate a habitat score until site geometry, model scope, and independent validation are addressed.


## 2026-11-30 | Found missing longitude filter in named-site scorer

Compared all 20 published `data/api/v1/species/*.json` outputs from export commit `d91052bdb7ffde5deb0c0b70bca47585649da431` against the matching species profile `lon_range` values. All 20 profiles declare `[-100, -50]`. `pipeline/sites.py::score_sites()` applies `site_kinds` and `lat_range`, but does not apply `lon_range`.

Result: 52 of 185 published species-site rows (28.1%) fall outside their profile's configured longitude range; 18 of 20 profiles are affected. Six distinct western sites are implicated: San Diego Bay Entrance (-117.240), San Pedro Harbor Entrance (-118.210), Golden Gate Entrance (-122.480), Humboldt Bay Entrance (-124.220), Columbia River Entrance (-124.080), and Strait of Juan de Fuca (-124.720). Only 133 rows are inside the configured longitude range. Ladyfish and Lane Snapper had no out-of-range rows because their latitude filters excluded the western points.

Updated [NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md](NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md), commit [46bc021](https://github.com/markeetox/LUPITA/commit/46bc021b6a880e175da7f7d67be915caa8cf1248).

This is a production site-eligibility defect. The minimal fix is to apply `lon_range` alongside `lat_range` in `score_sites()`, with tests for inclusive bounds and profiles without a longitude range. No code or production output was changed because this would change which sites are eligible and explicit approval is required. Do not use the 52 out-of-range rows for model calibration or validation.


## 2026-11-30 | American Shad and Atlantic Croaker claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [4460eea](https://github.com/markeetox/LUPITA/commit/4460eea0fff4f157a3b4161c16e1beffde9d0083), then organized section numbering and source list in [02a8a56](https://github.com/markeetox/LUPITA/commit/02a8a56982ea040381b3c649394fc1cb7c304c1c).

**American Shad**
- ASMFC and FWC evidence confirms anadromous migration to natal rivers and Florida spawning runs in the St. Johns/St. Marys systems.
- FWC monitors St. Johns adult runs January–March (sometimes into April) and juvenile production March–August; USFWS says Florida adults may return as early as November; ASMFC assessment material describes Florida/Georgia entry December–February. Preserve these source-specific windows rather than forcing a single date range.
- Spawning occurs in tidal/non-tidal freshwater reaches, with reported 12–21°C water and flow/velocity, photoperiod, turbidity, and temperature influences. These are not year-round coastal SST preference data.
- Current catalog has no St. Johns/St. Marys river reach sites. The profile's provisional SST gate remains unsupported as a general coastal-site gate.

**Atlantic Croaker**
- SCDNR and NOAA/GSMFC describe adult mud/sand and structured-bottom use, juvenile shallow muddy/detritus-rich upper-estuary use, salinity/life-stage shifts, and fall/winter offshore spawning.
- NOAA depth information is size- and season-dependent; juvenile depth/abundance relationships differ from adult seasonal offshore movement. ETOPO's coarse resolution is not suitable for shallow nursery-channel detail.
- FWC describes typical Florida occurrence north of Tampa Bay and north of Cape Canaveral; UF/IFAS similarly reports the species is seldom found south of Tampa Bay or the Indian River Lagoon. This is a caution against treating Miami-area sites as well-supported, not an absolute absence boundary.
- Bottom-temperature observations cannot validate the current SST band. Current factors unchanged.

The detailed matrices now cover 4/20 species: Striped Bass, White Grunt, American Shad, and Atlantic Croaker. No profile factors, numeric ranges, gates, scoring, production behavior, or raw data changed. Next matrix batch: Blacktip Shark and Bull Shark, focusing on stage-specific Florida nursery studies.


## 2026-11-30 | Blacktip Shark and Bull Shark claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [294a6e5](https://github.com/markeetox/LUPITA/commit/294a6e5284ff6a2c8d70b53fc5000ae3189aacc4).

**Blacktip Shark**
- FWC describes Florida coastal/bay/estuary use, spring/early-summer pupping in shallow bays, juvenile use of barrier islands/salt marsh/estuaries, and winter southward/deeper migration.
- NOAA GULFSPAN 2022 captured nine blacktips across a northern Gulf survey; most were juveniles, with one YOY inshore and one adult offshore. Low sample size makes this habitat context, not a calibration dataset.
- Existing timing weights cite a generic NOAA homepage and remain unsupported for scoring. Existing SST ideal is not validated for South Florida.

**Bull Shark**
- FWC describes Florida estuary/nearshore/offshore distribution, freshwater tolerance, and nursery use of shallow bays/coastal lagoons.
- Southwest Florida telemetry and survey evidence show ontogenetic habitat partitioning: neonates/YOY in Caloosahatchee riverine nursery, older juveniles in adjacent bays; salinity and freshwater inflow strongly influence juvenile distribution.
- Indian River Lagoon tracking documented use of dredged channels, marinas, and outfalls by age-0/juvenile sharks, but the study sample was small; this does not justify a general artificial-habitat preference factor.
- Shark River Estuary telemetry supports age-dependent movement and individual variation.
- Biscayne Bay adult/subadult telemetry (16 analyzed sharks) found higher mature-female residency in the cooler dry season (November–February), lower residency in the warmer wet season (June–October), negative association with SST above 27°C in Biscayne Bay, and different SST relationships in the Florida Gulf Coast and Atlantic regions. Florida Keys showed no significant SST relationship and may be a corridor.
- Existing bull-shark factor blends adult/subadult and juvenile evidence; these life stages require separate model scopes. Salinity/freshwater inflow are not currently available to the named-site scorer.

Detailed matrices now cover 6/20 species. No profile factor settings, numeric ranges, gates, timing weights, scoring, or production output changed. Next batch: Spanish Mackerel and Spotted Seatrout.


## 2026-11-30 | Spanish Mackerel and Spotted Seatrout claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [e2c3c4e](https://github.com/markeetox/LUPITA/commit/e2c3c4ee9b1d1eed7e5ca747f1c23c27402c387d).

**Spanish Mackerel**
- FWC and ASMFC describe a fast, schooling, open-water species that also uses deeper grass beds, reefs, and estuaries.
- Atlantic and Gulf populations are distinct. Atlantic fish migrate north in spring and return to Florida in fall/winter; Florida spawning is reported July–September. Gulf movement differs.
- ASMFC supports a broad adult thermal association around 21–27°C and rare occurrence below 18°C, consistent with the current SST band as a species-level association, but not a local South Florida catch-response curve.
- Baitfish aggregation is important but not measured by current layers. Current dusk/tide/front timing weights remain unsupported `angler_lore`.

**Spotted Seatrout**
- FWC, Florida Museum, and ASMFC describe estuary-limited life history, seagrass/sand use, shallow nursery areas, and adult use of grass beds, creek mouths, oyster/live bottom, and nearby structures.
- Florida spawning season varies by region. FWC and Florida Museum describe inshore March–November generally, Florida Bay March–October with spring/late-summer peaks, and Gulf coast Florida peaks in June–August.
- FWC Tampa Bay spawning mapping (2003–2005) found aggregation sounds across several habitat types but most often at seagrass sites; proximity to shoreline, shallow depth, and high dissolved oxygen were associated. Do not generalize these as universal numeric thresholds.
- Florida Bay spawning temperature observations differ from broader regional accounts; preserve study region and measurement context. Current SST ideal is not a universal spawning optimum.
- Current timing weights are `angler_lore`, while night spawning evidence applies specifically to spawning behavior.

Detailed matrices now cover 8/20 species. No profile factors, ranges, gates, weights, timing rules, scoring, or production outputs changed. Next batch: Spinner Shark and Tripletail.


## 2026-11-30 | Spinner Shark and Tripletail claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [d07c715](https://github.com/markeetox/LUPITA/commit/d07c715ca158ccc9246aa6ca4419bcbc44ec78c3).

**Spinner Shark**
- Florida Museum and FWC describe inshore/offshore use, high salinity association, spring/summer inshore reproduction, and juvenile use of shallow estuarine waters.
- NOAA EFH sources identify Apalachicola Bay and Cape Canaveral–Cocoa Beach nursery areas, but note that Florida pupping grounds are not fully defined.
- Nursery field observations are small and life-stage-specific; they do not validate the current adult/named-site SST ideal. Current timing weights remain `angler_lore`.

**Tripletail**
- FWC and Florida Museum describe a strong association with floating objects. Juveniles use Sargassum/drift algae; adults associate with buoys, markers, pilings, jetties, wrecks, and other floating cover.
- Florida presence is mainly spring through fall; Gulf adults move south as waters cool. Spawning is primarily summer, with July/August peaks.
- Larval temperature/salinity/depth observations do not validate the adult year-round SST interval.
- LUPITA has no Sargassum, drifting-object, or time-varying buoy/marker availability layer. FWC reef/hardbottom and generic site-kind values are not substitutes.
- Current timing weights are `angler_lore`.

Detailed matrices now cover 10/20 species. No profile factor settings, numeric ranges, gates, timing rules, scoring, or production outputs changed. Next batch: Bluefish and False Albacore.


## 2026-11-30 | Bluefish and False Albacore claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [b22d487](https://github.com/markeetox/LUPITA/commit/b22d4876539313f9fdf386031cba7ed2abce7b55).

**Bluefish**
- ASMFC and FWC describe seasonal north/south migration, offshore spawning, juvenile estuarine use, and large size-segregated schools following prey.
- FWC identifies a strong winter migration of the northeast Atlantic stock to Florida's east coast. This is seasonal use, not evidence of year-round South Florida residency.
- ASMFC says juveniles are less common in the South Atlantic Bight and notes that adult/juvenile habitat extends inshore/offshore; the current site-point model cannot resolve mobile schools or prey fields.
- The current thermal interval is broad occurrence context, not a locally calibrated South Florida optimum. Timing weights remain `angler_lore`.

**False Albacore / Little Tunny**
- Confirmed taxonomy: `Euthynnus alletteratus`, not Albacore Tuna. The species is a mobile, size-schooling coastal-pelagic fish.
- Seasonal north/south movement and offshore spawning are described by NC DEQ and Florida Museum. Gulf spawning evidence includes a 24–28°C reproductive window, which is not a year-round adult habitat optimum.
- NC DEQ reports limited western Atlantic life-history research and no stock assessment. Landings are not site-level abundance or catch-rate validation.
- The current SST factor relies on a FishBase model-derived estimate and remains provisional; prey-school availability is a major missing layer. Timing weights remain `angler_lore`.

Detailed matrices now cover 12/20 species. No profile settings, factors, ranges, weights, gates, timing rules, scoring, or production outputs changed. Next batch: Summer Flounder and Winter Flounder.


## 2026-11-30 | Summer Flounder and Winter Flounder claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [e95bef8](https://github.com/markeetox/LUPITA/commit/e95bef82df3dcd266eeed71d89d9bccd543cb318).

**Summer Flounder**
- NOAA, FWC, and ASMFC describe a Nova Scotia-to-east-Florida Atlantic range, with abundance centered in the Mid-Atlantic; FWC explicitly says not in the Gulf.
- Adults move inshore in late spring/summer and offshore in fall/winter; spawning is offshore in fall/winter with latitude-specific timing. Juveniles use marsh creeks, seagrass, mudflats, and open bays; adults are demersal and mainly use sandy/mixed bottom.
- Current profile's longitude envelope spans the Gulf despite FWC's Atlantic-only range. Current inlet-only site geometry and SST band do not represent a validated benthic habitat model.

**Winter Flounder**
- NOAA describes the Northwest Atlantic range to North Carolina, with highest abundance north of Delaware Bay; ASMFC's broader summary extends the range farther south but notes highest concentrations in New England/Mid-Atlantic. Keep this source difference visible.
- Three stocks are managed (Gulf of Maine, Georges Bank, Southern New England/Mid-Atlantic). Seasonal movements and spawning timing vary by stock/latitude.
- Adults spawn in shallow inshore areas during winter/spring and use estuaries/soft sediments; adults and juveniles use multiple sand/mud/clay/pebble substrates. NOAA sources differ on thermal preference context; do not average into a universal optimum.
- Latest published output had four sites, three outside configured longitude range, leaving one in-range site. The current site catalog does not provide enough northern candidate coverage for a meaningful model.

Detailed matrices now cover 14/20 species. No profile factor settings, numeric ranges, gates, weights, timing rules, scoring, or production outputs changed. Next batch: Ladyfish and Lane Snapper.


## 2026-11-30 | Ladyfish and Lane Snapper claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [1dd7202](https://github.com/markeetox/LUPITA/commit/1dd7202269d4e603318d604a6039c6af3a49e87a).

**Ladyfish**
- Florida Museum and McBride et al. (2001) support coastal/estuarine use and strong ontogenetic salinity movement. In Tampa Bay and Indian River Lagoon, age-0 fish concentrated below each estuary's median salinity, then moved toward higher salinity/lower estuary and beaches in autumn.
- The paper explicitly notes that larvae/juveniles can survive hypersaline waters and that salinity effects on growth/mortality remain unclear. No narrow salinity gate is justified.
- Current SST range is based on collection/tolerance observations (about 11–35°C), not an optimum. Current scorer lacks salinity/freshwater inflow. Timing weights remain `angler_lore`.

**Lane Snapper**
- FWC and NOAA/Gulf Council sources describe juvenile inshore grass/mangrove/shallow reef use and adult natural/artificial reef, channel, and offshore structure use.
- Spawning is reported March–September, with June–August peak in the 2025 Gulf framework action.
- The current FWC benthic map could provide broad seagrass/hardbottom/soft-bottom diagnostics in South Florida, but it cannot resolve reef quality or mangrove-root complexity; inlet-only site points do not represent these habitat classes.
- Current SST band is broad thermal context, not a calibrated surface-temperature preference. Timing weights remain `angler_lore`.

Detailed matrices now cover 16/20 species. No profile factor settings, numeric ranges, gates, timing rules, scoring, or production outputs changed. Next batch: Scup and Spot.


## 2026-11-30 | Scup and Spot claim-level matrices completed

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [d31a206](https://github.com/markeetox/LUPITA/commit/d31a206aefe38d439126cf98b5a2d9e44e0a01af).

**Scup**
- ASMFC and NOAA describe a migratory, schooling Northwest Atlantic demersal fish, centered Cape Cod–Cape Hatteras. Spring/summer inshore spawning and autumn/winter offshore migration are distinct seasonal states.
- Juveniles and adults use sand, mud, mussel beds, eelgrass, rock, artificial reefs, wrecks, and other structures; adult depth changes seasonally.
- Most abundance/spawning evidence is northern/mid-Atlantic. Current profile has three published sites, two outside its longitude bounds, one in-range, and no FWC habitat coverage. Not a South Florida model.

**Spot**
- SCDNR/NOAA describe adults in estuaries, tidal creeks, shallow coast, muddy/sand-mud bottoms; juveniles use low-salinity creeks and mud/detritus; offshore fall-to-early-spring spawning and larval return to estuaries.
- South Florida occurrence is unresolved: Florida Museum collection data include South Florida, while VIMS and FishBase summaries indicate the southern tip may be outside regular seasonal fisheries/absent. Keep this conflict explicit.
- Spot is often confused with Atlantic Croaker; species-level identification quality must be audited before occurrence records are used as evidence.
- Existing SST association is based on a Mississippi offshore bottom-temperature study, not a local South Florida surface-temperature curve. Timing weights remain `angler_lore`.

Detailed matrices now cover 18/20 species. No profile settings, scoring, or production outputs changed. Final matrix batch: Tautog and Weakfish.


## 2026-11-30 | All 20 species claim-level evidence matrices complete

Completed Tautog and Weakfish in [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [1298ff0](https://github.com/markeetox/LUPITA/commit/1298ff0dd6ed0a7013e5ca5f94dfe6e4bd2891e8). The full cohort of 20 now has claim-level source matrices.

**Tautog**
- ASMFC/Mass.gov describe a northern Atlantic structure specialist. Adults use rocky reefs, boulders, wrecks, jetties, mussel/oyster beds, and complex structure; juveniles use eelgrass, macroalgae, mussel beds, and shallow cover.
- Seasonal inshore/offshore movement is linked to bottom-water temperature thresholds, not a universal SST optimum. Spawning is in/near estuary entrances, with latitude-dependent timing.
- The current scorer's `structure_type` shortcut returns the catalog `kind`, not measured structure/relief. Current site geometry is inlet-only and lacks verified northern reef/wreck/eelgrass layers.

**Weakfish**
- ASMFC/VIMS/SCDNR describe a Mid-Atlantic/Southeast estuarine species with spring inshore migration/spawning, fall offshore/south migration, juvenile nursery use of deeper estuary/rivers, and adult use of grass/channel edges.
- Florida weakfish occurrence is complicated by hybridization with sand seatrout and other seatrout. The 2016 ASMFC assessment adjusted Florida landings for hybrids and noted additional sampling was needed.
- Current SST factor overlaps a reported 16–24°C migration isotherm but this is not a validated optimum. Current timing weights remain `angler_lore`.

**Evidence phase complete: 20/20 matrices.** Next:
1. Obtain explicit approval for a minimal `lon_range` filter fix in `pipeline/sites.py` plus regression tests. The latest published snapshot contains 52 out-of-range species-site rows across 18 profiles.
2. Define each model's stock/region/life-stage and required site geometry.
3. Build reproducible site-level sampling diagnostics (source/time, resolution, vertical layer, valid cells, mapped coverage, unknown semantics).
4. Shadow-test existing FWC habitat summaries; no habitat score activation before geometry and validation.
5. Design species-specific factors and independent holdout validation.

No production code, profile settings, factor ranges, weights, gates, scoring, ingestion, or output data changed during this evidence phase.


## 2026-11-30 | Longitude-filter fix scope verified; no patch applied

Inspected `pipeline/sites.py` and existing regression coverage:
- `score_sites()` at approximately line 203 reads `site_kinds` and `lat_range`, but never reads `lon_range`.
- `tests/test_domain_filtering.py::test_sites_lat_range_filtering` covers latitude filtering only. No site-level longitude-boundary test exists.
- Proposed minimal patch: apply the configured `lon_range` with inclusive lower/upper bounds alongside `lat_range`; preserve existing behavior when `lon_range` is absent; add tests for west/east exclusions, inclusive endpoints, and profiles without longitude bounds.
- This is a production site-eligibility change. It remains unimplemented pending explicit approval. No code was modified and no test suite was run for this documentation-only review.
- Corrected section numbering in the 20-species evidence matrix in commit [702db5f](https://github.com/markeetox/LUPITA/commit/702db5fb85b81ffefe0768ab46cbafb3a1277bda).


## 2026-11-30 | Non-scoring named-site grid sampler implemented and tested

Added `pipeline/site_sampling.py` and `tests/test_site_sampling.py`.

The helper summarizes gridded environmental values inside a site's circular buffer without scoring:
- total / valid / unknown cell counts and valid coverage;
- min, p10, median, p90, max;
- nearest valid-cell distance;
- aligned-grid spacing, distinct from native source resolution;
- caller-provided dataset, observation timestamp, vertical layer, and native-resolution metadata;
- explicit unknown reasons for unavailable layers, no grid centers inside the buffer, and no valid cells.

It does not use nearest-cell substitution, fill gaps, or treat missing data as absence. It is not integrated into `score_sites()`, `build_fish_json()`, or production output.

Commits:
- `2fb2a30` sampler implementation
- `b5b102a` initial tests
- `5849b73` site-buffer test geometry correction
- `1a2b169` nearest-valid-cell expectation correction

The initial tests caught two incorrect test expectations, not sampler logic: the first radius did not include the four corner cells, and the site's center cell was deliberately missing, so the nearest valid cell was about 1.009 km away. After correcting those expectations, full Python tests and species audit passed: [workflow run 46420320681](https://github.com/markeetox/LUPITA/actions/runs/46420320681), **341 passed, 115 warnings**.

Existing FWC habitat sampler was rechecked: it uses a 250 m descriptive grid with 4x sub-sampling, FWC Unified Reef Map v2.2 release metadata (2025-01; component source dates vary), and preserves unmapped portions as unknown. The current FWC summary is descriptive only and does not affect site score.

Next:
1. Add source-specific adapters for existing loaded layers so native resolution, aligned-grid spacing, source timestamp, vertical layer, and quality metadata cannot be confused.
2. Produce a reproducible, non-scoring site-by-layer report for the eligible site set.
3. Review site geometry against species life-stage/region before considering any factor.
4. Keep the longitude filter correction separate; it remains a production eligibility change and was not included in the user's generic "continue" instruction.

No profile settings, scoring, production output, or ingestion behavior changed.


## 2026-11-30 | Named-site geometry audit completed

Added [NAMED_SITE_20_SITE_GEOMETRY_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_SITE_GEOMETRY_MATRIX_2026-11-30.md), commit [a43491b](https://github.com/markeetox/LUPITA/commit/a43491bc2646faab37ffa45a06e9c095b56e821e).

Read-only inspection of `config/places.json` and all 20 profiles:
- All 20 profiles use `model: "sites"`, `site_kinds: ["inlet"]`, and longitude range [-100, -50].
- The catalog contains 26 approximate point/radius entries: 8 South Florida inlet-kind points, 4 cuts, 3 flats, 1 channel/bridge point, and 10 other regional inlets.
- Catalog note explicitly limits these positions to approximate orientation/snook-site use and says they are not for navigation.
- Every profile currently excludes all 4 cuts, 3 flats, and the channel/bridge point by allowing only `inlet`.
- Species-specific geometry needs differ materially: river connectivity, estuarine nursery, shallow benthic flats, reef/hardbottom, coastal pelagic/shelf, floating surface structure, and northern regional habitats.

The per-species geometry matrix documents these requirements and current catalog mismatches. No site/profile changes made.

Recommended next: build one verified South Florida pilot geometry set, likely a habitat-based pilot for White Grunt or Lane Snapper. Use separate reef/hardbottom and seagrass geometries; do not convert approximate inlet points into habitat polygons or broaden all species site kinds indiscriminately.


## 2026-11-30 | White Grunt selected as first South Florida habitat-model pilot

Added [WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md](docs/WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md), commit [72a07f8](https://github.com/markeetox/LUPITA/commit/72a07f88ea0c6b945bf485c5f68452dc38de91ce).

Why White Grunt first:
- Florida Museum and NOAA South Atlantic EFH support adult reef/hardbottom association and juvenile inshore seagrass habitat.
- Florida Museum documents daytime reef aggregation and nocturnal movement to adjacent sand/mud/grass feeding grounds.
- Florida Museum reports Florida spawning peaks in May and June.
- FWC Unified Reef Map v2.2 Level 0 provides regional South Florida benthic habitat mapping, but only at broad class level and with component maps of varying dates/scales.

Design separates juvenile nursery, adult daytime refuge/aggregation, nocturnal feeding context, and spawning season. No numeric weights, gates, suitability curves, or factors are proposed.

Important profile issue recorded: current White Grunt SST notes disclaim a locally validated optimum, while `reason_template` says “preferred thermal range.” This is misleading user-facing language and should be corrected before future activation, but no profile file was edited. Existing `angler_lore` light/tide/front timing weights remain unsupported for the pilot. The site scorer's `structure_type` is only the catalog kind, and `distance_to_inlet` is a placeholder; neither is valid habitat input.

Next: research-only inventory of FWC natural reef/hardbottom, artificial reef, seagrass, and sediment geometries, with original source IDs, dates, scales, CRS, and geometry quality. Then identify independent White Grunt occurrence/effort data for holdout validation.


## 2026-11-30 | White Grunt validation-data audit

Added [WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md](docs/WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md), commit [3960e99](https://github.com/markeetox/LUPITA/commit/3960e998248d3b03cf197a5123e339e4600c965f). Updated pilot design in commit [bb1288b](https://github.com/markeetox/LUPITA/commit/bb1288bf105c8a3e12c9ca83eb323fd8c6131912).

Findings:
- SEFCRI 2012–2016 fishery-independent reef assessment: 1,360 PSUs, >1.2 million fish, 177 m² SSU/site, survey area from Martin County to Government Cut, May–October sampling, and habitat/depth/relief stratification.
- White Grunt in SEFCRI: mean occurrence 43.8% per SSU and mean density 1.89 fish/SSU. Keys and Dry Tortugas were higher. These are regional summaries, not point-level scores.
- NOAA NCEI publishes analysis-ready SEFCRI CSVs for 2016 (18 MB; accession 0169400) and 2021 (17 MB; accession 0253454). Both use 7.5 m radius stationary point counts and expose coordinates, depth, habitat, rugosity/habitat class, subregion/stratum, species, length, and count.
- NOAA RVC metadata says analysis-ready rows average replicate samples at SSU and add zero records. A zero is usable as a non-detection only after validating the sample-unit join; missing rows remain unknown.
- The 2012–2016 report warns that early juvenile 0–5 cm fish are poorly represented by the point-count method. Do not use low juvenile counts as evidence of nursery absence.
- SECOORA's FWC FIM subset includes White Grunt but its current page exposes only Sarasota Bay, so it is not a South Florida nursery validation dataset.

Pilot scope refined to adult reef/hardbottom first. Juvenile seagrass nursery stays separate pending local juvenile observations. 2021 may serve as a temporal holdout if earlier observations are used for development, but it belongs to the same NCRMP/RVC survey family.

The CSV downloads were identified but could not be retrieved in this environment. No row-level records or counts were extracted; data are identified/promising, not yet ingested or validated. No profile or production changes.


## 2026-11-30 | Consolidated NOAA RVC ERDDAP dataset identified

Expanded [WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md](docs/WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md), commit [72adde7](https://github.com/markeetox/LUPITA/commit/72adde793a32e06d265c6cce02dd9a3b2a75c82b).

NOAA NCEI's `CRCP_Reef_Fish_Surveys_Florida` ERDDAP table has a consolidated 2014-2024 time range and Florida Reef Tract spatial extent. It exposes station coordinates, date/time, depth, habitat type, rugosity, subregion, species scientific/common names and code, length, count, time seen, region, and protection status. This is the strongest identified row-level candidate for adult reef-habitat validation.

The metadata page is accessible, but the constrained data query endpoint could not be retrieved in this environment. White Grunt row counts, station counts, and coordinates remain unknown. No assumptions about species code or record totals made. No production changes.


## 2026-11-30 | White Grunt juvenile-stage and seagrass data audit

Expanded [WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md](docs/WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md), commit [42ba540](https://github.com/markeetox/LUPITA/commit/42ba540b5e8a174f5f84d4c65995b5c25056eafc), and pilot design, commit [8932f11](https://github.com/markeetox/LUPITA/commit/8932f11fe1cbd7cff02f26cc1e71a949d56cd356).

- NOAA's 2007 Florida Bay report: 1,606 White Grunt in bi-monthly otter-trawl collections, 1984–2001; mostly stage 0–2 juveniles; western Florida Bay abundance, absent north-central/eastern areas. Regional/basin summaries only, not contemporary site-level records.
- Lindeman (1997) Biscayne Bay evidence summarized in the report differentiates recently settled, 15–50 mm SL, and >50 mm SL juvenile habitat use. Newly settled fish use seagrass/macroalgae, invertebrate assemblages, and sediment; 15–50 mm also use exposed hardbottom and mangrove prop roots; >50 mm use mangrove prop roots/invertebrate assemblages and were absent from attached seagrass/macroalgae in that study.
- FWC Statewide Seagrass layer 15 is public polygon geometry with source date/metadata and continuous/patchy categories. Source dates 1987–2025; compilation current to August 2026 data available to FWRI. Not all areas mapped; not valid for statewide time-series comparison or navigation.
- FWC FIM Program 69 is potentially valuable for local juvenile observations (monthly stratified random sampling, roughly 10,000 net deployments/year, fish lengths/counts/coordinates, salinity/temp/depth, bottom/SAV/shoreline habitat), but its data access is request-based and requires email/organization/purpose. No request was made; current SECOORA subset is Sarasota Bay only.

The juvenile model must be separated into at least three length-stage states, not one generic seagrass factor. Adult reef/hardbottom remains the first pilot. No production changes.


## 2026-11-30 | White Grunt RVC extraction utility implemented and tested

Added `scripts/audit_white_grunt_rvc.py` and `tests/test_white_grunt_rvc.py`. The script uses Python standard library only, queries NOAA NCEI's consolidated `CRCP_Reef_Fish_Surveys_Florida` ERDDAP table for one scientific name/region/year range, and writes local CSV plus JSON summary. It is not connected to scoring and does not commit raw fish records.

Default query: `Haemulon plumierii`, `SEFCRI`, 2014–2024. Supports an alternate scientific-name spelling. Summary includes rows, station groups, positive/zero-only groups, habitat types, depth/length/coordinate ranges, and species codes. It excludes the `-9` missing-length sentinel from length ranges and counts it separately. Zero-only station groups remain candidates only until the complete station universe and zero semantics are verified.

The first test iterations exposed environment and test-fixture issues (pandas was not installed in CI; the script was converted to standard-library CSV handling; a literal-newline typo and duplicate fixture key were corrected). Final full test and species audit passed: [run 46422372523](https://github.com/markeetox/LUPITA/actions/runs/46422372523), **346 passed, 115 warnings**.

Run when network access is available:
```bash
python scripts/audit_white_grunt_rvc.py --region SEFCRI --start-year 2014 --end-year 2024
```

The NOAA data rows are still not downloaded or inspected. No raw data or production profile changes.


## 2026-12-01 | White Grunt parent validation: transient NOAA download failure and retry fix

Manual run [46684710115](https://github.com/markeetox/LUPITA/actions/runs/46684710115) confirmed the prior alphanumeric sampling-unit fix worked: ERDDAP extraction completed with 5,250 rows, 2,066 SSUs, 944 positive SSUs, and 1,122 zero-only candidate SSUs. The parent-file validator then received HTTP 502 Proxy Error while following an NCEI archive download redirect. No parent CSV was validated and no zero semantics were confirmed.

Updated `scripts/validate_white_grunt_parent_rvc.py` with up to five attempts for transient HTTP statuses (408/425/429/500/502/503/504) and network/time-out failures; honors Retry-After when supplied, otherwise uses bounded exponential backoff; downloads to a `.part` file and atomically renames only after a complete transfer. Non-retryable HTTP errors stop immediately. Added regression tests covering retry-after-502 and no-retry-on-404.

Commits: [da82b6c](https://github.com/markeetox/LUPITA/commit/da82b6cf8e909665e13cf1123666b4911792b27e), [d583cd2](https://github.com/markeetox/LUPITA/commit/d583cd271b7270ce57e4741088f9002e50bd7df0). CI [46686517851](https://github.com/markeetox/LUPITA/actions/runs/46686517851) was pending at log time. Research-only change; no production data or scoring behavior changed.

## 2026-12-01 | White Grunt parent validator: per-year failure isolation

The manual run [46687823731](https://github.com/markeetox/LUPITA/actions/runs/46687823731) extracted the consolidated ERDDAP data and uploaded the audit artifact, but the parent comparison stopped at the 2014 NOAA archive download (repeated HTTP 502 responses followed by a redirect loop). Previously, that first failure aborted the remaining years.

Refactored `validate_white_grunt_parent_rvc.py` to isolate download, parse, and comparison errors per year. The validator continues through 2016 and 2021 even when 2014 fails, retains every successful year result, and writes a structured `source_errors` list. Overall status is explicitly `complete`, `partial`, or `failed`. A failed source remains unvalidated and is not interpreted as a non-detection.

Added tests for partial success (2014 fails while 2016 and 2021 continue), complete success, and total failure. Commits: `85a58f0` (implementation), `52a64ac` (tests), `52354a4` (status documentation). CI has not yet been run for this change. Next: run the existing Python CI workflow, then rerun the existing manual White Grunt audit and inspect the resulting artifact. The 1,122 consolidated zero-only SSUs remain candidate non-detections until matched to explicit target-species zero rows in parent data. No production data or scoring changed.



## 2026-12-01 | Longitude eligibility fix confirmed in published data

Manually dispatched [Pull Ocean Data run 46715081697](https://github.com/markeetox/LUPITA/actions/runs/46715081697) on `main`; workflow completed successfully and published data commit `7dcdd8f`.

Compared the prior published `fish.json` at data commit `144ced2` (942 spots, generated 2026-11-30 21:16:06 UTC) with the new export (870 spots, generated 2026-12-01 18:29:10 UTC). Audited every spot coordinate against its species' published `lat_range` and `lon_range`:

- Previous export: 52 longitude violations, 0 latitude violations, across 18 species.
- New export: **0 latitude or longitude violations**.
- Named-site spots: 254 → 199. The 52 out-of-range records account for 52 of the 55 fewer named-site spots. Three additional previously in-range Bluefish sites are absent in the new snapshot; this is a separate refresh/scoring difference.
- Grid spots: 688 → 671. This is separate from the named-site longitude eligibility change.
- Total spots: 942 → 870. Do not attribute the full 72-spot difference to the longitude fix.

All 18 affected species and the full count breakdown are recorded in [LONGITUDE_FILTER_PUBLISH_VERIFICATION_2026-12-01.md](LONGITUDE_FILTER_PUBLISH_VERIFICATION_2026-12-01.md).

The workflow's tests, catalog generation, prediction generation, publication, and health evaluation all completed. Health was **degraded** because chlorophyll was stale by 342.5 hours; there were no critical issues or recorded errors, and `prediction_refreshed` was true.

This closes the longitude-filter verification task. No biological model factors, scoring weights, thresholds, species ranges, source endpoints, or habitat rules were changed. Next: proceed with the South Florida White Grunt habitat pilot, starting with actual FWC habitat geometry inventory and independent validation evidence.

## 2026-12-01 | Named-site confidence now reflects biological evidence status

Audited all 20 profiles in `docs/NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md` against the current scoring and validation code. All 20 are temperature-only named-site pilots with one active required/gating `sst_c` factor at weight 0.35. Current statuses: 1 `sourced`, 14 `partly_sourced`, 5 `provisional`. The validator already reports partial and elevated evidence risk separately and does not equate source presence with scientific validation.

Found that `pipeline/sites.py` included factor evidence status and notes in diagnostics, but omitted evidence status from the prediction's `confidence_basis`. Added explicit qualitative basis flags: `partly_sourced_biological_evidence` and `provisional_biological_evidence`. This affects only confidence explanation; all 20 profiles were already Low confidence because they have fewer than three active model inputs. No score, weight, range, gate, required flag, environmental input, or eligibility changed.

Added regression test `test_named_site_confidence_reflects_biological_evidence_status` covering both `partly_sourced` and `provisional`, and documented the semantics in `docs/species-validator.md`. Python CI should run on the `main` push; next inspect its result and generated species audit artifact.


## 2026-12-01 | FWC GIS artifact retained and inspected (run 46734439743)

Reran the existing [Biscayne Bay GIS geometry audit](https://github.com/markeetox/LUPITA/actions/runs/46734439743) after correcting the artifact upload path. The workflow completed successfully; all 13 steps passed. Artifact [15534668994](https://github.com/markeetox/LUPITA/actions/runs/46734439743/artifacts/15534668994) downloaded successfully (about 104 MB compressed) and now contains all five FWC inventory outputs plus the Biscayne candidate outputs.

Verified FWC inventory:
- Source-map footprints: 8 polygons/multipolygons, representing 8 named source maps. Source date ranges are 2002–2013; the two Biscayne-specific footprints are Biscayne Bay FWC (2005–2008, 0.5-acre MMU) and Biscayne Bay NPS (2005–2013, 0.5-acre MMU). The remaining regional NSU footprints generally specify 1-acre MMU.
- Unified Reef Map Level 0: 11,487 valid Polygon features. Level 0 counts: Unconsolidated Sediment 3,962; Seagrass 3,680; Coral Reef and Hardbottom 2,880; Artificial 812; Not Classified 84; Dredged/Excavated 69.
- Unified Level 1 and reef-habitat detail each also contain 11,487 valid polygons. Their OBJECTID sequences and all geometry hashes match Level 0 exactly in this extraction. They are alternate classification/detail views of the same geometries, not three independent spatial datasets. Use one geometry set and retain the appropriate classification fields; never stack these counts.
- Level 1 detailed classes include 3,427 Unconsolidated Sediment, 2,516 Seagrass (Discontinuous), 1,356 Pavement, 1,164 Seagrass (Continuous), 812 Artificial, 771 Aggregate Reef, 535 Scattered Coral/Rock in Unconsolidated Sediment, 391 Individual or Aggregated Patch Reef, 362 Ridge, 84 Not Classified, and 69 Dredged/Excavated.
- Source attribution is dominated by SE Florida NSU v2015 (9,803 of 11,487 features); Biscayne Bay FWC contributes 1,256. Other source-map contributions are individually much smaller. Feature counts are not area estimates or habitat prevalence.
- Artificial reef deployment inventory: 660 valid Point features, with 257 in Miami-Dade, 128 Broward, 154 Palm Beach, and 121 Martin. These are deployment records, not verified present-day structures, reef polygons, condition surveys, or fish occupancy observations.

All FWC output geometries passed the extraction script's geometry/coordinate checks and are serialized as CRS84/EPSG:4326. URM v2.2 is the integrated release, but the contributing source footprints show that underlying mapping dates vary and many source maps are older (2002–2013). Do not treat the 2025 release date as the observation date of each polygon.

The Biscayne candidate audit remains research-only: 3 ecological subregions have literature landmark limits but no validated cross-bay boundary geometry; 14 named chart contexts and 219 tidal-flat patches are inventoried. No geometry was fabricated to fill boundary gaps. The FDEP preserve polygons remain reference overlays, not substitutes for ecological subregions.

Next: spatially join the 944 positive White Grunt SSUs against this single canonical URM geometry set, preserving source YEAR, Date_UTC, coordinates, original SEFCRI habitat labels, FWC UC labels, and source provenance. This is descriptive association only. Exclude all 1,122 zero-only candidate SSUs from absence labels until parent SSU validation succeeds. Evaluate artificial reef proximity separately and descriptively. No model factors, scores, weights, thresholds, gates, production species profiles, NOAA endpoints, or prediction outputs changed.


## 2026-12-01 | First positive White Grunt SSU overlay against FWC URM completed

Downloaded the prior White Grunt RVC extraction artifact [15517721870](https://github.com/markeetox/LUPITA/actions/runs/46703339084/artifacts/15517721870) and the FWC GIS artifact [15534668994](https://github.com/markeetox/LUPITA/actions/runs/46734439743/artifacts/15534668994). Per the extractor implementation, used the exact SSU key `PRIMARY_SAMPLE_UNIT + STATION_NR + Date_UTC + REGION`; a PSU/station-only grouping incorrectly collapses repeat survey dates and does not reproduce the 2,066 SSUs.

Positive-only point-in-polygon overlay against one canonical FWC Level 1 geometry set:
- 2,066 total SSUs; 944 positive White Grunt SSUs; 1,122 zero-only candidate SSUs excluded.
- All 944 positive SSUs have valid coordinates and each intersects exactly one FWC polygon (944 matched; zero unmatched; zero multi-polygon matches). There are 941 unique coordinate pairs across the 944 survey SSUs.
- Matched FWC classes: Aggregate Reef 393; Ridge 294; Pavement 136; Individual or Aggregated Patch Reef 73; Unconsolidated Sediment 43; Scattered Coral/Rock in Unconsolidated Sediment 5.
- Every matched polygon is attributed to `SE Florida NSU, v2015`.
- Original SEFCRI `HABITAT_TYPE` was kept distinct from FWC UC classes; the cross-tab and methods are in [WHITE_GRUNT_FWC_POSITIVE_SSU_OVERLAY_2026-12-01.md](WHITE_GRUNT_FWC_POSITIVE_SSU_OVERLAY_2026-12-01.md).

Important provenance gap: none of the eight returned source-map footprint records has the exact source label `SE Florida NSU, v2015`. This needs resolution before making claims about the mapped source's footprint, scale, or vintage. The overlay establishes spatial intersection only, not independent habitat validation or fish preference. Positive-only survey points cannot establish absence, occupancy probability, prevalence, or suitability. The 1,122 zero-only candidates remain excluded pending parent SSU validation. Artificial reef deployment points were not used as habitat polygons or occupancy evidence.

No production model factors, scores, weights, gates, thresholds, species profiles, NOAA endpoints, or predictions changed. Next: resolve source provenance and independently validate survey effort/zero SSUs before considering any presence/absence comparison or model design.


## 2026-12-01 | Named-site SST reason wording made evidence-safe

Audited the 20 named-site SST profiles. Evidence classifications on `main` are 1 sourced, 14 partly_sourced, and 5 provisional. Updated the reason templates for the 19 partly_sourced/provisional profiles so they describe the value as within the configured temperature band rather than claiming a preferred thermal range. Retained preferred-range wording for Spanish mackerel, whose species-specific NOAA/ASMFC evidence closely supports the configured range and ideal interval.

This changes display explanation text only. No ranges, ideal bands, factor weights, active/gate/required flags, sources, evidence notes, confidence, scoring, or eligibility changed. Verify the automatic Python CI run and profile validator.


## 2026-12-01 | White Grunt parent-source transfer diagnostics added

Extended the existing manual White Grunt RVC workflow with a non-blocking diagnostic step. New script `scripts/probe_white_grunt_parent_sources.py` performs HEAD and bounded 1 KiB ranged GET probes for the three official NCEI parent CSV URLs and the catalogued 2016 accession TAR package. It records status, relevant headers, final URL, elapsed time, and first-byte timing without downloading the full files. Added offline regression tests in `tests/test_white_grunt_parent_source_probe.py`.

NOAA InPort item 66424 documents the 2016 TAR URL and 127.988 MB package size: https://www.fisheries.noaa.gov/inport/item/66424/full-list. A successful response is not proof the TAR contains the needed CSV; archive contents and schema must be checked before use. The diagnostic step is continue-on-error and does not alter the validator or source URLs. All 1,122 zero-only SSUs remain provisional. Next: run the existing workflow and inspect its probe report.


## 2026-12-04 | NOAA RVC analysis-ready API migration identified

Inspected the NOAA-SEFSC maintained `jeremiaheb/rvc` package after the older RVC portal/NCEI routes could not be retrieved. Its current README documents a February 2026 server move and version 2.0.0; its current `R/api.R` sets the default server to `https://ncrmp-data-entry.fisheries.noaa.gov/rvc_analysis20/` and constructs analysis-ready sample downloads at `/samples/index.zip?year={YEAR}&region={REGION}`. It also documents stratum, benthic, and taxonomic routes. This is the first concrete alternate route supported by the maintained NOAA data-manager package, rather than a guessed endpoint.

The sample-data documentation lists `PRIMARY_SAMPLE_UNIT`, `YEAR`, `MONTH`, `DAY` (EST), `STATION_NR`, `SPECIES_CD`, `NUM`, and `REGION`. This appears structurally relevant to the existing parent validator, but exact headers and date semantics differ in presentation from its expected `Year`/`Month` fields and must be verified against downloaded payloads. The API route does not by itself establish complete SSU coverage or explicit White Grunt zero semantics.

Direct retrieval was not possible from this execution environment: local DNS failed before an HTTP request, and the web fetcher could not access the host. This is not proof the NOAA server is unavailable. No validator/source URL, workflow, production endpoint, model, score, or prediction behavior was changed. See [WHITE_GRUNT_NOAA_RVC_API_MIGRATION_2026-12-04.md](WHITE_GRUNT_NOAA_RVC_API_MIGRATION_2026-12-04.md).

Next: request approval to add a non-blocking bounded probe of the 2014/2016/2021 SEFCRI sample ZIP requests to the existing workflow. If retrieved, inspect ZIP contents, exact headers, date semantics, SSU universe, species code, and `NUM` behavior before any validator adaptation. The 1,122 zero-only candidates remain provisional.


## 2026-12-04 | Migrated NOAA RVC API diagnostic implemented

Implemented `scripts/probe_noaa_rvc_api.py` and `tests/test_probe_noaa_rvc_api.py`. The diagnostic requests the NOAA RVC package-documented 2014/2016/2021 SEFCRI sample ZIPs, enforces a 250 MiB per-archive cap and 120-second request timeout, preserves successful ZIPs as artifacts, and inventories CSV archive members, exact headers, row counts, region counts, White Grunt code row counts, and observed target `NUM` values. Each year records its own retrieval/inspection failure. The report explicitly warns that matching fields or successful downloads do not prove complete SSU universe, date equivalence, or explicit-zero semantics.

Integrated focused pytest and the diagnostic as non-blocking steps in the existing manual White Grunt RVC audit workflow. No new workflow or branch. The existing NCEI validator remains unchanged. Next: manually run **White Grunt RVC audit** with default SEFCRI and 2014–2024 inputs, keeping the legacy-archive-only toggle off; inspect `noaa-api-probe.json` and downloaded ZIPs in the artifact. A later failure in the existing NCEI validator may still make the overall job red while the API diagnostic artifact remains useful.

No production model, scoring, prediction, source-selection, or validation matching behavior changed. The 1,122 zero-only SSUs remain provisional.


## 2026-12-04 | White Grunt audit workflow failure isolated and control flow repaired

Inspected manual workflow run #17 (`47360847371`). The first step, `Extract NOAA RVC observations`, failed with `RuntimeError: No rows retrieved for requested scientific name(s). Last network/query error: HTTP Error 404` from the existing NCEI ERDDAP query. Because the step was blocking, GitHub skipped the migrated NOAA API test and probe. The independent Python tests for the new diagnostic passed in run `47360152959`.

Updated `.github/workflows/white-grunt-rvc-audit.yml` on `main` (commit `5abbb33fbe9be2b5e0f648bdadbbb1eaff3376dd`): ERDDAP extraction now has `continue-on-error: true` and a step ID; the parent validator runs only when ERDDAP extraction succeeds. The migrated API test/probe now proceed independently, and artifacts still upload. No new workflow/branch was created. No NOAA endpoint, source-selection logic, validator, SSU matching, date handling, zero semantics, model, scoring, or prediction behavior changed.

Next: rerun the existing manual workflow with SEFCRI, 2014–2024, and legacy-archive-only disabled. Inspect the migrated API report and ZIPs. ERDDAP 404 remains an unresolved legacy-source issue; successful diagnostic retrieval would not by itself establish complete SSU coverage or explicit-zero semantics. The 1,122 zero-only SSUs remain provisional.


## 2026-12-04 | Run #18 diagnosis and pytest dependency fix

Inspected workflow run `47361827167` (run #18). ERDDAP extraction failed again with HTTP 404, but the workflow correctly continued after the previous change. Parent-source diagnostic ran: 2014 and 2016 NCEI CSV probes timed out; 2021 returned a slow HTTP 302 redirect and its ranged GET timed out. This does not establish whether the archive content is valid.

The migrated NOAA API test step failed before running tests because GitHub runner Python did not have pytest installed (`/opt/hostedtoolcache/Python/3.12.16/x64/bin/python: No module named pytest`). Consequently the migrated API probe was skipped. Fixed `.github/workflows/white-grunt-rvc-audit.yml` on `main`, commit `fd04c0fa142506c7c97b1414d587b67aea6eeeb6`, by explicitly installing pytest before the test step. No scientific source, data interpretation, SSU rules, production model, scoring, or predictions changed.

Next: rerun the existing workflow and inspect the migrated API report and sample ZIPs. Keep the 1,122 zero-only SSU candidates provisional until parent completeness and explicit-zero semantics are demonstrated.


## 2026-12-04 | Non-scoring South Florida named-site layer diagnostics

Added `build_named_site_layer_diagnostics` to `pipeline/site_sampling.py` and attached its output to `latest.json` under `research_diagnostics.named_site_layer_coverage`. The inventory is scoped to the 15 South Florida inlet/cut/flat sites and reports per-buffer support for SST, SST gradient, chlorophyll, chlorophyll gradient, bathymetry, bottom slope, bottom curvature, current speed, and current convergence. Primary chlorophyll source-grid samples before SST alignment are preferred over the resampled SST-aligned field; source dataset, timestamp, configured stride, static/dynamic role, and current-source metadata are retained.

Optimized the existing sampler to crop grid axes to each site buffer before distance calculations. Added focused regression tests for equivalent sampling results, site filtering, native chlorophyll sampling, and unknown inputs. The diagnostics are research-only: they do not change `fish.json`, API v1, factor activation, scoring, confidence, eligibility, or ranking. Missing data remains unknown. NOAA source endpoints and production acquisition behavior are unchanged.

Next: verify Python CI, then inspect the next existing Pull Ocean Data run's `latest.json` artifact/publication for the new per-site coverage matrix. Use the results to decide which factors are genuinely measurable at site scale before building the first multi-factor shadow profiles.


## 2026-12-04 | NOAA RVC run #20 decision and model-development continuation

Reviewed the all-years migrated NOAA API probe. Seven of eleven years downloaded; all seven had 100% White Grunt target SSU coverage (3,064 parent SSUs; 1,478 positive; 1,586 explicit zero-only candidates; zero missing target rows, invalid keys, invalid NUM values, or unknown target NUM SSUs). Four years returned HTTP 404 from this endpoint. The 2021 migrated API/legacy ERDDAP NUM mismatch affects 94 SSUs and remains unresolved; legacy ERDDAP still returns 404 and parent archive requests still time out.

At the owner's direction, documented these source-lineage issues for later and moved on. They do not block descriptive habitat diagnostics or shadow-model design. The disputed 2021 zero-only labels remain excluded from absence calibration; no missing rows are zeros. Full detail and limits: [WHITE_GRUNT_NOAA_RVC_API_RUN_20_2026-12-04.md](WHITE_GRUNT_NOAA_RVC_API_RUN_20_2026-12-04.md).

The first site-layer diagnostic implementation passed Python CI #682: 382 passed, 0 failed, 115 warnings. Next: inspect the next existing Pull Ocean Data publication for the 15-site, nine-layer coverage inventory; use it to constrain Bonefish/Permit shadow-model inputs. No production factor, score, weight, gate, threshold, or prediction behavior changed.


## 2026-12-04 | FWC benthic habitat joined to all South Florida pilot-site diagnostics

Extended the research-only site inventory to include the existing FWC Unified Reef Map v2.2 summaries for every South Florida inlet/cut/flat pilot site, not only sites that survive the current production SST screen. The run now samples the FWC polygons once, reuses that same site-habitat mapping for both the diagnostic and production output, and records per-site mapped coverage, broad Level 0 category coverage/composition, source version/release, class field, and sampling resolution.

Unavailable FWC input remains `unknown`; a loaded map with no polygon intersection remains `unmapped` with its existing unknown-not-absent note. This is descriptive habitat context only. It does not add a factor, suitability score, threshold, weight, gate, or eligibility rule. The diagnostic remains under `latest.json` research diagnostics.

 
## 2026-12-04 | First South Florida shadow-model specification

Added [SOUTH_FLORIDA_SHADOW_MODEL_SPEC_2026-12-04.md](SOUTH_FLORIDA_SHADOW_MODEL_SPEC_2026-12-04.md). Bonefish is first, with shallow-flat foraging, channel/refuge, spawning movement, and thermal context kept separate. Permit is second, with shallow-flat foraging separated from deeper reef-tract occupancy/spawning; the current site set is explicitly insufficient for the reef dimension. White Grunt follows as separate adult reef and juvenile inshore habitat contexts.

The first shadow phase is raw, unweighted, evidence-tagged observations. It does not produce suitability scores or change production. The next acceptance gate is to inspect the first Pull Ocean Data publication generated after the all-site FWC + nine-layer diagnostics commit, then build the measured dimension matrix. Permit reef-tract sample sites must be added before that model dimension can be evaluated.

 
## 2026-12-04 | Permit shadow design upgraded to a seasonal habitat-network model

Incorporated Robichaud et al. (2026), a newer telemetry study linking Florida Keys Permit aggregation sites and nearby flats across Lower, Middle, and Upper Keys (2017–2021). It reports a spawning-season functional network that is smaller than non-spawning habitat networks, 66 direct reef-to-flat transitions by 26 fish (65 in May), and 22 unique site-flat pairs in a 14-day association analysis. The study identifies named aggregation nodes including Biscayne Reef and associated flats including Biscayne Flats.

Permit shadow design is now explicitly a seasonal, regionally structured habitat-network problem, not independent flat/reef scores. Named nodes are research candidates only; no coordinates are being inferred from figures. Receiver metadata, supplement data, or authoritative spatial geometries must ground every new site before it is added. The 4.8x seasonal contrast and May transition count are study-specific movement findings, not suitability weights or catch probabilities.


Python CI #683 passed after the FWC habitat diagnostic integration: **384 tests passed, 0 failed, 115 warnings**. Run: https://github.com/markeetox/LUPITA/actions/runs/47409311421


## 2026-12-04 | Pull Ocean Data #265 published diagnostics; site-scale grid resolution assessed

Verified [run #265](https://github.com/markeetox/LUPITA/actions/runs/47412956970) and the resulting `data/latest.json`. The run used main commit `8c1d517`, passed **384 tests**, refreshed predictions, and published the 15-site/nine-layer diagnostic inventory to the `data` branch (commit `01098e1`). FWC URM v2.2 habitat coverage is mapped for all 15 pilot sites (32.84%–99.90%); category coverage and unknown unmapped area are preserved.

Key limitation: only five sites have any within-buffer environmental grid samples, mostly one cell; ten have no cell centers in their buffers for any of the nine layers. Primary chlorophyll has no within-buffer samples at any site. Current SST/bathymetry/chlorophyll aligned spacing is much larger than the 1.5 km pilot buffers. Treat this as insufficient spatial support, not absence. One-cell percentiles are not meaningful site distributions. The pipeline is degraded but published: predictions refreshed, no critical issues, currents use altimetry fallback after HF Radar `ucsdHfrE2` HTTP 404, chlorophyll 391.9 hours old, currents 67.9 hours old.

Next: use the FWC mapped habitat summaries as descriptive local Bonefish flat-context evidence, and design a distinct distance-tagged regional-context treatment for coarse SST/current/chlorophyll grids. Keep all of this outside production scoring until independently validated. No production model behavior changed.


## 2026-12-04 | Bonefish shadow observations implemented

Added `pipeline/bonefish_shadow.py` and focused tests. The module publishes raw, unweighted Bonefish observations for the South Florida pilot sites. FWC seagrass/soft-bottom coverage is retained as broad shallow-flat context; channel/refuge remains unestablished; spawning is a life-history note; SST, primary chlorophyll and surface current are nearest-cell regional context with distance and resolution-window sensitivity. The new object is attached to `latest.json` under `research_diagnostics` only. It is explicitly not consumed by production scoring or API outputs. No site buffers were expanded, no interpolation performed, and no NOAA endpoints/settings or production model parameters changed. CI run #685 is being checked; inspect its result and then review the next existing Pull Ocean Data publication.

See [BONEFISH_SHADOW_OBSERVATIONS_2026-12-04.md](BONEFISH_SHADOW_OBSERVATIONS_2026-12-04.md).


CI follow-up: runs #685 and #686 each reported 388 passed and one failed because the synthetic Bonefish test fixture omitted `lat`/`lon`; the sampler correctly treated coordinates as invalid. Added coordinates to the fixture and a dedicated regional-context coordinate regression test (`9c95a2e0b6724881ca6a762d6599b5876787fdd9`, `cc1fb012f940811923585a41e1a0c140945198b8`). The corrected commit has not yet been confirmed by a successful CI run. Keep the milestone open until test verification and first live publication review.


## 2026-12-04 | Bonefish shadow CI green; awaiting live publication

- Corrected the test fixture's missing coordinates and added a coordinate regression test.
- Python CI #687: **389 passed**, 115 warnings. CI #688: **390 passed**, 115 warnings; all workflow steps completed. https://github.com/markeetox/LUPITA/actions/runs/47419833104
- Reviewed `pipeline/layers.py` and `pipeline/site_sampling.py`: SST and current arrays share the SST reference grid after resampling; primary chlorophyll preserves its independent source grid through `chl_raw`. Bonefish regional context samples each using the matching coordinate axes.
- Current `data/latest.json` is still the earlier 19:54 UTC publication and does not yet verify the new Bonefish object. Existing Pull Ocean Data workflow runs hourly at minute 10 UTC; verify the first post-integration publication and inspect all 15 sites before closing the milestone.
- No new workflow/branch; no NOAA endpoint, acquisition, production scoring or prediction behavior changes.

## 2026-12-07 | Bonefish live publication verified; Permit source audit completed

Scheduled Pull Ocean Data workflow #274 succeeded and published the Bonefish shadow object to data/latest.json at 2026-12-07T15:03:05Z. Verified 15/15 pilot sites, FWC habitat mapping 15/15, SST regional context 15/15, and chlorophyll regional context 15/15. SST nearest-cell distances span 0.522–3.443 km. Chlorophyll distances span 4.203–57.021 km; its source is stale by 435.1 hours. HF Radar ucsdHfrE2 returned HTTP 404 and surface transport remains unknown for all sites. Prediction refresh succeeded with no critical issues; pipeline health is degraded due to optional current failure and stale chlorophyll. This verifies publication/schema/wiring, not predictive performance or local suitability. No production output/model behavior changed.

Completed [Permit network geometry source audit](PERMIT_NETWORK_GEOMETRY_SOURCE_AUDIT_2026-12-07.md). The 2026 Robichaud et al. study supports a seasonal habitat-network architecture but its data are available on request. NOAA InPort 26461's linked site/coordinate table is not appropriate for Permit: its metadata defines species values as snapper/grouper complex. Excluded it from Permit node construction. FWC URM v2.2 is suitable only as benthic habitat context; USGS/NOAA lidar products are candidates for depth-support review after tile/metadata inspection. No Permit node coordinates or edges were added.

Next: request the 2026 study's approved receiver/site metadata and inspect FWC detailed-class/source-map provenance plus actual USGS/NOAA lidar tiles. Keep offshore reef sampling units separate from the existing 15 inshore pilot sites. No production scoring, NOAA endpoint, acquisition setting, species profile, or prediction changes.

### Permit source-audit follow-up: FWC detailed habitat schema

Inspected the live FWC Unified Reef Map v2.2 ArcGIS feature-layer metadata (layer 16). It is a polygon layer with JSON/GeoJSON query support and retains Source, Zone, GeoForm, GeoformDetail, GeoformDetail2, BioCover, and ClassLv0–ClassLv4 fields. Level 1 includes reef-form classes such as Aggregate Reef, Individual or Aggregated Patch Reef, Pavement, Reef Rubble, Scattered Coral/Rock, and Ridge. Detailed classes vary by map provider, so any later extraction must preserve the source lineage and detailed class fields. This strengthens FWC's value as a habitat sampling frame but does not make those polygons Permit spawning sites. No features or coordinates have yet been extracted or admitted. Details added to the Permit source audit.

## 2026-12-07 | Permit FWC reef habitat inventory and USGS lidar audit tooling

Added a research-only FWC URM v2.2 inventory script for source-map footprints (layer 0), reef zones (layer 1), unified Level 1 polygons (layer 7), and the overlapping reef-habitat detail view (layer 13). The query envelope matches the USGS FRT lidar release extent: west -81.958437, south 24.442791, east -80.086515, north 25.799164. The primary Level 1 output retains source identity and ClassLv0–ClassLv4. It validates polygon ring closure and WGS84 coordinate bounds and reports source/class counts. The overlapping reef detail is kept separate and cannot be added to Level 1 totals. Tests: Python CI #47865782560 passed after FWC test addition.

Added a read-only USGS FRT lidar metadata/archive-header audit. It fetches the official metadata page and checks HEAD response headers for the lidar, processed TIN, and habitat archives without downloading them. The source metadata describes lidar acquisitions from July 21, 2016–February 20, 2017 and November 20, 2018–March 23, 2019; the mapped analysis covers 939.4 km2. Source processing describes 1 m binning, NAD83 UTM Zone 17N input transformed to NAD83 NSRS2011, and NAVD88/GEOID12B vertical reference. These are historical measurements and partial FRT coverage, not current-condition bathymetry. Lidar parser tests are running in Python CI #47865986845 at this log update.

Both scripts were added to the existing manual Biscayne Bay GIS geometry audit workflow and its artifact upload. The live FWC extraction and archive-header audit are pending manual workflow execution; no feature geometry or raster values have yet been admitted. No Permit aggregation nodes/edges or production model changes.

**CI follow-up:** Initial lidar metadata parser run #692 failed one test because the horizontal-datum regex captured the following label as part of the datum. Tightened both datum patterns to capture the actual token. Corrected Python CI #693 passed: **400 passed, 115 warnings**, with JavaScript syntax checks, species profile audit, and artifact upload successful. https://github.com/markeetox/LUPITA/actions/runs/47866395666
## 2026-12-08 | Added bounded USGS ZIP central-directory inventory

Created `scripts/inventory_usgs_frt_zip_members.py` and added it to the existing manual `Biscayne Bay GIS geometry audit` workflow. It inventories the HabitatClips, LidarFiles, and ProcessedTINs ZIP central directories through explicit HTTP Range requests. It validates HEAD/Accept-Ranges, requires HTTP 206 and an exact Content-Range for every read, and reports filenames, sizes, compression, CRC32, and local-header offsets. It downloads no member payloads and extracts nothing.

Default guardrails: 64 MiB maximum per range and 128 MiB cumulative transfer per archive. Archive-specific failures are captured in the JSON report; they do not fail the broader GIS audit. The workflow timeout is now 35 minutes and the ZIP inventory folder is included in the existing review artifact.

Commits: script `86bdfd52a9693c6c1e6b8bc2cfec73bccf9a861f`; focused tests `c5a55504d85210713d4a3a07387af0d1005e821a`; workflow `0d0b3862fe347f228fccd3aa34ebbc38c00de93d`; test wiring `0292c5da94f08daf0c70188efad194a55cac1e43`.

Added four focused tests covering central-directory-only reads, exact Content-Range validation, and both transfer limits. The workflow has not yet been dispatched, so those tests have not yet run in Actions and no ZIP member list or raster tile has been verified. Next: run the existing manual GIS audit, inspect the central-directory inventory, select candidate tile members by geographic coverage, then inspect raster metadata before any depth extraction. No production model or prediction behavior changed.



## 2026-12-08 | Consolidated all development work onto main

- Audited all 26 non-main/non-data branch refs. Every file path in every historical branch tree was present in the current `main` tree; key code/research modules were checked against the current maintained versions. No open PRs remained.
- Created `e4e4270d6862438d40c57f0df00e44296c977d27`, a tree-preserving multi-parent merge commit. It retains the existing main tree and records all 25 unique historical branch tips as parents, so old commit history remains reachable without rolling back newer files.
- Guarded cleanup workflow [#47999926906](https://github.com/markeetox/LUPITA/actions/runs/47999926906) verified ancestry, no open PRs, and no protected refs, then deleted the 26 obsolete development refs. Repository now has exactly two branches: `main` and `data`.
- Removed the temporary cleanup workflow after success in commit `fd6209bdb22d726b67bb71b6f67ea8facda48b0d`.
- From now on, all development and research work goes directly to `main`. `data` remains only as the pipeline's generated publication/export target. No new development branches.
- Python CI #47999624146 passed 404 tests; #47999628462 passed **405 tests**, 115 warnings, including the new ZIP range transport-error regression test.

### USGS ZIP inventory result

- GIS audit #47997995739 completed successfully; artifact #16141030236 reviewed.
- `HabitatClips.zip`: central directory read successfully; 43 members; 4,677 bytes transferred in three range requests.
- `2016_2019_LidarFiles.zip`: inventory failed with BadZipFile before any range bytes were counted.
- `2016_2019_ProcessedTINs.zip`: inventory failed with BadZipFile after 22 bytes were counted.
- No member payloads downloaded or extracted. Neither large archive has a verified member list or raster header.
- Added explicit HTTP range I/O error wrapping and a regression test (commits `0442d45c40a82a15455b4b149cb5939927b4f617` and `15396ca03f9da867cc5c6144d9e1295fd6ce923c`). Re-run GIS inventory output is pending; do not claim the large archive inventory is fixed until the new error/result is inspected.


## 2026-12-08 | USGS ZIP inventory diagnosis and TIN sidecar extraction

GIS audit [#47999624399](https://github.com/markeetox/LUPITA/actions/runs/47999624399) completed successfully; artifact [16140709043](https://github.com/markeetox/LUPITA/actions/runs/47999624399/artifacts/16140709043) was downloaded and inspected.

- `HabitatClips.zip`: complete, 43 members, 4,677 transferred bytes / 3 range requests.
- `2016_2019_ProcessedTINs.zip`: complete, 67 members, 7,876 transferred bytes / 4 range requests. Five block folders contain small `metadata.xml` and `prj.adf` sidecars plus large TIN structures.
- `2016_2019_LidarFiles.zip`: still incomplete. Improved error reporting identifies a timeout on the final 22-byte range request at byte offsets 3,454,578,614–3,454,578,635. This is a transport failure, not proof of archive corruption.

No member payloads were downloaded during central-directory inventory. The earlier claim that both large archives failed is superseded: ProcessedTIN is now inventoried successfully; only LidarFiles remains unresolved.

Added `scripts/extract_usgs_frt_tin_sidecars.py`, restricted to the ten small per-block `metadata.xml` and `prj.adf` files. Guardrails: exact path allowlist, 64 KiB per member, 2 MiB cumulative transfer. Added `tests/test_usgs_tin_sidecars.py` and wired the diagnostic into the existing GIS audit. Commits: script `1b9fc9ce`, tests `46c4a285`, workflow `18e92d57`. Documentation report: [USGS_FRT_ZIP_INVENTORY_FOLLOWUP_2026-12-08.md](USGS_FRT_ZIP_INVENTORY_FOLLOWUP_2026-12-08.md).

Python CI #700 and GIS audit #148 were still pending at this log update. Do not treat sidecar metadata as inspected until the workflow artifact is available and reviewed. No large TIN/elevation members, raster values, or depth surfaces have been admitted. No Permit aggregation nodes/edges or production model changes.


**Verification update:** Python CI [#48000975479](https://github.com/markeetox/LUPITA/actions/runs/48000975479) passed **408 tests**, 115 warnings. JavaScript syntax check passed. Species audit inspected 130 profiles: 130 structurally valid, zero model compatibility issues, and 130 still needing research/model rebuilding. The sidecar extraction's live execution remains pending GIS audit #148.


**Superseding inventory result:** GIS audit [#47999628547](https://github.com/markeetox/LUPITA/actions/runs/47999628547), artifact [16141034105](https://github.com/markeetox/LUPITA/actions/runs/47999628547/artifacts/16141034105), confirms all three USGS ZIP inventories complete: HabitatClips 43 members / 4,677 bytes / 3 ranges; LidarFiles 60 / 5,390 bytes / 3 ranges; ProcessedTIN 67 / 7,876 bytes / 4 ranges. The earlier LidarFiles timeout was transient. LidarFiles includes 2016 and 2019 GeoTIFF members (2,871,219,393 and 2,824,722,299 uncompressed bytes) and small sidecars. Central-directory inspection downloaded no member contents. Sidecar extraction run #48001011482 remains in progress.


Added `scripts/extract_usgs_frt_lidar_sidecars.py` and `tests/test_usgs_lidar_sidecars.py`. It is restricted to six exact LidarFiles sidecars (two .tfw, two .aux.xml, two .tif.xml), 64 KiB per member, and 1 MiB total. The workflow now includes this extractor after the bounded ZIP inventory. Python CI #702 is running and GIS audit #149 is queued; do not treat live extraction as complete until the run artifact is inspected.


**Correction / follow-up:** GIS audit #149 [reported success](https://github.com/markeetox/LUPITA/actions/runs/48001834068), but its logs show both sidecar extractor commands failed with `ModuleNotFoundError: No module named 'scripts'`. The steps were configured with `continue-on-error: true`, so the overall green result was misleading; the uploaded artifact has no TIN/lidar sidecar output. Fixed direct-execution imports in `658d376` and `14e2bd8`; made ZIP inventory and both sidecar extraction steps blocking in `7044b02`. Corrective GIS audit [#152](https://github.com/markeetox/LUPITA/actions/runs/48003436517) is pending. No sidecar metadata has yet been accepted or elevation/TIN payload downloaded.


**2026-12-08 GIS audit #157:** bounded Deflate64 extraction succeeded for all six LidarFiles sidecars, with CRC32 verified (13,855 bytes / 21 range requests). Metadata reports 1 m grids, NAD83(2011)/UTM 17N, 32-bit float single-band TIFFs, and common coverage extent. 2019 file metadata identifies NAVD88 (VCS 5703); 2016 XML identifies vertical datum unknown, conflicting with the USGS dataset-level process record that says both epochs retained NAVD88/GEOID12B. This discrepancy is explicitly unresolved. No TIFF/overview payload was downloaded or used. Candidate build and validation passed, but push-triggered run skipped manual-dispatch/PR-only persistence. See the detailed USGS archive report.

**Workflow queue note:** runs #154–#156 were cancelled while pending as newer pushes replaced the single pending run in the shared concurrency group. They were not extraction failures. Retain serialization to prevent duplicate large audits and batch related commits.


## 2026-12-08 | GIS audit #163 reviewed

The bounded GeoTIFF header inspector is now wired into and verified by the existing GIS audit workflow. Run [#163](https://github.com/markeetox/LUPITA/actions/runs/48055365157) passed, including extraction/candidate tests, FWC geometry audits, ZIP inventory, TIN/lidar sidecars, the actual GeoTIFF header inspection, candidate validation, and artifact upload. The push-triggered candidate persistence step was skipped; no new candidate-data commit resulted.

Artifact [16164034872](https://github.com/markeetox/LUPITA/actions/runs/48055365157/artifacts/16164034872) confirms both TIFFs are little-endian BigTIFF, but their first IFDs lie at about 99% of the uncompressed members and outside the bounded 4 MiB prefix. Inspection is header-only; no IFD tags or raster samples were read, and no full stream/CRC was verified. All five ProcessedTIN metadata/projection sidecars were extracted and CRC-verified; their projection sidecars specify NAD83(2011) / UTM Zone 17N, with March 2021 CreateTin lineage. This does not validate the large TIN elevation data or its vertical reference/accuracy.

Next: investigate HabitatClips and a bounded, documented route to inspect ProcessedTIN structure metadata. Do not decompress multi-gigabyte TIFFs to reach end-positioned IFDs. Keep historical elevation research-only and out of production model inputs. No production scoring, source, prediction, or export changes.


## 2026-12-08 | HabitatClips extraction added; source lineage clarified

Added `scripts/extract_usgs_frt_habitat_clips.py` with an exact 43-member allowlist, bounded HTTP Range transfer, per-member and total decompressed-size limits, ZIP CRC verification, shapefile header/extent inspection, DBF schema inspection, and retained source metadata. Added focused tests and wired extraction into the existing GIS audit workflow. Python CI #718 passed: 420 tests, 0 failures, 115 warnings. GIS audit #169 is running; artifact inspection remains pending.

Official USGS metadata says HabitatClips is the FWC Unified Reef Map v2.0 clipped to the 2016/2019 DEM intersection footprint, with extra unclassified polygons for DEM coverage outside the map. Treat it as a historical analysis mask, not a current independent habitat map. ProcessedTIN lineage references `Diff_m Mass_Points`; treat it as likely elevation-change TIN, not absolute bathymetry, pending data-structure validation.

Next: inspect #169 artifact for block shapefile extents, attribute schemas, and metadata; then compare its historical v2.0 coverage with the FWC v2.2 habitat inventory without conflating classes or treating unclassified coverage as absence. No production inputs or model behavior changed.


## 2026-12-08 | GIS audit #169: HabitatClips extraction verified

GIS audit #169 completed successfully. Artifact `16167455643` confirms all 43 allowlisted HabitatClips members extracted and CRC-verified. Five polygon shapefiles are NAD83(2011) / UTM zone 17N. Their DBFs contain 73 class-dissolved multipart features, not 73 habitat patches; the files contain 31,871 geometry parts and 2,663,207 vertices. Processing metadata documents merge, clip and dissolve by `ClassLv2` into five analysis blocks.

Source lineage is FWC-FWRI Unified Florida Reef Tract Map v2.0 Class Level 2 plus a USGS footprint-derived `Unclassified` category, clipped to the 2016/2019 lidar footprint intersection. `Unclassified` means outside v2.0 map coverage and is distinct from `Not Classified`. This historical derivative is not a current habitat survey or fish-use evidence. No v2.2 overlay has yet been performed. Candidate persistence was skipped; no data outputs committed. Production behavior unchanged.


## 2026-12-08 | USGS HabitatClips v2.0 lineage vs FWC v2.2 baseline

Added `scripts/compare_usgs_fwc_habitat_versions.py`, focused tests, and GIS workflow integration. The first GIS audit attempt failed at test collection because GeoPandas was not installed; the workflow dependency step was corrected. The test stage then passed in GIS audit #171; the full workflow [#48090330689](https://github.com/markeetox/LUPITA/actions/runs/48090330689) was still running when this entry was written.

Independent artifact-based reproduction: 73 historical records (51 valid / 22 invalid); FWC v2.2 has 37,673 features (96 invalid overall); 27,512 FWC features intersect the union of five USGS block extents (89 invalid / 27,423 valid). Valid geometries yielded 14,585 positive-area feature-pair intersections and 290.1304 km² summed pairwise intersection area. This is not dissolved unique coverage. Corrects the earlier preliminary 19,706-pair figure, which was not reproduced.

Seagrass Continuous is the largest mismatch: 98.1017 km² valid historical area vs 13.3966 km² pairwise intersection. Unclassified has no positive-area overlap with v2.2 classes and must remain distinct from Not Classified; neither label is biological absence. No invalid geometry was repaired and no classes were normalized. The report records class areas, label differences, limits, and follow-up gates at `docs/USGS_FWC_HABITAT_VERSION_COMPARISON_2026-12-08.md`.

Next: inspect the full #171 comparison artifact; then implement bounded repair-sensitivity and dissolved unique-area accounting as separate diagnostics. No production model, scores, thresholds, NOAA settings, predictions, or exports changed.


## 2026-12-08 | GIS audit #171 completed

GIS audit [#171](https://github.com/markeetox/LUPITA/actions/runs/48090330689) completed successfully on commit `d2c0c0abbecf0d29e144217b1cabf0607d6fc1b3`. All workflow steps passed, including the research-only USGS v2.0-lineage vs FWC v2.2 comparison, GeoTIFF bounded header inspection, candidate validation, and artifact upload. Artifact `16182790224` was downloaded and the comparison JSON inspected.

The workflow independently reproduced 14,585 positive-area feature-pair intersections and 290.130374 km² summed pairwise intersection area (not dissolved unique coverage). It confirmed 73 historical USGS class-dissolved records (51 valid, 22 invalid), 37,673 FWC v2.2 features (96 invalid overall), 27,512 FWC features in the union of five USGS block extents (89 invalid, 27,423 valid candidates). CRS transform to EPSG:6346 was applied. All invalid geometries were excluded without repair.

Important precision correction: Unclassified did have 35 extremely small positive-area sliver intersections totaling approximately 3.62e-6 km², not literal zero. This is negligible at the report scale and does not change the interpretation that it is a footprint-derived outside-source category, not biological absence. It remains distinct from Not Classified.

The Seagrass Continuous discrepancy remains: 98.101728 km² valid historical area vs 13.396638 km² pairwise intersection area (13.66% of historical area). This is a mapping/version discrepancy requiring investigation, not proof of ecological change. No production model or data was changed. Next gates remain bounded geometry-repair sensitivity, dissolved unique-area accounting, and source-definition review.

## 2026-12-08 | Geometry repair sensitivity implementation

Implemented bounded research-only geometry repair sensitivity in `scripts/compare_usgs_fwc_habitat_versions.py`. Uses Shapely `make_valid` on copies only; preserves original validity reason/type and reports repaired type, validity, emptiness, area change and percent change. Caps invalid features at 256 per source. Recomputes pairwise overlay with successful repairs and reports pair/area deltas against the valid-only baseline. This is not a unique-area result and repaired geometry is not persisted.

Added a bow-tie regression test verifying repair area change and sensitivity overlay while preserving the original baseline. Added GeoPandas to research dependencies and added dependency-file path trigger to Python CI. Python CI #48096558113 passed: 423 passed, 0 failed, 115 warnings. Full GIS audit #48096431215 is queued behind an earlier audit; no full-artifact sensitivity figures claimed yet.

## 2026-12-08 | Dissolved unique-area accounting implementation

Implemented a separate unique-area diagnostic: dissolve valid historical and FWC geometries by original class; calculate global source unions and one global dissolved common-overlap area; emit per-class unique coverage and dissolved class-pair intersections with non-additivity warnings. FWC valid candidates are clipped to the union of the five USGS block bounding boxes before dissolution. This broad envelope is not an exact lidar footprint polygon.

Invalid geometries remain excluded from this unique-area calculation; repair sensitivity stays separate. Added overlapping-polygon regression coverage: 2 × 10,000 m² polygons overlapping by 5,000 m² must dissolve to 15,000 m², while pairwise overlay remains larger. Python CI #48098593055 and GIS audit #48098592742 are pending. No actual GIS source measurements yet.

## 2026-12-08 | FWC class-definition review

Reviewed official FWC Mapping Guide (2016), URM v2.0 User Guide, and v2.2 metadata. Confirmed the comparison field `ClassLv2` is Unified Classification Level 2. FWC metadata cautions that cross-time map comparisons may be affected by mapping conventions, data collection, and processing differences; URM is not survey data. Mapping Guide documents scale/MMU sensitivity for seagrass and patch reefs and inconsistent hardbottom class assignment.

Added a conservative four-pair label crosswalk to the habitat comparison report: Dredged Excavated ↔ Dredged/Excavated; Seagrass Continuous ↔ Seagrass (Continuous); Seagrass Discontinuous ↔ Seagrass (Discontinuous); Scattered Coral or Rock in Unconsolidated Sediment ↔ Scattered Coral/Rock in Unconsolidated Sediment. Other non-identical classes remain unmapped without direct definition support. `Unclassified` and `Not Classified` remain separate.

## 2026-12-08 | Actual geometry-repair sensitivity results

GIS audit #48096391177 / artifact 16184583910 completed successfully. Valid-only baseline: 14,585 positive-area pairs, 290.130374 km² pairwise area. Shapely `make_valid` succeeded on all 22 historical invalid records and 89 FWC invalid candidates; all became valid/non-empty, zero failures. All invalidity reasons were ring self-intersections. Historical MultiPolygons remained MultiPolygons; FWC Polygons remained Polygons.

Individual area deltas were negligible floating-point differences (historical net +1.3977e-12 km²; FWC net -1.1317e-11 km²). Repaired-inclusive overlay: 35,033 positive-area pairs, 940.117157 km² pairwise area, +649.986783 km² versus valid-only baseline. This is caused by including formerly excluded invalid features, not area growth from repair. Pairwise sums can double-count and are not unique habitat area. See report.

Unique-area calculation has passed an earlier 424-test run; latest attribution refinement and full current GIS audit remain pending.

Latest Python CI #48100236714 passed: 424 tests, 0 failures, 115 warnings. This includes the explicit geometry-repair attribution note and unique-area overlap regression. GIS audit #48100236776 remains queued behind the older full GIS audit.

## 2026-12-08 | Unique-area index-alignment correction

Local validation found that the first clipped-geometry assignment aligned a default GeoSeries index to non-contiguous source indexes, misassigning/dropping FWC geometries. The preliminary 150.88 km² overlap is invalid and superseded. Fixed by preserving `fwc_valid.index` and added a regression with FWC indexes [7, 19].

Corrected local calculation on GIS #48096391177 inputs: historical unique area 377.410355 km²; FWC unique area within block-bbox union 2,658.825290 km²; global unique overlap 290.130364 km² vs pairwise sum 290.130374 km². Difference is only 0.000009897 km² (~9.9 m²; 0.0000034%). Pairwise result is effectively unique at global scale. FWC denominator is the broad block-bbox envelope, not exact lidar footprint. Seagrass Continuous remains 13.396638 km² / 98.101728 km² (13.6559%).

Corrected implementation and non-contiguous-index test committed; latest full GIS artifact run is queued for independent verification.

Python CI #48101861783 passed 424 tests, 0 failures, 115 warnings on the corrected index-preserving unique-area calculation.


## 2026-12-08 | Corrected GIS unique-area run verified

[Biscayne Bay GIS audit #48101861767](https://github.com/markeetox/LUPITA/actions/runs/48101861767) completed successfully on corrected commit `955b521ac505cd364aff07c4ac3a9a57897b6d82`. Inspected artifact **16187249701** and its workflow-produced comparison JSON.

Verified: historical unique area **377.410355 km²**; FWC valid unique area within the broad five-block bounding-box envelope **2,658.825290 km²**; global dissolved common overlap **290.130364 km²**; pairwise overlay sum **290.130374 km²** (difference approximately **9.9 m²**); **14,585** positive-area pairs. The pairwise sum is effectively equal to the dissolved global overlap for these inputs.

Historical Seagrass Continuous remains **98.101728 km²**, with **13.396638 km² (13.6559%)** overlapping valid FWC v2.2 geometry. Treat this as a source/map-version coverage discrepancy, not ecological change. FWC area is clipped to a broad bounding-box envelope, not exact lidar footprint. Invalid geometries remain excluded from unique-area baseline; repair sensitivity remains separate. No production or prediction behavior changed.


## 2026-12-08 | Seagrass Continuous source-lineage correction

Traced the historical USGS Seagrass Continuous class (one valid Block03 multipart record, **98.101727708 km²**) to the FWC Florida Keys NOAA source-map footprint. That footprint's recorded source date range is **2006–2011**, its MMU is **1 acre**, and it intersects 100% of the historical class geometry.

The earlier valid-only overlap of **13.396618 km² (13.6559%)** was incomplete for interpretation because invalid FWC source geometries were excluded. Identified FWC v2.2 OBJECTID **27246**, source Keys NOAA, class Seagrass (Continuous), Level 4 Sand, Seagrass (Continuous), with a ring self-intersection. Temporary make_valid changes its 432.449910108 km² area only at floating-point precision. Its repaired diagnostic copy overlaps **84.705094 km²** of the historical class. Valid + repaired diagnostic FWC geometry yields **98.101712 km²** unique overlap, approximately **99.9999845%** of the historical class (about 15.2 m² short).

The 13.6559% figure remains the valid-only baseline statistic, not a measure of total mapped overlap after repair sensitivity. The source footprint is 2006–2011 lineage, not a new 2025 survey. Preserve Keys NOAA and Florida Keys NOAA as separate original labels; their spatial correspondence is documented, not normalized.

Added a repeatable seagrass_source_lineage JSON section and passed source-footprint input through the existing GIS workflow. Added regression coverage. Python CI #733 passed **425 tests, 0 failures, 115 warnings**. Full GIS audit #48112068145 (run #183) completed successfully and its artifact verified the new source-lineage JSON. The diagnostic reports 2,578 continuous-seagrass candidates (2,551 valid, 27 invalid); 635 `Keys NOAA` candidates (629 valid, 6 invalid); 14 valid intersecting features (13.396618148 km²); and invalid OBJECTID 27246 (84.705094341 km² after diagnostic repair). Combined unique overlap is 98.101712489 km² (99.9999845% of the historical class), while the Florida Keys NOAA source footprint covers 100% of the historical geometry. All GIS workflow steps passed. No production data or model behavior changed.


## 2026-12-08 historical invalid-record lineage diagnostic

Added `historical_invalid_lineage` to the research-only USGS HabitatClips v2.0 vs FWC URM v2.2 comparison output. For each of the 22 invalid historical USGS records, the diagnostic applies `shapely.make_valid` to a temporary copy and records its source row index, USGS block, original class, validity reason, original/repaired geometry types, validity, area delta, FWC feature-intersection count, dissolved overlap by original FWC v2.2 class, and any intersecting FWC source-map footprints.

FWC v2.2 candidate geometries are included when valid or when a temporary repair succeeds. Within each FWC class, overlaps are dissolved before measuring area; valid FWC overlap and repaired-invalid FWC overlap are reported separately. Different FWC classes may overlap, so their areas are not additive. Each historical record is also an independent diagnostic; per-record overlap totals must not be summed as global unique coverage where historical records overlap.

A regression test covers an invalid historical polygon that, after diagnostic repair, intersects both a valid FWC feature and an invalid FWC feature repaired in a separate diagnostic copy, plus a source-map footprint. Python CI run #735 (run ID 48122882236) passed **426 tests, 0 failures**. The full GIS audit #185 (run ID 48122882376) is pending; no full-source numerical findings are claimed until its artifact is inspected.

This output is lineage and comparison diagnostics only. It does not alter source geometries, class labels, production habitat, Permit network evidence, species profiles, scoring, predictions, or data exports.


## 2026-12-08 | Verify invalid historical geometry lineage (GIS audit #185)

- Full GIS audit #185 completed successfully; inspected artifact 16197772040 and confirmed 22/22 invalid historical USGS records repaired to valid, non-empty diagnostic MultiPolygons.
- All 22 original invalidity reasons were Ring Self-intersection. Maximum absolute area change after repair was 8.94e-13 km²; repair itself did not materially change polygon area.
- Every repaired historical record intersects FWC v2.2 candidates and has near-complete same-class overlap at displayed precision.
- Repaired-invalid FWC candidates materially affect some historical overlays, especially Seagrass (Continuous), Unconsolidated Sediment, and Seagrass (Discontinuous). Per-record overlap sums are not global unique coverage and must not be added across records.
- Python CI #735: 426 passed, 0 failed. No production/source geometry/model/prediction changes.


## 2026-12-08 | Source-date and mapping-method lineage review

- Reviewed all 22 invalid historical records against FWC v2.2 source-map footprints. Footprint intersections are non-exclusive: Florida Keys NOAA 21 records; Biscayne Bay NPS 8; Biscayne/Miami-Dade NSU 5; Marquesas FWC 5; Broward-Miami NSU 3; Hawk Channel FWC 1.
- Preserved footprint Date_Range and MinMapUnit as broad provenance metadata, not exact per-feature acquisition dates.
- Reviewed source-specific mapping metadata: NOAA IKONOS/aerial interpretation and field validation; NPS inshore/offshore map merge; NSU composite with varied source imagery/MMUs; Marquesas IKONOS plus drop-video/snorkel/SCUBA field calibration; Hawk Channel side-scan sonar/WorldView-2/lidar, with accuracy not assessed.
- FWC Mapping Guide documents MMU/scale and classification inconsistencies; URM v2.0 integration includes crosswalk and seam/geometry/class edits. No ecological-change inference or production changes.


## 2026-12-08 | Verify source/class lineage diagnostic (GIS audit #187)

- GIS audit #187 completed successfully on commit `3fcf89f2408a2e2f71af9217f6270f8dec6f0e97`; artifact **16206148006** inspected.
- Verified all 22 historical invalid-record entries include FWC v2.2 overlap groups by exact source and class, with valid and repaired-invalid geometry contributions reported separately.
- Largest summed per-record source/class overlaps: Keys NOAA / Unconsolidated Sediment 155.969924 km²; Keys NOAA / Seagrass (Continuous) 145.524600 km²; Keys NOAA / Seagrass (Discontinuous) 70.237146 km²; Biscayne East NPS / Seagrass (Continuous) 46.044126 km²; SE Florida NSU, v2015 / Unconsolidated Sediment 32.977351 km². These sums are explicitly non-additive and are not global unique area.
- Verified bounded TIFF inspection completed but still reports `header_only_ifd_beyond_prefix` for both BigTIFF files; first IFDs are beyond the 4 MiB decompression prefix. No TIFF tags, raster samples, full stream, or whole-member CRC were read.
- GIS audit #186 failed on a transient HTTP Range timeout during TIFF inspection and subsequent artifact-finalization HTML/non-JSON responses; #187 reran successfully. No geometry-comparison failure.
- No source geometry, production habitat, Permit network, species profile, scoring, prediction, or NOAA acquisition settings changed.

## 2026-12-08 | FWC provider source-label attribution review

- Reviewed official FWC URM v2.2 Layer 7 schema and dataset metadata against exact source labels from GIS audit #187.
- Confirmed Layer 7 carries FIRST_Source and FIRST_ClassLv2; features are dissolved/aggregated by Source, PercentBioCover, ClassLv3 and ClassLv4. These are integrated source-labelled features, not guaranteed untouched source-provider polygons.
- SE Florida NSU, v2015 has a strong metadata title/year correspondence to the Southeast Florida Benthic Habitat Update 2015 composite (2013 imagery, 2008 lidar, 2009 NOAA bathymetry, plus prior mapping).
- Biscayne East NPS and Biscayne East NSU remain unresolved exact aliases: FWC lists multiple related Biscayne/NPS/NSU source records but does not explicitly map these attribute strings one-to-one.
- Unified Patch Reef Map v1.3 is not equated with Unified Florida Patch Reef Map_V14 2016 or the overall URM v1.3 release without a direct crosswalk.
- Keys NOAA and Florida Keys NOAA remain verbatim distinct labels.
- Next: seek an authoritative crosswalk or original source geodatabase/project metadata for the unresolved exact labels. No source or production data/model behavior changed.

## 2026-12-08 | Add BNP detailed source component to FWC inventory

- Added FWC MapServer Layer 3 (BNP Detailed Reef Map Level 1) to the existing research-only FWC inventory.
- Retain its Source field and unified class hierarchy; source service metadata describes a 2009 PhotoScience inshore map merged with 2008 Avineon offshore mapping refined in 2011, 10 m geometry simplification, and dissolve by Source/PercentBioCover/ClassLv3/ClassLv4.
- Explicitly treat Layer 3 as an overlapping component view; do not add its counts or area to unified Level 1 totals.
- Added regression coverage and wired the test/script into the existing GIS workflow.
- Python CI #740 (run ID 48145607925): **427 passed, 0 failed, 115 warnings**. GIS audit #188 (run ID 48145656954) is running. Do not claim source counts or alias resolution until the artifact is inspected.
- No production habitat, Permit network, scoring, predictions, or NOAA settings changed.


## 2026-12-08 | GIS audit #188 verified BNP component source values

- GIS audit #188 succeeded (run ID 48145656954; artifact ID 16210361913; head 203adaea59dba836521a357b759cad111304fb5b).
- Layer 3 BNP Detailed Reef Map Level 1 returned 8,506 features across nine pages; 8,504 Polygon and 2 MultiPolygon; all passed geometry/ring/coordinate checks.
- All 8,506 features preserve raw Source=`Biscayne_NPS`; Layer 7 label `Biscayne East NPS` remains a related but non-identical label, not an established exact alias.
- Layer 3 overlaps the unified Level 1 map and remains a separate component diagnostic; do not add its counts/area to Layer 7 totals or interpret it as Permit occupancy evidence.
- Python CI #740: 427 passed, 0 failed, 115 warnings.
- No production habitat, Permit network, profiles, scoring, predictions, rankings, or NOAA acquisition settings changed.


## 2026-12-08 | Production SST refresh blocked by NOAA ERDDAP IP blacklist

- Inspected published `data/latest.json`, generated 2026-12-08 16:34:13 UTC: pipeline health `failed`, `prediction_refreshed=false`.
- Required MUR SST dataset `jplMURSST41` returned HTTP 403 from both configured CoastWatch and Upwell ERDDAP hosts; response explicitly reports the runner IP is on the ERDDAP request blacklist.
- Existing mirror failover is already configured and was attempted. The pipeline preserved last-known-good prediction outputs and published failure diagnostics.
- The hourly request covers 15–60°N and 138–50°W at stride 5. NOAA's blacklist notice lists frequent/identical/concurrent/invalid requests as possible triggers, but the exact trigger is unknown.
- Next: manually run the existing `Diagnose SST ERDDAP access` workflow to compare metadata, small South Florida, and production-size requests against both hosts; then seek NOAA unblocking or validate an equivalent SST source separately.
- Do not alter endpoints, request bounds/cadence, or required-SST health behavior without approval. Copernicus bottom temperature is not a direct substitute for MUR surface SST.
- Confirmed repository branches are exactly `main` and `data`; `main` remains code/config and `data` generated publication.
- No production code/config/model behavior changed in this diagnostic review.


## 2026-12-08 | Unified coastal fishing access research foundation

- Established the product architecture: one canonical species catalog across all supported environments; access sites, habitat contexts, species evidence, environmental observations and restrictions remain distinct linked entities.
- Added `data/spatial/coastal-fishing-access-sources.json` with official source candidates, known limitations, extraction status and non-inference rules.
- Added `docs/coastal-fishing-access-research-plan-2026-12.md` with South Florida scope, integration behavior, source review and acceptance gates.
- Identified official FWC Fishing Pier Finder coverage: publicly accessible fishing piers, jetties, fishing-specific bridges and fishing fingers. Underlying ArcGIS service/schema extraction remains pending.
- Identified Florida DEP Coastal Access Guide for public coastal access and amenities. Explicitly not fishing-permission evidence.
- Identified FWC Where to Saltwater Fish and regional Boating and Angling Guides as named-destination/species/seasonal discovery sources, not site-specific catch observations.
- Next: inspect official map item/service metadata; extract Miami-Dade, Broward, Palm Beach and Monroe candidate records; crosswalk existing bridge geometry; verify fishing permission with each managing authority.
- Research-only. No site coordinates, fish-presence claims, species profile changes, production scores, model weights, API output, predictions or `data` branch exports were created or changed.


## 2026-12-08 | Coastal destination candidates and DEP inlet extraction path

- Added 16 named South Florida fishing destination candidates from FWC's official regional guide: four Miami-Dade, two Broward and ten Palm Beach. They are name-only research candidates; no coordinates, access permissions or site-level species claims were inferred.
- Preserved FWC species/season and habitat guidance for Miami-Dade/Broward and Palm Beach at regional scope. The same species system remains applicable across inshore/coastal and offshore environments; regional guidance is not attached to each named destination.
- Identified and inspected the official FDEP Coastal Inlet Management service: `OpenData/COASTAL_ENV_PERM/MapServer/7`, service item `0fe5371c83184a3a84918f6d0dcb42f9`. The layer is point geometry with source fields including OBJECTID, INLET_NAME, COUNTY, MANAGED_INLET, INLET_MGMT_PLAN and IMP_APPROVED_DATE.
- Added `scripts/audit_dep_coastal_inlets.py` for bounded South Florida extraction, source metadata capture, original ID/attribute preservation, pagination, WGS84 geometry validation and explicit interpretation limits.
- Added `.github/workflows/coastal-inlet-audit.yml`: focused tests run on relevant pushes to `main`; manual dispatch performs extraction and uploads the GeoJSON/report artifact.
- Added `tests/test_dep_coastal_inlets.py` for geometry, coordinate, source-ID and evidence-scope validation.
- Updated `data/spatial/coastal-fishing-access-sources.json` with the verified FDEP endpoint and current extraction status.
- Extraction is not yet executed. No inlet record counts or downloaded features are claimed pending the manual workflow artifact.
- No production species profiles, scoring, prediction behavior, API, NOAA settings or `data` branch publication changed.


## 2026-12-08 | Florida Keys fishing structures and canonical species crosswalk expanded

Expanded the South Florida coastal research inventory after reviewing FWC's Florida Keys Boating and Angling Guide:
- Candidate inventory now contains 36 named destinations: 16 FWC regional-guide candidates across Miami-Dade, Broward and Palm Beach, plus 20 named Monroe County fishing pier/bridge entries from the Florida Keys guide.
- The 20 Keys records preserve the FWC structure names and published US-1 mile-marker/location references, plus individual FWC detail-page URLs. No coordinates have been fabricated.
- Ten individual pages have directly verified October 2010 survey dates. The remaining ten have survey-date extraction pending. All 20 require current access/condition verification because FWC warns the detail data may have changed since survey.
- Three source-index vs individual-page mile-marker discrepancies are retained verbatim for Park Channel, Spanish Harbor and Long Key Viaduct; none were silently reconciled.
- Added Florida Keys regional species-habitat descriptions from FWC, including Snook near tidal passes/mangrove fringe, Tarpon near bridges/pilings and flats, Permit in channels/flats and Florida Pompano along sandy beaches.
- Crosswalked 33 regional guidance occurrences to 18 existing canonical species profile files by exact filename. Four labels remain unlinked because no exact profile mapping is present: Black drum, Catfish, Goliath Grouper and generic Snappers. No new species profile was invented.
- The species descriptions remain regional biological context and are not attached to individual piers or fishing structures.
- Updated regression tests to verify candidate counts, survey-date provenance, source discrepancy preservation and canonical species-file links.
- No production species profile content, prediction/scoring behavior, API output, NOAA configuration or `data` branch exports changed.


## 2026-12-08 | FWC Keys map locator coordinates and historical survey audit

Reviewed all 20 individual FWC Florida Keys fishing-structure detail pages and their Map It links:
- Added 20 source map locator points from the FWC Map It link `ll` parameters to the Monroe County candidate records. They are explicitly marked `source_map_locator_only`; they are not surveyed structure footprints or exact casting positions.
- Verified per-record historical survey dates: 18 pages report October 2010; Missouri-Ohio Channel and Little Duck-Missouri Channel report April 2011.
- Preserved six FWC index-vs-detail mile-marker discrepancies: Park Channel, Niles Channel East, Pine Channel West, Spanish Harbor, Toms Harbor Cut and Long Key Viaduct.
- Current access status remains `requires_current_verification` for all 20 sites. The historical survey fields must not be displayed as current operating hours, fees, parking or accessibility.
- The South Florida candidate inventory remains 36 named destinations, with 20 Monroe records now carrying source map locator points.
- Canonical species crosswalk remains 33 regional guidance occurrences linked to 18 existing profile files; four generic/unmatched names remain unlinked.
- No source map locator was promoted to production geometry; no production model, species profile content, API output, predictions, NOAA configuration or `data` exports changed.


## 2026-12-08 | Coastal access candidate tests and full CI passed

- Focused coastal source audit workflow run #8: success, including all focused tests for candidate evidence scope, FWC map locator coordinates, survey-date provenance and canonical species profile links.
- Full Python CI run #745: success, including the complete test suite, species profile audit and artifact upload.
- Full test run: https://github.com/markeetox/LUPITA/actions/runs/48161922966
- Focused workflow: https://github.com/markeetox/LUPITA/actions/runs/48161923220
- The manual FDEP Coastal Inlet Management extraction has not yet been dispatched. No extracted DEP GeoJSON or inlet feature count is claimed.
- Current research inventory: 36 South Florida named destination candidates; 20 Monroe fishing structures have FWC Map It locator points, not surveyed footprints; 18 existing canonical species profiles are cross-linked by exact filename across 33 regional guidance occurrences.
- No production model, scores, predictions, species profile content, API/map behavior, NOAA configuration or `data` branch exports changed.


## 2026-12-09 | FWC Pier Finder service-discovery audit implemented

- Direct ArcGIS Sharing REST item-data requests could not be inspected from the current research execution surface. This is an access limitation of the inspection path, not evidence that the FWC application lacks operational layers.
- Added `scripts/audit_fwc_pier_finder.py` to query the official FWC Web AppBuilder item metadata and item data, resolve the linked web-map item, enumerate operational FeatureServer/MapServer layers and retrieve each layer's schema.
- Added `tests/test_fwc_pier_finder.py` for app item identity, Web AppBuilder web-map ID resolution, nested operational-layer discovery and URL deduplication.
- Extended the manual Coastal access source audit workflow to run the new focused tests and produce a separate `fwc-pier-finder-service-audit.json` artifact. A source-unavailable result is retained as a diagnostic artifact rather than silently treated as an empty inventory.
- The audit does not download feature records or create coordinates. It is research-only; the next gate is manual workflow dispatch and review of the resulting service URLs/schema before a South Florida query is written.
- No DEP data, production model, species profile, prediction, NOAA configuration or `data` branch export changed.


## 2026-12-09 | FWC service-discovery tests passed

- Push-triggered Coastal access source audit [run #48318543526](https://github.com/markeetox/LUPITA/actions/runs/48318543526) completed successfully on commit `9529db1354847ce05f55fb10fbce79da481d0872`.
- Focused test results: DEP inlet 15 passed; DEP beach access 14 passed; FWC Pier Finder service discovery 7 passed.
- Because this was a push-triggered run, all manual extraction steps were correctly skipped. No FWC metadata or feature records were downloaded in this run.
- Next action is a manual dispatch of the workflow to produce and inspect the FWC app/web-map/service-schema artifact.


## 2026-12-09 | FWC Pier Finder service resolved; South Florida extraction prepared

- Manual workflow [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904) completed successfully. The artifact resolved the FWC app item to web map `8460570c0aa04dfb85e31499e2fd0626` and a single point FeatureServer layer, `Fishing_Piers_Jetties_and_Bridges_Public/FeatureServer/0`.
- Service item ID: `6158f62bd4fc411f82e5d9dc58ad9238`; layer name `Piers_Jetties_Bridges`; source description `Piers_Jetties_Bridges_01032020`; maximum record count 2,000.
- Retrieved schema includes 47 source fields, including FID, Name, Address, City, County, LonDD, LatDD, Pier_Jetty, Water_Body, Manage_Are, Managing_E, Hours, Days, Pier_Condi, Handicap_A, License_Pr, Park_Entra, Pier_Entra, Feature_Ve and Date_Visit. Original field names will be preserved.
- Added bounded extractor `scripts/extract_fwc_pier_finder_south_florida.py`. It first discovers actual County values, selects only the configured South Florida target counties, queries those records with original attributes and geometry, and emits research-only GeoJSON plus summary counts. Empty county selection fails closed.
- Added `tests/test_fwc_pier_finder_extraction.py` and workflow integration. The extraction itself has not yet run; no feature count or county count is claimed.
- The source layer description and app/web-map modified timestamps indicate historical source content; current update cadence and freshness remain unverified. Verify managing entity details before relying on hours, condition, fees, accessibility or permissions.
- No records have been committed to production inputs or `data`; no predictions, scores, species profiles or NOAA configuration changed.


## 2026-12-09 | FWC service confirmed and extraction tests green

- Reviewed artifact from manual workflow [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904). It resolved one official FWC point layer, the linked web map and 47 source fields. No records were extracted in that run.
- Added the bounded South Florida extractor and workflow integration. The push-triggered Coastal access workflow [#48319680823](https://github.com/markeetox/LUPITA/actions/runs/48319680823) passed, including the focused extraction tests; its manual extraction steps were skipped as designed.
- Full Python CI [#754](https://github.com/markeetox/LUPITA/actions/runs/48319664634) passed: 468 tests, 0 failures.
- Hardened pagination so a full 2,000-record page always triggers a follow-up query, even if the service omits its transfer-limit flag. This final one-line hardening commit is after CI #754 and will be exercised by the next manual workflow run.
- Next: manually dispatch the updated workflow on `main`. It will query only discovered source County values matching the South Florida target counties and upload the GeoJSON plus summary artifact. No feature count is claimed until that run completes.


## 2026-12-09 | FWC South Florida extraction reviewed; GeoJSON correction required

Manual Coastal access audit [#48322885849](https://github.com/markeetox/LUPITA/actions/runs/48322885849) completed successfully on `main` at `2afd8674b5e8d7a3495dbdcd4d0eeecfa857b936`. All focused tests and all extraction steps passed. The artifact contains 133 FWC South Florida records across Broward (19), Collier (6), Lee (23), Martin (12), Miami-Dade (10), Monroe (21), Palm Beach (28, including one source value spelled `Palm beach`) and St. Lucie (14). Structure types: 106 fishing piers, 16 fishing bridges, 10 fishing jetties and 1 fishing fingers record.

Artifact review found 133 unique FID values and 133 populated names. However, the extractor serialized ArcGIS point geometry objects (`x`/`y`) directly into GeoJSON instead of converting them to GeoJSON Point coordinates (`[longitude, latitude]`). The artifact is therefore not valid GeoJSON for spatial consumers and must not be used in mapping or spatial overlays. Source coordinates and attributes are preserved in the artifact; no spatial interpretation was made from the invalid geometry. Amenity fields are sparse (for example, Pier_Condi populated on only 10/133 records); blanks remain unknown. Source status says `Open`, but source freshness and current permissions are not verified.

Corrected `scripts/extract_fwc_pier_finder_south_florida.py` to convert and validate every ArcGIS point as WGS84 GeoJSON, fail closed on missing/invalid geometry or missing/duplicate source IDs, and report geometry validation. Added focused tests for conversion and invalid coordinate rejection. The corrected extractor has been committed; a fresh manual workflow run is required to regenerate and inspect the corrected artifact. The 133 records remain research-only and are not production inputs or `data` exports. No species profiles, model scores, predictions, NOAA settings or source configuration changed.


## 2026-12-09 | Corrected FWC extraction validated

Manual Coastal access audit [#48328657124](https://github.com/markeetox/LUPITA/actions/runs/48328657124) completed successfully on `main` at `ef3ee8e20d929ed454111680413fa6c79b3d05f8`. All 13 workflow steps passed, including the corrected FWC extraction and both DEP research extractions. Artifact `16295249026` contains 133 FWC records. All 133 features now have valid GeoJSON `Point` geometry with two finite WGS84 coordinates, and all 133 FID values are unique. County counts remain Broward 19, Collier 6, Lee 23, Martin 12, Miami-Dade 10, Monroe 21, Palm Beach 28 (27 `Palm Beach`, 1 source value `Palm beach`) and St. Lucie 14. Structure types remain 106 fishing piers, 16 fishing bridges, 10 fishing jetties and 1 fishing fingers record.

The corrected geometry is structurally valid, but a coordinate audit found three records where GeoJSON geometry coordinates differ from the separate `LonDD`/`LatDD` attributes: FID 709 (C. B. Smith Park - West Pier), FID 714 (John Prince Park, South - Square Lake) and FID 715 (John Prince Park, North - PAvillion 3). Both representations are retained; do not silently overwrite or reconcile them. Two exact geometry-coordinate pairs are shared by two records each: FIDs 85/86 (Channel Five Fishing Pier - East/West) and 168/169 (Ft. Pierce Fishing Jetty Park/Ft. Pierce Jetty Park). These may be co-located source features, not proven duplicates; retain both pending source-level review. No other pairs were within 50 m in this extraction.

DEP outputs also completed: 24 coastal inlet-management points and 644 public beach-access points. The DEP beach-access query is a rectangular South Florida pilot envelope, not a strict four-county filter; it includes adjacent counties. These remain reference layers, not evidence of fishing permission, fish presence, or exact casting positions. FWC records remain research-only, and no data-branch export, production scoring, prediction, species-profile or NOAA/source-configuration change was made.

Next: review the three FWC geometry-vs-coordinate-attribute discrepancies and the two co-located record pairs against the source service; then crosswalk the corrected FWC points with DEP beach-access points and the existing 36 FWC destination candidates. Preserve all original source fields and provenance. Do not promote any access point to production until access and fishing permission are independently verified.


## 2026-12-09 | FWC and DEP coastal access crosswalk completed

- Reviewed corrected artifact from [workflow #48328657124](https://github.com/markeetox/LUPITA/actions/runs/48328657124), artifact ID `16295249026`: 133 FWC fishing-structure points, 644 DEP beach-access points and the existing 20 Monroe FWC Map It destination locators.
- All 133 FWC features have valid WGS84 GeoJSON Point geometry, unique source FIDs and populated names. The source county and structure-type counts are recorded in the crosswalk report.
- Nearest-point screening found 30 FWC records within 500 m of a DEP beach-access point, 15 within 100 m and 9 within 50 m. These are proximity candidates, not same-site determinations or permission evidence.
- Monroe locator crosswalk: 11 of 20 candidate locators are within 100 m of an extracted Monroe FWC record; 13 are within 250 m. Several candidates are much farther from the nearest record. Both source coordinate sets are preserved.
- Three geometry/coordinate-attribute discrepancies (FIDs 709, 714, 715) and two co-located coordinate pairs (85/86 and 168/169) remain unresolved and are not silently reconciled or deduplicated.
- Detailed results and next gates: `docs/FWC_DEP_COASTAL_ACCESS_CROSSWALK_2026-12-09.md`.
- No research records were exported to `data`; no production, species, scoring, prediction or NOAA/source-configuration behavior changed.


## 2026-12-09 | Reproducible coastal access crosswalk implemented

- Added `scripts/crosswalk_fwc_dep_coastal_access.py` to calculate nearest FWC-to-DEP point distances, distance threshold counts, Monroe FWC locator comparisons, geometry-vs-coordinate-attribute discrepancies and exact co-located coordinate groups.
- Added focused tests in `tests/test_fwc_dep_coastal_access_crosswalk.py` for coordinate validation, haversine distance, nearest DEP matching, coordinate discrepancies and Monroe locator matching.
- Wired the test and crosswalk into `.github/workflows/coastal-inlet-audit.yml`. Manual runs now upload `fwc-dep-coastal-access-crosswalk.json` alongside the source extracts.
- The tool preserves all source records and labels proximity results as candidates only. It does not infer fishing permission, fish presence or same-site identity.
- Push-triggered Coastal access audit [#48331526090](https://github.com/markeetox/LUPITA/actions/runs/48331526090) passed. The new crosswalk test module passed; manual extraction steps were skipped as expected on a push event. Manual Coastal access source audit [#48331788013](https://github.com/markeetox/LUPITA/actions/runs/48331788013) completed successfully and generated artifact 16300550523. The automated JSON crosswalk was inspected and reproduced the earlier counts and all unresolved coordinate/co-location findings.


## 2026-12-09 | Automated FWC/DEP crosswalk artifact verified

- Manual workflow [#48331788013](https://github.com/markeetox/LUPITA/actions/runs/48331788013) completed successfully; all 15 workflow steps passed and artifact `16300550523` was uploaded.
- Inspected generated `fwc-dep-coastal-access-crosswalk.json`: 133 FWC points, 644 DEP points; 4/9/15/23/30/41 FWC points have nearest DEP points under 25/50/100/250/500/1,000 m respectively.
- Monroe crosswalk compares 20 FWC Map It locators with 21 Monroe FWC features; 11, 13 and 15 locators fall within 100, 250 and 500 m respectively.
- Automated report independently preserves geometry-vs-`LonDD`/`LatDD` discrepancies for FIDs 709, 714, 715 and exact co-located coordinate pairs 85/86 and 168/169.
- The generated artifact reproduces the previously documented screening results. No source records were merged, moved, deleted, exported to `data`, or promoted to production.


## 2026-12-09 | FWC flagged-record attribute review

- Reviewed full downloaded source attributes for FIDs 709, 714, 715, 85, 86, 168 and 169.
- Geometry-vs-LonDD/LatDD separations: FID 709 298.4 m; FID 714 1,628.4 m; FID 715 549.0 m.
- FIDs 714/715 have different names, addresses and water bodies but share one LonDD/LatDD pair. Preserve both coordinate representations; do not infer which is authoritative.
- FIDs 85/86 are East/West Channel Five bridge records with identical points and near-identical attributes. FIDs 168/169 are co-located Ft. Pierce jetty records with a source managing-entity conflict (“City of Fort Pierce” vs “City of Fort Worth”).
- These are unresolved source-quality cases, not confirmed duplicates or corrected coordinates. Direct live ArcGIS query access was unavailable during this pass. Full notes are in `docs/FWC_DEP_COASTAL_ACCESS_CROSSWALK_2026-12-09.md`.


## 2026-12-09 | Independent authority review of flagged FWC access records

- Checked official Broward County fishing guidance for C.B. Smith Park. It confirms fishing from shorelines and piers, but does not locate the West Pier precisely. FID 709 coordinate discrepancy remains unresolved.
- Checked Palm Beach County's John Prince Park page and December 2022 map. They confirm four fishing piers and the Square Lake/Lake Osborne context, but do not identify exact coordinates for FIDs 714/715. Both geometry/attribute discrepancies remain unresolved.
- Checked FWC's official Florida Keys pier directory and Channel Five West detail page. West is documented at MM 71; the official directory does not list an East counterpart. East/West identity and shared point remain unresolved.
- Checked City of Fort Pierce's community snapshot, official 2025 Jetty Park release, and City Manager report. They confirm the City-associated Jetty Park fishing jetty and clarify the City lease / USACE jurisdiction relationship. FID 169's `City of Fort Worth` manager attribute conflicts with City materials but was not corrected.
- Updated the crosswalk report, project status and source registry with provenance and limitations.
- No source coordinates or attributes changed; no records merged/deleted; no research records promoted or exported to the `data` branch.

## 2026-12-09 | Coastal access verification matrix builder added

- Added a reproducible research-only matrix builder and focused tests.
- Matrix inputs: 133-record FWC fishing-structure extraction, 644 DEP public beach-access references, 36 FWC named-destination candidates and the generated FWC/DEP proximity crosswalk.
- Output separates fishing structures, regional named destinations and public-access references rather than merging them into one assumed site inventory.
- FWC rows preserve source FID/GlobalID, source geometry, LonDD/LatDD attributes, source managing entity, water body, hours/days, status, feature-verification fields and comments.
- Each FWC record starts with public access, fishing permission, current operating status and restrictions unverified. Every row is ineligible for production by default.
- DEP nearest-point relationships and Monroe locator matches remain proximity candidates only. Coordinate discrepancy and co-location flags are carried forward without correcting or deleting source records.
- Added tests for access/permission/ecology separation and preservation of coordinate/co-location flags. Added workflow test and manual artifact-generation steps.
- The workflow push run and subsequent manual matrix artifact inspection are pending. No production data, species, scoring, predictions, NOAA settings or data exports changed.

## 2026-12-09 | Official authority review: first three coastal candidates

- Inspected the downloaded FWC/DEP source artifact to confirm source IDs, names, managing entities and exact nearest DEP reference IDs for three high-proximity candidate pairs.
- Deerfield Beach International Pier: FWC FID 119; DEP OBJECTID 2101; 8.32 m. Current City page documents fishing access, 6 AM-11 PM hours, $4 daily fishing fee and dynamic parking/rental details.
- Fisher Family Pier: FWC FID 417; DEP OBJECTID 1878; 36.60 m. Current City pages document 7 AM-10 PM hours, $7 daily fishing, local pier rules and no Florida fishing license requirement on this pier. City parking changes effective November 9, 2026 are recorded separately.
- Naples Pier: FWC FID 348; DEP OBJECTID 579; 2.13 m. City sources include a stale 2018 fishing-closure notice, a FY2020 report documenting full reopening in August 2018 and 2021 fishing-pier rules. Current 2026 status remains unknown and requires direct confirmation.
- Added a structured research queue and source review report. Proximity remains candidate-only, not formal same-site identity. No ecological evidence or production eligibility is inferred.



## 2026-12-09 | Manual coastal verification matrix run #30 passed

- Run: [48343301463](https://github.com/markeetox/LUPITA/actions/runs/48343301463), manual `workflow_dispatch` on `main`, commit `51b345d3fd6da100c211a932376276f825124e37`.
- All 17 substantive workflow steps passed; artifact `coastal-access-research` ID `16305081169` uploaded.
- Matrix generated: 133 FWC structure records, 36 FWC named candidates, 644 DEP public beach-access references; timestamp 2026-12-09T16:00:23.408744Z.
- All 133 structures and all 36 named candidates remain `production_eligible=false`. Access, permission, current operations, restrictions and ecological evidence remain separate and unverified/unknown as appropriate.
- Crosswalk proximity does not establish same-site identity. DEP access references do not establish fishing permission. No species associations, scores, predictions or production exports were created.
- Artifact downloaded and JSON inspected. Full findings: [COASTAL_ACCESS_VERIFICATION_MATRIX_RUN_2026-12-09.md](COASTAL_ACCESS_VERIFICATION_MATRIX_RUN_2026-12-09.md).


## 2026-12-09 | Annie's Dock fishing rule verified from Town ordinance

Added the fourth authority-reviewed candidate: Annie's Dock (FWC FID 20; nearest DEP OBJECTID 2117, 8.57 m). Adopted Town of Palm Beach Ordinance 003-2025 expressly permits fishing but not cast-netting from Annie's Dock, while prohibiting fishing from other Town-owned bridges/docks, restricting Lake Worth Town-property fishing to sunrise-through-sunset, and setting a 50-yard buffer around guarded Town beaches. The Town's passive-parks inventory also lists Annie's Dock as a maintained public open-space area.

A secondary meeting transcript reports that Ordinance 30-2026 passed first reading 4-1 on 2026-12-08 and is expected to be revised before second reading. Its subject is entering the water from docks/seawalls, not fishing from the dock itself; final official text and second-reading status are unverified. This remains a follow-up item, not a concluded fishing prohibition.

Updated the authority-review report, machine-readable queue and source registry. Annie's Dock remains research-only and production-ineligible; current conditions and final 2026 rulemaking need confirmation. No ecological evidence or source geometry corrections were created.

## 2026-12-09 | Miami-Dade ParkFinder diagnostic completed

Workflow [#48376020066](https://github.com/markeetox/LUPITA/actions/runs/48376020066) succeeded. The unfiltered layer count was 762; all 762 OBJECTIDs were unique and extracted completely across two pages, matching the count endpoint. Every source `FISHING` value was `No` (762); Yes, null, blank and other values were zero. The coded domain confirms Yes/No values.

This ParkFinder layer produces no fishing-positive candidates in the audited snapshot. Do not infer that Miami-Dade has no fishable parks, and do not promote these records to production. No production or `data` branch changes.

Next: verify whether the West Palm Beach Water Resources FeatureServer layer is publicly queryable and inspect its metadata/schema before considering extraction.

---

## 2026-12-09 | West Palm Beach source feasibility diagnostic added

Added a read-only GitHub Actions diagnostic for City of West Palm Beach Water Resources layer 0. It verifies layer metadata, point geometry, WKID 2881 and required fields, then queries the total feature count and at most five attribute-only sample records. It preserves facility categories and schema but does not perform full extraction, retain geometry, normalize or merge records, or export to production/data.

Official indexed ArcGIS metadata describes Fishing Site, Boat Launch and Marina categories and a Fishing Allowed field. It also says the layer is not on an update workflow. Direct browser access previously redirected to login, so public query accessibility still requires confirmation from the GitHub Actions runner.

Commits: diagnostic `a709c4fc699b89cbc3a60635fc072a330ebeb0a3`; tests `5bab9c01da8d1b2e442d6989c059e6cd372587b4`; workflow integration `8c9431f5e9ca04e52c5f833a0488fdd43371649f`; newline fix `e25814189516c816af6306e670e1078082032a1b`.

Next: allow push CI to validate the diagnostic, then manually run Coastal access source audit. The live result will determine whether the City layer can be considered for a separately approved full source-preserving extraction.

---


## 2026-12-09 | West Palm Beach live access check

Manual workflow [#48382051181](https://github.com/markeetox/LUPITA/actions/runs/48382051181) passed the focused tests, including the three WPB diagnostic tests, but the live ArcGIS endpoint returned **499: Token Required**. The request stopped before the total count or five-record sample. No source records, geometry or artifact were retrieved. Downstream extraction and artifact steps were skipped.

This confirms that the layer is not publicly queryable from the GitHub Actions runner without an authorized token. It does not indicate an empty layer. Keep the source restricted and discovery-only; do not attempt to bypass authentication or build a full extractor without City authorization and reuse terms. Next: assess Palm Beach County Parks and Recreation's official Fishing page as a textual authority source. Preserve freshwater/saltwater and shore/pier/jetty categories; no geocoding or production promotion.


## 2026-12-09 | Palm Beach County fishing named-candidate extraction

Transcribed the County's official Fishing page into `data/spatial/research/coastal_fishing/pbc_parks_fishing_named_candidates.json`: 15 freshwater shore, 4 freshwater pier, 19 saltwater shore and 9 saltwater pier/jetty entries. Kept repeated park names as distinct category-specific source entries. Preserved page-level license guidance, saltwater guarded-swimming-area restriction, Juno Beach Park pier admission/license note, and Caloosa/Okeeheelee Urban Fishing Program context.

Added `tests/test_pbc_parks_fishing_named_candidates.py` to verify counts, category coverage, unique source-entry IDs, retained multi-category memberships, restriction wording, null geometry and production-ineligible status. These are named park candidates only; the page supplies no coordinates or exact casting/access positions. No production or data-branch export.

Next: perform the same source-preserving extraction for Broward County Parks' official Fishing guidance.


## 2026-12-09 | Broward County fishing access named-candidate extraction

Transcribed Broward County Parks' official Fishing section (page marked updated August 12, 2026) into `data/spatial/research/coastal_fishing/broward_county_parks_fishing_named_candidates.json`: 28 source-specific access entries. Kept different modes and segments separate, including shorelines, piers, docks, boats, bridges, boardwalk/pier, levee, canals, lake banks and rental boats. Preserved County-described fishery context at Plantation Heritage, C.B. Smith, Tradewinds and West Lake, along with site restrictions and license/catch-and-release notes where stated.

Added `tests/test_broward_county_parks_fishing_named_candidates.py` to validate count/mode totals, stable unique IDs, distinct access records, explicit restrictions, source-described species context, null geometry and production-ineligible status. The page supplies no exact access coordinates. Species context remains source narrative, not site-specific observed fish or model predictions. No production or data-branch export.


## 2026-12-09 | Coastal access map layers and data-branch publication

Added `scripts/publish_coastal_access_map_layers.py` and focused tests. It validates the audited DEP and FWC GeoJSON source collections, feature counts, unique source IDs, Point geometry, WGS84 bounds and source-coordinate consistency, then copies the full source feature collections and writes a provenance manifest with hashes and limitations.

Updated `.github/workflows/coastal-inlet-audit.yml` with a dedicated manual-dispatch publish job. Only that job has `contents: write`; it copies the two access layers and manifest to the data branch under `spatial/research/coastal-fishing-access/`. Updated `web/index.html` with independent FWC fishing-structure and DEP public-access toggles, clickable detail panels, and explicit evidence caveats. FWC structures are visible by default; DEP public-access references are optional. No species observation, production input, score, prediction, or model behavior was created or changed.

Next: publish the first map layers by manually dispatching the coastal access source audit; then build a separate species-evidence layer from georeferenced source-backed observations/surveys. Do not use access points or park-level fishing guidance as fish-presence markers.


## 2026-12-09 | FWC FIM fish survey map evidence layer

Added `scripts/extract_south_florida_fwc_fim_positive_catches.py` and `tests/test_south_florida_fwc_fim_positive_catches.py`. The extractor performs a bounded South Florida FWC/FWRI Inshore FIM SRS query, validates metadata, count and pagination, unique source IDs, WGS84 point coordinates and agreement with source latitude/longitude, and preserves original source attributes in GeoJSON. Summary includes species, gear, sampling-date and TotalNum diagnostics.

Added manual workflow `.github/workflows/south-florida-fish-observation-map.yml` with a separate write-scoped data-branch publication job. Added a clustered FWC survey evidence layer to `web/index.html`, filtered by selected species through exact normalized canonical name matches. Unmatched species records are not displayed. This is positive-catch-only fisheries-independent inshore survey data, not beach access, recreational catch, or an absence-capable survey denominator. The live extraction and data-branch export remain pending manual dispatch. No production inputs, model behavior or predictions changed.


Validation follow-up: Python tests #791 passed (519 passed, 115 warnings), including the new FWC FIM extractor tests and browser JavaScript syntax check. Coastal access audit #50 passed the publisher tests. Live source acquisition and data-branch publication remain pending manual workflow dispatch.

## 2026-12-09 | South Florida five-species evidence comparison

Expanded the South Florida pilot comparison from Bonefish and Permit to five species: Bonefish, Permit, Common Snook, Atlantic Tarpon and Yellowtail Snapper. The three additions were selected to span estuary/river use, seasonal coastal migration and reef-associated adult habitat with shallow juvenile nursery use.

Added `docs/SOUTH_FLORIDA_FIVE_SPECIES_EVIDENCE_COMPARISON_2026-12-09.md`. It synthesizes current regional telemetry, fisheries-independent survey, agency and assessment evidence; compares life stages and ecological dimensions; evaluates fit against the existing 15-site set; and records the actual current profile/scorer compatibility state.

Important results: the 15-site set (8 inlets, 4 cuts, 3 flats) is a useful shared geographic comparison frame but not a universal habitat sample. Bonefish and Permit remain one-active-factor provisional SST pilots. Snook and Tarpon have additional active factors, but several are provisional/partly sourced and their structure mappings use generic site kinds rather than measured habitat. Yellowtail Snapper has an active depth gate although `depth_m` is not registered in the current named-site scorer value-function map; adult reef sites are also missing from the shared 15-site set. The Everglades Snook/Tarpon telemetry study (2016–2021; 92 fish, 69 Snook and 23 Tarpon) is a high-priority common research dataset. SEDAR 64 juvenile Yellowtail and SEFCRI reef-fish survey data are high-priority stage-specific sources.

No species profiles, factor values, ranges, weights, gates, scoring, predictions, API behavior, source configuration or data-branch exports changed. The comparison is an initial bounded literature/source review, not a complete systematic review. Next: audit data-package access/metadata and survey row-level effort, detection and zero semantics before constructing claim-level evidence records.

## 2026-12-09 | Yellowtail Snapper survey evidence detail added

Expanded the five-species comparison with source-level detail from SEDAR 64-DW-03 and the SEFCRI 2012–2016 reef-fish baseline. The juvenile Florida Bay/Keys survey documents 55 Yellowtail in Florida Bay fixed-station samples (1994–1997) and 142 in Florida Keys samples (1999–2003), using daytime seines and trawls across shallow nursery-relevant depths with sample-level habitat and water-quality observations. The paper cautions that counts were too low to derive relative-abundance trends. The SEFCRI assessment covered 1,360 regional sampling units and >1.2 million fish; Yellowtail occurrence/density differed substantially among southeast Florida, Florida Keys and Dry Tortugas. Its reef point-count method underrepresented newly settled/early juvenile size classes, so the reef and juvenile nursery sources must remain separate.

Updated `docs/SOUTH_FLORIDA_FIVE_SPECIES_EVIDENCE_COMPARISON_2026-12-09.md`. No raw rows were ingested, and no species profiles, model settings, predictions or data-branch exports changed.


## 2026-12-09 | South Florida species data-access audit

Added `docs/SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md` and linked it from the five-species comparison. The audit verified NOAA RVC parent metadata, a public NCEI 2014 archive, the SEFCRI-specific analysis-ready CSV schema, the SEDAR 64 Yellowtail working papers, and the EDI DOI cited by the 2025 Everglades Snook/Tarpon telemetry paper.

Key source-access findings:
- NOAA InPort 8585 describes the Florida Reef Tract RVC program and states analysis-ready tables average replicates at SSU and add zero rows. This claim still requires verification against the actual CSV.
- NOAA NCEI accession 0156445 provides a public 2014 archive. Its SEFCRI CSV is 27 MB and has sample-unit coordinates, depth, visibility, habitat/stratum, species code, length, count, and time-seen fields. It covers 2014 only; it is not the full 2012–2016 five-year series.
- SEDAR 64-DW-03 documents juvenile Yellowtail sampling in Florida Bay/Keys and distinguishes `unknown` (attempted but not determinable) from `.` (not taken). Its low catch totals are not sufficient for relative-abundance trends.
- SEDAR 64-DW-06 uses a two-part model separating station occurrence from positive-station counts and reports yearly sample/positive-station counts for the northern Florida Reef Tract.
- Eggenberger et al. (2025) identifies an EDI package for the Everglades telemetry data: 92 fish (69 Snook, 23 Tarpon), with 326 seasonal movements. DOI verified; package metadata/entities and row-level records not yet inspected.

No raw records were ingested and no coordinates, sites, model factors, profiles, weights, gates, scoring, predictions, APIs, production inputs, or `data` exports changed. Next: implement a bounded research-only validator for the 2014 SEFCRI CSV and inspect the EDI package metadata before any extraction.

## 2026-12-09 | NOAA 2014 Yellowtail research-only validator added

Added `scripts/audit_sefcri_yellowtail_2014.py`, `tests/test_audit_sefcri_yellowtail_2014.py`, and `.github/workflows/south-florida-species-data-audit.yml`. The manual-only workflow downloads the public NCEI 2014 SEFCRI CSV and NOAA species code dictionary, validates schema/year/sample identity/coordinates/sample-context consistency and species code/number mapping, then emits Yellowtail source rows, per-sample status, and a JSON audit. It distinguishes positive rows, explicit zero rows, unknown count values, and sample units with no Yellowtail record. No missing row is turned into zero or absence; no data-branch publishing is configured.

Focused tests passed in workflow [#48395307525](https://github.com/markeetox/LUPITA/actions/runs/48395307525). The live download step was skipped on the push event by design. Full Python tests [#48395307370](https://github.com/markeetox/LUPITA/actions/runs/48395307370) were in progress at log time. Earlier failed focused runs identified code/test-fixture defects and were corrected; they did not run the live NOAA source step. Manual dispatch remains pending after full CI validation.


## 2026-12-09 | Yellowtail audit code and full CI validated

Focused research audit workflow [#48395307525](https://github.com/markeetox/LUPITA/actions/runs/48395307525) passed. Full Python workflow [#48395307370](https://github.com/markeetox/LUPITA/actions/runs/48395307370) passed **525 tests, 0 failures, 115 warnings**. The live NOAA download/extraction step was skipped because the runs were push-triggered. Manual workflow dispatch is now the next action; no source rows have been ingested and no model or production data changed.


## 2026-12-09 | Yellowtail live audit: dictionary parsing diagnostic

Manual run [#48397428622](https://github.com/markeetox/LUPITA/actions/runs/48397428622) downloaded the NOAA 2014 CSV and species dictionary, but failed when the adapter could not recognize the dictionary schema. Six focused tests passed; no artifact or extracted observations resulted. NOAA InPort metadata specifies `SPECIES_NR`, `Species_Code`, `Scientific_name`, and `Common_name`, but the actual downloaded file header and delimiter have not yet been inspected.

Adapter correction added common-delimiter detection and more informative schema errors. The manual workflow now uploads the downloaded files and manifest even if parsing fails. New focused test included. Push run [#48398613657](https://github.com/markeetox/LUPITA/actions/runs/48398613657) passed 7/7 focused tests; live acquisition skipped. Full Python CI [#48398539998](https://github.com/markeetox/LUPITA/actions/runs/48398539998) was in progress at log time. Next: confirm CI and manually rerun for retained source diagnostics. No data or model behavior changed.


## 2026-12-09 | Yellowtail adapter correction validation

Focused Yellowtail audit workflow [#48398633513](https://github.com/markeetox/LUPITA/actions/runs/48398633513) passed **7 tests**. Full Python CI [#48398633320](https://github.com/markeetox/LUPITA/actions/runs/48398633320) passed **526 tests, 0 failures, 115 warnings**. Live NOAA acquisition was skipped because both were push-triggered runs. The manual workflow now uploads source files and download manifest even when parsing fails. Next: user manually dispatches the workflow again; inspect raw dictionary if schema validation still fails. No observations ingested and no model changes.

## 2026-12-10 | Crosswalk acquisition retry hardening

Manual run [#48446802769](https://github.com/markeetox/LUPITA/actions/runs/48446802769) passed all 17 focused tests and completed the existing Yellowtail audit with prior metrics, but the new NOAA crosswalk step failed on its first official source request with a remote disconnect. Its artifact contains only the original Yellowtail audit files, not crosswalk sources or diagnostics. Added bounded HTTP retries, exponential backoff, a persistent NOAA request session and a regression test. This is transport hardening only. Await push validation, then manually rerun the [South Florida Yellowtail audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). Do not interpret the candidate join or change production eligibility until the next artifact contains source downloads and the crosswalk JSON. The 308/320/339 discrepancy and zero-only SSU interpretation remain unresolved.


## 2026-12-10 | Crosswalk input schema validation defect

Manual run [#48571458936](https://github.com/markeetox/LUPITA/actions/runs/48571458936) passed 18 focused tests and reproduced the existing Yellowtail audit metrics. The crosswalk step then failed because the required header names were uppercase while the header map was case-folded to lowercase. This prevented diagnostic execution; it does not invalidate the Yellowtail audit or provide a crosswalk result. Fixed the mismatch and added a regression test using the actual uppercase status-file header convention. Commits: [1963ae4](https://github.com/markeetox/LUPITA/commit/1963ae401d1628405a1ca910076f9e642f79fd80), [711e1af](https://github.com/markeetox/LUPITA/commit/711e1afe4f840f73c59b09eb8b06d949480bf9ec). Artifact 16418401373 retained downloaded source files but no crosswalk JSON. Next: verify push-triggered focused/full CI, then manually rerun the workflow. The 308/320/339 discrepancy remains unresolved; no identifiers were normalized and no model/data export changed.


## 2026-12-10 | Intermediate/final NOAA boatlog comparison added

Extended the research-only Yellowtail site-crosswalk acquisition to download NOAA's intermediate SEFCRI boatlog (InPort item 37108) in addition to the final corrected 100 m boatlog. The intermediate source is retained separately in the artifact and its source manifest entry/hash is preserved.

Added a conservative version comparator: it inventories actual schemas and row counts; when both files expose fieldid, it compares exact trimmed IDs and common-column values for unique shared IDs, and lists IDs exclusive to either version. It does not reverse-engineer missing columns, infer identifier semantics, designate a canonical version, or change the existing candidate crosswalk. Added tests for changed shared records, version-exclusive IDs, and schema-only fallback.

The workflow already uploads the complete crosswalk source directory and triggers on changes to this script/test, so no workflow YAML change is required. Next: pass focused and full CI, then manually run the workflow and inspect the artifact. No production/model/scoring changes or data export.


## 2026-12-10 | Independent NOAA boatlog acquisition implemented

Manual run [#48596980587](https://github.com/markeetox/LUPITA/actions/runs/48596980587) again passed 25 focused tests but failed at the primary NOAA analysis-ready CSV with HTTP 502 Proxy Error. The crosswalk was skipped and no artifact was uploaded because its full join depends on the primary audit output.

Implemented a separate pre-audit acquisition stage in `south-florida-species-data-audit.yml`. The crosswalk script now supports `--boatlog-only`, which downloads the independent NOAA boatlog, intermediate boatlog, sampling-point inventory, journal and dictionaries; records individual acquisition outcomes and hashes; and writes a source-only diagnostic even when one or more downloads fail. It compares intermediate/final boatlogs only when both are present. The later full crosswalk still requires the primary sample-status CSV and cannot run on boatlog-only evidence. Existing complete files are reused, and downloads use atomic temporary-file replacement.

Added tests confirming boatlog diagnostics do not require the species audit directory and remain explicitly incomplete when a required boatlog version is absent. Test fixtures were corrected before validation. No scientific interpretation, identifier mapping, model behavior, species profile or data export changed.

**Next:** verify push CI for the new independent acquisition path, then manually dispatch the workflow. Inspect the partial source artifact even if the NOAA species CSV returns 502 again.


**Validation checkpoint:** focused audit run [#48598620671](https://github.com/markeetox/LUPITA/actions/runs/48598620671) passed **27/27 tests** after the CSV-writer fixture correction. Full Python CI [#48598382303](https://github.com/markeetox/LUPITA/actions/runs/48598382303) passed **546 tests, 0 failures, 115 warnings**. Both were push-triggered; live NOAA acquisition was skipped as intended. Next: manually dispatch the workflow and inspect the independent source artifact before evaluating the full candidate crosswalk.


## 2026-12-10 | NOAA acquisition cancellation and checkpoint correction

Manual run [#48622781296](https://github.com/markeetox/LUPITA/actions/runs/48622781296) passed 27/27 focused tests. The new independent NOAA source acquisition then ran until the workflow's configured 25-minute timeout cancelled it. Since the script wrote its report only after processing all six sources, no partial artifact survived. The primary species audit and full crosswalk did not run.

Implemented atomic incremental checkpoints: an initial report is written before network requests, then rewritten after every source attempt. Each source status is explicit (`pending`, `downloaded`, `reused_existing_file`, `failed`), and the report records progress and successful-source counts. Fixed the acquisition-complete condition to accept `downloaded`, not the previous `downloading` label. Standalone source acquisition now uses bounded retries and shorter timeouts; the normal crosswalk's established retry defaults remain intact. Increased the manual workflow timeout to 40 minutes.

**Next:** wait for push CI, then manually dispatch and inspect the incremental artifact. A source failure should now be recorded without discarding other successful sources. Continue to treat all output as research-only.


**Validation update:** push CI caught a malformed JSON checkpoint caused by an over-escaped newline; corrected in commit `06112ad62c9e21ca15e27812f2e54c7809b96444`. The focused Yellowtail/crosswalk audit job [#48671246798](https://github.com/markeetox/LUPITA/actions/runs/48671246798) passed. Full Python CI [#48671246723](https://github.com/markeetox/LUPITA/actions/runs/48671246723) remains in progress.

**Final validation:** full Python CI [#48671246723](https://github.com/markeetox/LUPITA/actions/runs/48671246723) completed successfully: **548 passed, 0 failed, 115 warnings**. The focused audit job [#48671246798](https://github.com/markeetox/LUPITA/actions/runs/48671246798) also passed **29/29 tests**. The warnings are existing image-size and Node.js deprecation notices; they did not fail CI. Next operational step: manually dispatch the South Florida Yellowtail SEFCRI audit and inspect the partial acquisition artifact, source hashes, and boatlog comparison. No production eligibility or data export is authorized by this validation.

**NOAA outage and cached-source recovery (2026-12-11):** Manual audit [#48683535016](https://github.com/markeetox/LUPITA/actions/runs/48683535016) passed 29 focused tests but all six fresh NOAA crosswalk-source requests failed (five read timeouts, one HTTP 503); the primary analysis-ready CSV returned HTTP 502. Its checkpoint artifact records 0/6 fresh downloads. This is an upstream availability failure, not an ecological result. Recovered the previous successful artifact from run #48575334204, which contains the 28.4 MB analysis-ready CSV, species dictionary, final boatlog, sampling-point inventory, journal, and dictionaries with SHA-256 hashes; it lacks the intermediate boatlog. Added a manual-dispatch input to seed the workflow from that artifact, made the species audit reuse existing files, and made the intermediate-version comparison optional when that source is unavailable. No raw sources were committed to the repo. Focused validation [#48686557623](https://github.com/markeetox/LUPITA/actions/runs/48686557623) passed **30 tests**. Next manual dispatch should use the default source artifact run ID `48575334204`; full Python CI confirmation remains pending. No production eligibility or data export is authorized.

## 2026-12-11 | NOAA SEFCRI identifier reconciliation

Reviewed the uploaded artifact from manual audit [#48687723902](https://github.com/markeetox/LUPITA/actions/runs/48687723902), then cross-checked the identifiers against NOAA InPort items 66420, 37118, 37108 and 66509, the 2012–2016 SEFCRI methods report, and the 2014 accession hierarchy.

Findings:
- NOAA defines `PRIMARY_SAMPLE_UNIT` as the PSU and `STATION_NR` as the SSU/stage within the PSU. NOAA defines boatlog `REPLICATE_CD` as the diver code for one of two divers in a buddy pair.
- The 1,213 final boatlog `fieldid` values are all six characters and exactly concatenate `siteid` + `STATION_NR` + `REPLICATE_CD`, contradicting the five-character InPort description. No values were truncated or rewritten.
- The 2014 analysis-ready metadata says `PRIMARY_SAMPLE_UNIT` is Numeric, but the actual values contain H/U suffixes. A later 2018 SEFCRI metadata record says Character; neither record defines H/U.
- The final boatlog has 308 site IDs, matching the 308 sites/PSUs reported sampled in 2014. Three IDs (3291, 3313, 3900) are absent from the analysis-ready file's 305 numeric stems. Their boatlog habitat/comments are documented, but the reason for omission is unknown.
- The 2014 InPort child list does not separately catalog SEFCRI raw fish sample/species/substrate tables, but journal.txt inside the accession explicitly documents a DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/ directory in the full version 3.3 archive. Raw-row reconciliation may therefore be possible after inspecting the complete archive; the prior conclusion that the files were unavailable was premature.

The detailed source evidence and exact site/station details are in [the Yellowtail SEFCRI reconciliation note](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md#13-2026-12-11--noaa-identifier-reconciliation-authoritative-definitions-and-remaining-gaps).

No source data was altered, no identifier normalized, no H/U meaning inferred, and no production/model/scoring/API or `data` export changed. Next: request authoritative clarification or a provider-held crosswalk from NOAA/NCEI and the original data provider. The 605/605 candidate join remains exploratory.

## 2026-12-11 | 2014 SEFCRI raw archive investigation opened

The recovered 0156445 journal documents a DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/ raw-data directory, even though the individual SEFCRI raw fish tables are not listed as InPort child records. This materially changes the next research step: inspect the complete 115.736 MB version 3.3 archive before asking the data steward for files that may already be publicly archived.

Added scripts/audit_sefcri_2014_raw_archive.py, tests/test_audit_sefcri_2014_raw_archive.py, and manual-only workflow [NOAA SEFCRI 2014 raw archive inventory](https://github.com/markeetox/LUPITA/actions/workflows/noaa-sefcri-2014-raw-archive.yml). The script inventories the full tarball, extracts only SEFCRI raw files and relevant fish dictionaries/original source files, records archive/member hashes, enforces size/path safety limits, and never edits the analysis-ready source or production data. Focused archive workflow push run [#48695897598](https://github.com/markeetox/LUPITA/actions/runs/48695897598) passed 4 tests; download was skipped as expected on push. Full Python CI [#48695890950](https://github.com/markeetox/LUPITA/actions/runs/48695890950) passed 553 tests, 0 failures, 115 warnings. The workflow has not been manually dispatched.

Also identified 2016 accession 0169400 raw SEFCRI sample/species/substrate files and verify_4_psu files. NOAA metadata says those raw and verification files were used to create the analysis-ready datasets and recommends contacting the submitter before using raw files. Treat this as a separate-year process lead only. The 2014 accession names Jeremiah Blondeau as data steward/contact.

No source identifiers were normalized, no H/U meaning inferred, and no production/model/scoring/API or data export changed. Next: manually dispatch the new archive inventory workflow, inspect the extracted 2014 raw tables, and test whether they provide a source-backed explanation for the H/U suffixes and unmatched site IDs.


## 2026-12-13 | NOAA archive route identified

Manual archive run [#49027803548](https://github.com/markeetox/LUPITA/actions/runs/49027803548) passed all 6 focused tests but again received HTTP 200 HTML from the accession-management endpoint. The uploaded diagnostic artifact (ID 16640096006) contains the actual OAS page links. Its page title is `prd OAS: Download accessions`, and it explicitly links to the versioned archive `/archive/archive-management-system/OAS/bin/prd/jquery/download/156445.3.3.tar.gz` and individual-file directory `/data/oceans/archive/arc0101/0156445/`. These URLs were extracted from the returned NOAA HTML; the direct TAR response has not yet been validated.

Updated the archive audit's default URL to the exact versioned TAR link published on that page and added a regression test for the default route. Next: validate focused tests and full Python CI, then manually dispatch the archive workflow. If the TAR is valid, inventory/extract only the bounded SEFCRI raw and dictionary files. If it is not, retain response diagnostics and inspect the individual-file directory route. No archive data, production data, scoring, or `data` export has been changed.


## 2026-12-13 | NOAA SEFCRI 2014 archive acquired and inspected

The first manual run [#49027803548](https://github.com/markeetox/LUPITA/actions/runs/49027803548) passed its tests but received HTTP 200 HTML from the accession-management endpoint. After switching to the exact versioned TAR route exposed by that OAS page, manual run [#49126022719](https://github.com/markeetox/LUPITA/actions/runs/49126022719) succeeded. All **7 focused tests passed**. The 19,174,705-byte archive (SHA-256 `8929dd2d442f2d8f0a0f3d781a83458534d850f10f9ba1b6ae4c782e3a3e4c59`) contained 63 members; 25 files totaling 34,231,810 bytes were selectively extracted and hashed. Artifact: [16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612).

The full archive inventory provides a clear negative result for the original raw-table lead: the SEFCRI raw directory contains only the two boatlog workbooks and their corrected CSV versions. The package contains no separate SEFCRI raw sample/species/substrate or verification tables. The analysis-ready `sefcri2014_dat2.csv` and dictionaries are present. Raw fish sample/species/substrate data for DRTO and Florida Keys are separate survey areas and cannot resolve SEFCRI identifiers.

Cross-checking the corrected 100 m boatlog workbook against its corrected CSV found 1,213 rows in each, identical headers, unique field IDs, and complete field-ID coverage. All field IDs are six characters. This confirms the observed field-ID shape but does not explain NOAA's five-character dictionary description, H/U PSU suffixes, or the three unmatched site IDs.

Full findings and hashes: [SEFCRI 2014 raw archive inventory review](SEFCRI_2014_RAW_ARCHIVE_INVENTORY_2026-12-13.md). **Next:** request the missing 2014 SEFCRI raw sample/species/substrate and verification/crosswalk records and authoritative identifier definitions from the NOAA data steward. Keep all joins exploratory and all outputs research-only. No model, scoring, source CSV, or data-branch changes.
