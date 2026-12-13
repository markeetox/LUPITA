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

## 2026-12-12 | NOAA raw archive response diagnostics expanded
## 2026-12-12 | NOAA OAS HTML link diagnostics

Manual raw-archive run [#48986447851](https://github.com/markeetox/LUPITA/actions/runs/48986447851) passed 6/6 focused tests but received HTTP 200 with `text/html` (21,247 bytes) instead of the expected TAR archive. The failure artifact confirms the response is the OAS download-accessions page; it contains no archive or scientific results. The OAS page documents an individual-file directory-view alternative, but the artifact did not preserve its links.

Extended the non-TAR diagnostic to parse a bounded 64 KiB HTML prefix and record the page title plus at most 50 anchor links (bounded href/label lengths and resolved against the final response URL). This is diagnostic only: links are recorded, never followed automatically. Added a regression fixture for the directory-view anchor. No NOAA files are acquired by this change; no scientific interpretation, production data, scoring, identifier normalization or `data` export changed. Push-triggered validation is pending.


Manual raw-archive run [#48984451295](https://github.com/markeetox/LUPITA/actions/runs/48984451295) passed all five focused tests but failed the archive validation: the HTTP response was not a readable TAR archive. The workflow uploaded failure artifact [16621106552](https://github.com/markeetox/LUPITA/actions/runs/48984451295/artifacts/16621106552). Its manifest confirms no archive or scientific results were acquired; the previous downloader discarded the response metadata and body, so the exact returned content could not be identified. NOAA's current NCEI access notice reports temporary access delays and unavailable data folders during its cloud migration. This is plausible context, not proof of the response body for this request.

Updated the downloader to retain bounded diagnostics for non-TAR responses: HTTP status, final response URL, content type, declared length, downloaded byte count, and a whitespace-normalized body preview capped at 500 characters. The preview is only written to the research failure artifact, not treated as source data. Added a regression test with a simulated HTML maintenance response. Changes are on `main`; focused and full CI validation pending. No source data, crosswalk interpretation, species profiles, scoring, production behavior or `data` export changed.

## 2026-12-11 | NOAA raw archive failure diagnostics hardened

Manual raw-archive workflow [#48781221905](https://github.com/markeetox/LUPITA/actions/runs/48781221905) passed its four focused tests but the NCEI accession download endpoint returned HTTP 502 Proxy Error. No archive was downloaded and no new source evidence was produced. The workflow previously had no artifact to upload when download failed. Updated `scripts/audit_sefcri_2014_raw_archive.py` to write `raw_archive_acquisition_failure.json` with UTC failure time, source URL, exception details, available HTTP status/response URL, retry/timeout policy, and explicit no-data/no-production guardrails before re-raising the exception. The workflow's existing `if: always()` artifact step will now preserve that manifest on acquisition failure. Added a regression test for the failure path. This is an observability improvement only: no source data, crosswalk interpretation, species profiles, scoring, production behavior or `data` export changed. Push-triggered validation is pending; do not manually rerun the NOAA download until that validation is green and the endpoint is available.

## 2026-12-10 | Yellowtail crosswalk artifact inspected; replicate-aware diagnostics added

Manual NOAA research run [#48575334204](https://github.com/markeetox/LUPITA/actions/runs/48575334204) completed successfully on commit `f7868807f82b7d977a5bcf29b98a1ae710acf74a`. All 19 focused tests passed; the workflow downloaded all five crosswalk sources and uploaded artifact 16418584015 (2,094,468 bytes; SHA-256 `c3de586282aac646031abb865210b9f059b67d79d072779d48763aa0628277dc`). The candidate join matched **605/605** analysis-ready SSUs by numeric H/U stem + exact station + date. Boatlog inventory: 1,213 rows, 308 distinct site IDs, 614 site/station/date keys, 1,213 unique field IDs. For the 605 target keys, 590 have two A/B replicate candidates and 15 have only A. All candidate coordinates agree exactly for 604 target SSUs; one (3290U) differs by only 0.000003 degrees.

Newly inspected details narrow, but do not close, the PSU discrepancy: the boatlog's 308 site IDs match the report's 308 sampled-PSU count, while the analysis-ready table contains 305 numeric stems. All 305 stems occur in the boatlog; three boatlog site IDs (3291, 3313, 3900) have no target SSU. Nine boatlog station/date keys have no target SSU (including those six keys plus three others). Thirty-four numeric stems have both H and U literal identifiers; each pair has one record per suffix, same date, and different station numbers (29 H=2/U=1; 5 H=1/U=2). This is a pattern, not an authoritative suffix definition. NOAA's boatlog InPort description says fieldid is five characters, but all 1,213 downloaded values are six characters and match four-digit site + station + replicate. The accession journal says v3.3 replaced `sefcri2014_dat1.csv` with `sefcri2014_dat2.csv` due a processing issue.

Expanded the research-only diagnostic to report all replicate candidates, coordinate comparisons, unmatched boatlog keys/site IDs, H/U pair patterns, and observed fieldid structure. Commits: [replicate diagnostics](https://github.com/markeetox/LUPITA/commit/7c8363fbf7e1e8d5ab542a632688102cf92c94b9), [unmatched-key metrics](https://github.com/markeetox/LUPITA/commit/9d8119ccb8bd25064975b28135e6dddbbc2b76cb), [regression tests](https://github.com/markeetox/LUPITA/commit/1350fccf6a3e0647f9b5301cd0391a7c39a3e69e). Push-triggered validation must pass before the next manual source run.

**Decision:** crosswalk remains exploratory; H/U meanings, the three extra site IDs, nine unmatched boatlog keys, 308/320 scope difference, and zero-only SSU denominator remain unresolved. No PSU normalization, zero-to-absence promotion, production/model change, fish-location geometry, or `data` export.
See [the detailed reconciliation report](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md).

## 2026-12-10 | Full CI green after crosswalk fixture correction

Full Python CI [#48574458942](https://github.com/markeetox/LUPITA/actions/runs/48574458942) completed successfully on commit `7cecdb39661afc7278a2962b94602cd5444a3db6`: **538 passed, 0 failed, 115 warnings**. The species profile audit inspected 130 profiles: 130 structurally valid, 0 model compatibility issues, and 130 flagged as needing research or model rebuilding. Its artifact is a general profile audit, not Yellowtail crosswalk evidence. The focused Yellowtail workflow [#48574458932](https://github.com/markeetox/LUPITA/actions/runs/48574458932) also passed all 19 tests. Its NOAA acquisition steps were correctly skipped on the push event; the workflow YAML gates both NOAA downloads and artifact upload to `workflow_dispatch`. Next: manually dispatch the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) and inspect its artifact. No source data, crosswalk interpretation, production/model behavior or `data` export changed.

## 2026-12-10 | Crosswalk regression-test fixture corrected; CI rerun pending

Push-triggered audit run [#48574026402](https://github.com/markeetox/LUPITA/actions/runs/48574026402) and full Python CI [#48574026526](https://github.com/markeetox/LUPITA/actions/runs/48574026526) both failed at the same new regression test. The test fixture used escaped backslash-n text instead of actual CSV line breaks, so the parser received a malformed header and reported `lon_degrees` missing. The full suite otherwise passed 537 tests; the focused audit suite otherwise passed 18 tests. Corrected the fixture in commit [7cecdb3](https://github.com/markeetox/LUPITA/commit/7cecdb39661afc7278a2962b94602cd5444a3db6). This is a test-fixture correction, not a production parser or NOAA source issue. Await the new push-triggered audit and full CI results before manually dispatching the NOAA acquisition workflow. No source data, crosswalk interpretation, PSU normalization, production/model behavior, or `data` export changed.

## 2026-12-10 | NOAA SEFCRI site-crosswalk diagnostic implemented

Located NOAA InPort metadata for the corrected 2014 SEFCRI 100 m boat log (item 37118). NOAA defines `siteid` as a four-digit randomly allocated grid ID, `STATION_NR` as the station in the two-stage design, and `fieldid` as site + station + replicate. NOAA notes that the separate `SEFCRI_boat_logs-boatlog_corrected.csv` is an intermediate processing version. Also located the accession sampling-point inventory (item 66421; longitude then latitude, one point per line), journal (item 66423), STRAT dictionary (item 37076), and raw fish-sample dictionary (item 66382).

Added `scripts/audit_sefcri_yellowtail_site_crosswalk.py` and focused tests. The manual Yellowtail audit workflow now acquires these NOAA sources, preserves them in the artifact, inventories source records and runs an explicitly provisional candidate join using H/U numeric stem + exact boatlog site, station and date. It preserves four-digit site IDs and does not normalize or merge PSU IDs. The sampling-points file is not treated as an ID crosswalk because its documented format contains coordinates only. The H/U suffix meaning remains unknown.

**Next:** manually run the updated [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml), inspect the focused-test result and download the new artifact. Review boatlog row counts, site/station/date key matches, coordinate deltas, sampling-point inventory and journal/dictionary contents before drawing conclusions. No actual source rows have been inspected yet in this session; no production/model changes or `data` exports.

See [Yellowtail SEFCRI 2014 reconciliation](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md).

## 2026-12-10 | Yellowtail SSU/PSU metric clarification validated

The research audit now reports primary sampling units (PSUs) and secondary sampling units (SSUs) separately, labels zero-filled analysis-ready values explicitly, and counts SSUs that contain both positive and zero rows. Added a regression test for mixed positive/zero rows within one SSU. Commits: [audit script](https://github.com/markeetox/LUPITA/commit/3e01d941e44976c7656231e160290c39ab341e88), [initial metric tests](https://github.com/markeetox/LUPITA/commit/b56389a668b3d720ad24b8f1c57802286a4e323a), [mixed-row regression test](https://github.com/markeetox/LUPITA/commit/b3018cb04aaac89e3964dd1ae31d2ee3d7e16b4d). Focused workflow [#25](https://github.com/markeetox/LUPITA/actions/runs/48440841235) passed **11/11** tests; full Python CI [#811](https://github.com/markeetox/LUPITA/actions/runs/48440841218) passed **530 tests, 0 failures, 115 warnings**. Push-triggered runs skipped NOAA acquisition. The earlier intermediate full-suite run #809 failed because the script's metric rename landed before the paired test update; the subsequent test commit and final validation are green.

Next: manually rerun the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) once to regenerate the artifact with the clarified PSU/SSU and zero-fill fields. Then continue reconciling the 339 CSV PSU identifiers against the published 308/320 site counts. No production/model changes or `data` exports.

## 2026-12-10 | NOAA Yellowtail 2014 extraction completed; interpretation gate open

Manual research workflow [#48439788370](https://github.com/markeetox/LUPITA/actions/runs/48439788370) succeeded on `main` at commit `0bff972bec5f2cf25fb4932503d680317cd8db90`. All 10 focused tests passed; NOAA NCEI accession 0156445's full 2014 SEFCRI CSV (287,786 rows; SHA-256 `5eac7f2c9fd736b67cdd6946b4b26e95545a0dfc856cea91864f44e254256fb2`) and species dictionary downloaded and validated. Artifact `yellowtail-sefcri-2014-audit` ID `16351511131`, SHA-256 `321ce19509d38feb2201ff36cac1607732571e4c6a2a2ed077acd7170448dadc`.

Extract: 1,062 Yellowtail rows; 509 positive NUM rows and 553 NUM=0 rows; 605 distinct SSU keys and 339 distinct PSU identifiers. At SSU level, 156 have at least one positive record and 449 are zero-only. Ninety-two of the positive SSUs also contain zero rows, so the 553 zero rows are not 553 separate non-detections. No target rows have missing NUM; no exact duplicate source rows; all 605 SSUs in the extracted sample universe have a Yellowtail record. The sum of NUM values (481.0) is not a raw fish total or a population estimate because the analysis-ready data averages replicate samples at SSU.

**Interpretation gate:** NOAA RVC parent InPort lineage says analysis-ready files average replicates at SSU and add all zeros for calculations. Treat NUM=0 as a source-generated analysis-ready zero, not an independent field observation. Zero-only SSUs are candidate surveyed non-detections, not approved absence labels, until sample completion/denominator and source-version counts are reconciled. The 2014 SEFCRI report lists 308 sampled PSUs, while this CSV has 339 distinct PSU identifiers; the discrepancy is unresolved. NOAA InPort also defines STATION_NR as the SSU within a PSU and NUM as the count by species and length at an SSU ([2014 file metadata](https://www.fisheries.noaa.gov/inport/item/66420)); the parent record documents the zero-fill/replicate process ([RVC lineage](https://www.fisheries.noaa.gov/inport/item/8585)); the report documents the stationary point-count method and 2014 survey effort ([2012–2016 report](https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf)).

Next: reconcile the 339 PSU identifiers against the published 308 sampled PSUs and the accession's site summary; validate the zero-only SSU denominator and sample completion; then prepare a research-only Yellowtail evidence note. No observations were promoted to production, no fish-location geometry was created, and no profiles, model/scoring/prediction/API behavior, source configuration, or `data` branch exports changed.

## 2026-12-09 | Yellowtail adapter correction validated

The corrected source adapter passed **7/7 focused tests** in [workflow #11](https://github.com/markeetox/LUPITA/actions/runs/48398633513). Full Python CI [#801](https://github.com/markeetox/LUPITA/actions/runs/48398633320) passed **526 tests, 0 failures, 115 warnings**. Both runs validated code only; push-triggered execution skipped the live NOAA download. The manual workflow now preserves downloaded files and a manifest if parsing fails. Next: manually rerun [South Florida Yellowtail SEFCRI data audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) and inspect the resulting audit or diagnostic artifact. No observations or production/model data changed.

## 2026-12-09 | NOAA dictionary adapter diagnostic correction

Reviewed manual acquisition run [#48397428622](https://github.com/markeetox/LUPITA/actions/runs/48397428622): both NOAA source files downloaded, and six focused tests passed, but parsing stopped because the species dictionary header was not recognized. No artifact was produced and no observations were ingested. NOAA InPort metadata lists the expected fields `SPECIES_NR`, `Species_Code`, `Scientific_name`, and `Common_name` ([source metadata](https://www.fisheries.noaa.gov/inport/item/37078/full-list)); the downloaded file's actual header/delimiter remains to be inspected rather than guessed.

Hardened the adapter with delimiter detection and explicit header diagnostics. The workflow now retains the downloaded source files and manifest on failure. Added a seventh focused test. Push validation [#48398613657](https://github.com/markeetox/LUPITA/actions/runs/48398613657) passed 7/7 focused tests; live source acquisition was skipped on push. Full Python CI [#48398539998](https://github.com/markeetox/LUPITA/actions/runs/48398539998) was still running at update time. Next: confirm full CI and manually rerun the workflow. No source observations, data exports, model changes, or prediction changes.

## 2026-12-09 | NOAA Yellowtail audit validation complete

The focused audit workflow [#48395307525](https://github.com/markeetox/LUPITA/actions/runs/48395307525) passed, and full Python workflow [#48395307370](https://github.com/markeetox/LUPITA/actions/runs/48395307370) completed with **525 passed, 0 failures, 115 warnings**. Push-triggered runs validated code/tests only; live NOAA acquisition was skipped by design. The next step is manual dispatch of [South Florida Yellowtail SEFCRI data audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) and inspection of its artifact. No NOAA data rows have yet been downloaded or interpreted.

## 2026-12-09 | NOAA Yellowtail 2014 raw-data validator implemented

Added a research-only manual workflow at [South Florida Yellowtail SEFCRI data audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml), using `scripts/audit_sefcri_yellowtail_2014.py` and `tests/test_audit_sefcri_yellowtail_2014.py`. It downloads NOAA NCEI accession 0156445's 2014 SEFCRI analysis-ready CSV and species dictionary, validates source schema and sample context, and emits filtered Yellowtail rows plus per-sample statuses. Statuses keep positive records, explicit zero rows, unknown counts, and samples with no Yellowtail row separate. The latter two are not converted to absence. No `data` branch publish step exists.

Focused tests passed in workflow [#48395307525](https://github.com/markeetox/LUPITA/actions/runs/48395307525). The source download was skipped because this was a push-triggered validation; manual dispatch is required for acquisition. Full Python tests [#48395307370](https://github.com/markeetox/LUPITA/actions/runs/48395307370) were in progress when this entry was written. Initial test runs exposed and led to fixes for header case normalization, swapped test-fixture coordinates, and unknown count aggregation. No source observations have yet been downloaded or interpreted.

## 2026-12-09 | South Florida five-species data-access audit

Added [South Florida Species Data-Access Audit](SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md). The five-species cohort remains Bonefish, Permit, Common Snook, Atlantic Tarpon, and Yellowtail Snapper. Metadata review identified a public NOAA NCEI 2014 SEFCRI analysis-ready CSV and code dictionaries (320 SEFCRI sites within the 2014 multi-region archive), plus the NOAA RVC parent download program. NOAA metadata states analysis-ready RVC files average replicates at SSU and add zero rows, but actual CSV row semantics remain unverified. The 2014 archive is not the full 2012–2016 SEFCRI time series.

The 2025 Everglades Snook/Tarpon telemetry paper identifies an EDI data package with 92 tagged fish (69 Snook, 23 Tarpon) and 326 seasonal movement records. The DOI is verified; package entities, data dictionary, coordinate precision, and row-level files are not yet inspected. SEDAR 64-DW-03 distinguishes attempted-but-unknown fields from fields not taken. These are not zeros.

Next: build a research-only validator for the public 2014 SEFCRI CSV and inspect the EDI package metadata. No raw observations, coordinates, nodes, edges, species profile edits, factor changes, model/scoring/prediction/API changes, or `data` branch exports were made.

## 2026-12-09 | Full species-profile audit baseline

Manual Python/species audit workflow [#48388057651](https://github.com/markeetox/LUPITA/actions/runs/48388057651) completed successfully on `main` at commit `2e7ed1cecb28c746384bb55ab591c17cda52bcf3`. The job passed JavaScript syntax validation and **509 Python tests, 0 failures, 115 warnings**. The generated `lupita-species-audit` artifact (ID `16326949329`, SHA-256 `0e31080a28f58ba0045089ee50bceede4ff4837a16801ddb4b9f25c88a15c796`) contains CSV, JSON and Markdown reports.

The audit inspected 130 profiles: 130 parsed, 0 JSON errors, 130 structurally valid and 0 model-compatibility issues. However, all 130 require biological research or model rebuilding: 127 classified `NEEDS MODEL REBUILD`, 3 `NEEDS RESEARCH`. There are 23 temperature-only site pilots, 68 profiles with elevated active-evidence risk, 590 warnings and 120 informational findings. Evidence-quality classifications: 124 low, 5 moderate, 1 source-documented. The six biological dimensions are explicitly a structural review proxy, not a scientific validity or completeness score; environmental input availability is not biological completeness; prediction scores/confidence are not calibrated fish-presence probabilities.

The agreed South Florida pilot species Bonefish and Permit each currently have only temperature represented, one active factor, low evidence quality, elevated evidence risk, a provisional SST contribution and no timing source support. This confirms the need for source-backed biological research before model changes. No species profiles, factor weights, scoring, gates, prediction behavior, production inputs or `data` branch exports changed.

Next: use the audit as a baseline; review and enrich Bonefish and Permit evidence first, preserving citations/provenance and separating temperature, habitat/structure, depth, seasonality, tides, light and timing evidence. Do not rebuild weights or promote provisional factors until supporting evidence and validation are documented.

---

## 2026-12-09 | Miami-Dade ParkFinder diagnostic result

Manual source audit [#48376020066](https://github.com/markeetox/LUPITA/actions/runs/48376020066) succeeded. Artifact ID `16322500554`, ZIP SHA-256 `fa369d0be06d98d1c859223fa55ceaf979a0971de5472590656f507109764db0`.

The unfiltered ParkFinder layer contains 762 records. All 762 were extracted across two pages with unique OBJECTIDs and exact agreement with the count endpoint. The coded Yes/No `FISHING` field contains `No=762`, `Yes=0`, null/blank=0, other=0. Therefore this layer contributes no fishing-positive candidates in this snapshot. This does not establish that Miami-Dade has no fishable parks; it establishes that this layer's attribute is not a useful positive-candidate source.

The unfiltered distribution artifact is `miami_dade_parkfinder_fishing_attribute_distribution.json`. No production/model/data-branch changes. Next: test public query access and metadata/schema for West Palm Beach Water Resources FeatureServer layer 0.

---

## 2026-12-09 | Miami-Dade ParkFinder unfiltered diagnostic implemented

Added a read-only ParkFinder diagnostic that obtains the unfiltered layer count, pages through every `OBJECTID,FISHING` record, checks unique IDs and count completeness, and reports raw plus normalized Yes/No/unknown/other value counts. Null and blank values remain distinguishable. The source field's coded-value domain is preserved from layer metadata. The prior bounded `FISHING='Yes'` native/WGS84 extraction remains unchanged.

Commits: implementation `c5b8372fdccbba147fc692f22f0140c417a1c559`; tests `46c57278e43f4cf02a1d64712ab288bb508ba373`; newline correction `268ddf2eab480bb60f9c738e3ee911a8af1956d6`.

Push validation passed: Coastal access source audit [#42](https://github.com/markeetox/LUPITA/actions/runs/48374740231) passed all focused audit tests; Python tests [#774](https://github.com/markeetox/LUPITA/actions/runs/48374740051) passed **495 tests, 0 failures**. The manual source query is not run on push. Next: manually dispatch the Coastal access source audit and inspect the complete FISHING distribution. No production, model, source configuration or `data` branch changes.

---

## 2026-12-09 | Coastal source audit completed; ParkFinder zero-match requires diagnosis

Manual Coastal access source audit [#48371315428](https://github.com/markeetox/LUPITA/actions/runs/48371315428) completed successfully. All 21 substantive steps passed. Artifact `coastal-access-research` ID `16316682754`, SHA-256 `0ea2cff6ac6ef468a44ef9f2cf2ac33b584904ce7d56f3ef594f072b93b7914c`.

FWC extraction returned 133 South Florida structures (106 piers, 16 bridges, 10 jetties, 1 fishing-fingers feature); DEP extraction returned 644 public beach-access references and 24 inlet-management references. The verification matrix and source-preserving bulk inventory rebuilt successfully.

Miami-Dade ParkFinder's bounded `FISHING='Yes'` query returned zero features in both native and WGS84 representations. This is a valid zero-result query, not proof of no fishing parks. The service schema defines FISHING as a Yes/No coded field, but no unfiltered value distribution was collected. Keep the source unresolved; next inspect total feature count and distinct/value counts for FISHING before deciding whether the filter is usable.

All outputs remain research-only and production-ineligible. No production, model, source configuration or `data` branch changes.

---

## 2026-12-09 | Miami-Dade ParkFinder WKID validation corrected

Manual source audit [#48366684578](https://github.com/markeetox/LUPITA/actions/runs/48366684578) passed the focused tests and reached live source metadata, but stopped before querying features because ArcGIS returned `latestWkid=2236` while the validator expected only 102658. The service's documented spatial-reference pair is legacy `wkid=102658` / current `latestWkid=2236`. Updated the audit to accept only that equivalent pair (or either identifier alone), use 2236 for the native query, preserve the complete source spatial-reference object, and reject unrelated WKIDs. Added three focused tests. Commits: audit `b43e1cea508f06ac64bdf44f275fd8bfb75e06ec`; tests `18bb8ce210129eb1343bda9bb06d70c8a5cf5ec3`.

**Current state:** code/tests updated; live extraction still pending. Run #48366684578 produced no source records or artifact. No production, model, or `data` branch changes. Next: manually rerun the Coastal access source audit on `main`; inspect returned feature counts, source IDs, county classes, native/WGS84 geometry identity, hashes and artifact before deciding on adapter implementation.

---

## 2026-12-09 | Miami-Dade ParkFinder audit implemented

Added `scripts/audit_miami_dade_parkfinder.py`, focused tests, and manual workflow integration. The research audit queries source records marked `FISHING='Yes'` in both native ArcGIS JSON (WKID 102658) and service-transformed WGS84 GeoJSON. It preserves complete native source features, compares unique OBJECTID sets between representations, validates point coordinates, records metadata and SHA-256 hashes, and refuses partial pagination.

Focused tests passed in Coastal access source audit [#33](https://github.com/markeetox/LUPITA/actions/runs/48362417718), including the Miami-Dade audit test step. First manual run [#48362805608](https://github.com/markeetox/LUPITA/actions/runs/48362805608) reached the live ParkFinder layer but failed schema validation on a field-name casing mismatch (`MUNICIPALCOUNTY` expected versus source `MunicipalCounty`). No records were extracted. Corrected the exact field casing in commit `f645008670e414e43e590aca4d0469725c14b1bb`; Coastal source audit push run [#35](https://github.com/markeetox/LUPITA/actions/runs/48363922919) passed all focused steps. The actual source query was skipped on push by design; a manual rerun is still required. No production or `data` branch changes.

Next: wait for push-triggered tests, then manually dispatch the Coastal access source audit and inspect the Miami-Dade artifact before designing a reusable adapter.

---
## 2026-12-09 | South Florida coastal source discovery

Created [South Florida Coastal Source Discovery](SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md) and registered four new authoritative sources in `data/spatial/coastal-fishing-access-sources.json`:

- Miami-Dade ParkFinder Parks point layer: a `FISHING` Yes/No attribute, park identity/address/manager fields, source WKID 102658, and a 1,000-record service page limit. Query results, feature count, layer freshness and reuse terms remain unverified.
- West Palm Beach Water Resources point layer: purpose explicitly covers City parks with fishing access or boat launches; categories include Fishing Site, Boat Launch and Marina. Source WKID 2881. Metadata says it is not on an update workflow; public query access remains unverified.
- Palm Beach County Parks and Recreation Fishing page: official named lists distinguish freshwater shore/pier and saltwater shore/pier/jetty fishing, including a guarded-swimming-area restriction.
- Broward County Parks Fishing page: official narrative guidance updated August 12, 2026, with named locations and site-specific distinctions among shore, pier, dock and boat fishing.

Also recorded Broward's general QAlert County/City/State parks layer as a lower-priority context source (effective date 2021-08-03; update cycle as needed; no fishing-specific field confirmed).

No new feature records were extracted or added to the 801-record inventory. No coordinates were invented, no sources were merged, and no production eligibility, scoring, prediction, API or `data` branch changes were made.

Next gate: execute a bounded Miami-Dade `FISHING='Yes'` source audit, test West Palm Beach query accessibility from GitHub Actions, and structure PBC/Broward authority lists as named research candidates without geocoding them into false precision.

---

## 2026-12-09 | Coastal structure bulk inventory v1 validated

Manual Coastal access source audit [#32](https://github.com/markeetox/LUPITA/actions/runs/48358322238) completed successfully on `main` at `2a67be3935c7986416de5b2e6984fea211ce1029`. Artifact `coastal-access-research` (ID `16311417530`, SHA-256 `0d52872a566e05bb33e0d5ea9cc2783cc8d639d430affe29fc83df652290f061`) generated the research-only bulk inventory at `2026-12-09T17:11:16.457531+00:00`.

Validated 801 source records: 133 FWC fishing structures, 644 DEP public-access references, and 24 DEP inlet-management references. All 801 namespaced IDs are unique and match their source GeoJSON ID sets. Every embedded original source feature was compared with its input GeoJSON feature and matched exactly, including geometry and all source attributes. Three source hashes and FWC audit metadata are retained in the manifest. Two exact FWC coordinate co-location groups (FID 85/86 and 168/169) are flagged and remain separate.

The accompanying verification matrix contains 133 structures, 36 named destination candidates and 644 DEP access references. All 801 bulk records and all 133 structures/36 named candidates remain `production_eligible:false`. Access, fishing permission, operating status and ecological evidence remain distinct. No species-site claims, scoring, predictions, production source changes or `data` branch exports were made.

Validation details: [Coastal Structure Bulk Ingestion Run 2026-12-09](COASTAL_STRUCTURE_BULK_INGESTION_RUN_2026-12-09.md). The next milestone is expanding source adapters, not promoting this research inventory to production.

---

## 2026-12-09 | Source-preserving coastal bulk ingestion v1 implemented

Added `scripts/build_coastal_structure_bulk_inventory.py` and `tests/test_coastal_structure_bulk_inventory.py`. The builder ingests the audited FWC fishing-structure, DEP public beach-access, and DEP inlet-management GeoJSON artifacts; preserves each complete source feature and source attributes; records input SHA-256 hashes and source identity; normalizes a limited display view; and keeps the three record roles distinct. Exact same-source coordinate co-location is flagged for review without merging records. Blank source values remain intact in the raw feature and normalize to unknown in derived fields. All records remain research-only and `production_eligible:false`.

Integrated the focused tests and manual-dispatch inventory build into `.github/workflows/coastal-inlet-audit.yml`. Push-triggered Coastal audit run [#31](https://github.com/markeetox/LUPITA/actions/runs/48357640804) completed successfully; all focused steps passed, including the new bulk-inventory tests. Full Python CI [#766](https://github.com/markeetox/LUPITA/actions/runs/48357612534) also passed: 484 tests, 0 failures, 115 warnings. Earlier Python CI #765 failed only because the first test assertion expected a blank county string after normalization; the corrected test now confirms the raw source feature retains the blank string while the normalized value is `null`. Run #766 supersedes #765. The push event intentionally skipped manual extraction/build/upload steps, so the bulk inventory artifact has not yet been generated. Expected inputs are the already audited 133 FWC structure points, 644 DEP public-access points, and 24 DEP inlet-management points; verify actual artifact counts and preservation after manual dispatch. No production model, species profile, scoring, API, source configuration, or `data` branch export changed.

Design: [Coastal Structure Bulk Ingestion v1](COASTAL_STRUCTURE_BULK_INGESTION_2026-12-09.md).

## 2026-12-08 | Full CI revalidated after coastal candidate test correction

The earlier Python CI run [#746](https://github.com/markeetox/LUPITA/actions/runs/48161597355) failed during test collection because of a malformed newline in a newly edited test. The follow-up correction was validated by Python CI [#747](https://github.com/markeetox/LUPITA/actions/runs/48161757169) and [#748](https://github.com/markeetox/LUPITA/actions/runs/48161922966). Latest full CI #748 passed: **442 tests passed, 0 failed, 115 warnings**; JavaScript syntax checks, species profile audit and artifact upload also completed. The #746 failure is superseded; current test file on `main` is syntactically valid.

## 2026-12-08 | FDEP coastal inlet extraction reviewed

Manually dispatched [Coastal inlet source audit run #13](https://github.com/markeetox/LUPITA/actions/runs/48162602147) on `main` at `ff9dc407c88b7d19196c28aceba2b417f5777dbb`. The workflow completed successfully; all 15 focused tests passed, the extraction completed, and artifact `coastal-inlet-research` (ID `16220305187`) was uploaded.

The artifact contains 24 DEP Coastal Inlet Management reference points in one page. Source metadata and all source OBJECTIDs were retained; all 24 features passed Point-geometry, source-ID and WGS84 coordinate checks. County counts: Collier 8, Lee 5, Dade 4, Palm Beach 4, Broward 2 and Martin 1. Management attributes: 18 `Yes`, 6 `No`.

The requested county list in the report is descriptive metadata; the actual extraction is an envelope query, not a county-filtered query. The envelope therefore returns Collier, Lee and Martin records as well. No Monroe County feature was returned. Miami-Dade is labelled `Dade` in the DEP source. The four Dade points are Bakers Haulover Inlet, Government Cut, Norris Cut and Bear Cut; Broward points are Hillsboro Inlet and Port Everglades Entrance.

These are DEP inlet-management reference points only. They do not establish public access, fishing permission, safe access, navigation boundaries, habitat suitability, fish presence or connectivity. Keep the artifact research-only and do not feed it to production scoring or predictions.

Next: inspect the FWC Florida Fishing Pier Finder's ArcGIS item and operational service/layer schema, then extract South Florida fishing structures with original IDs and attributes. Separately identify the DEP Coastal Access Guide's raw data endpoint. Cross-check candidates with current managing-authority rules before any access record is promoted.


## 2026-12-08 | Bounded USGS ZIP member inventory added

Added `scripts/inventory_usgs_frt_zip_members.py` and extended the existing manual Biscayne GIS audit workflow to inventory the central directories of the USGS HabitatClips, 2016/2019 LidarFiles, and ProcessedTINs ZIP archives using HTTP byte ranges. The tool performs HEAD validation, requires explicit 206 responses and exact Content-Range headers, and records member paths, compressed/uncompressed sizes, CRC32, and local-header offsets. It does not download or extract member contents.

Safety limits: maximum 64 MiB per individual range and 128 MiB cumulative transfer per archive by default. Per-archive failures are recorded and do not block the GIS candidate audit. The artifact now includes `artifacts/usgs-frt-zip-inventory/zip-member-inventory.json` and a readable text inventory. The existing workflow timeout was increased from 25 to 35 minutes to allow the bounded directory requests.

Commits: inventory script `86bdfd52a9693c6c1e6b8bc2cfec73bccf9a861f`; focused tests `c5a55504d85210713d4a3a07387af0d1005e821a`; workflow integration `0d0b3862fe347f228fccd3aa34ebbc38c00de93d`; workflow test wiring `0292c5da94f08daf0c70188efad194a55cac1e43`.

**Verification pending:** the updated workflow has not yet been dispatched. Once run, inspect the three inventories, identify candidate lidar/TIN tile members, and only then fetch small header/metadata ranges or selected tiles. No raster values, Permit habitat-use claims, aggregation nodes, network edges, production inputs, scores, weights, profiles, or predictions have been changed.

## 2026-12-08 | Permit FWC geometry and USGS archive audit reviewed

Manually dispatched the existing Biscayne Bay GIS geometry audit: [run 47946717081](https://github.com/markeetox/LUPITA/actions/runs/47946717081). The workflow completed successfully and uploaded artifact [biscayne-bay-gis-review](https://github.com/markeetox/LUPITA/actions/runs/47946717081/artifacts/16117126408) (284 MB). All extraction, candidate-builder, validation, and persistence steps completed.

The FWC Permit inventory covers the published USGS lidar envelope and returned 37,673 Unified Reef Map v2.2 Level 1 polygons across 38 pages, 16 reef-zone polygons, and 10 source-map footprints. All returned polygon rings were closed and coordinates passed EPSG:4326 bounds checks. Level 1 class counts include 16,270 Coral Reef and Hardbottom, 11,419 Seagrass, 5,771 Unconsolidated Sediment, 1,921 Mangrove, and 143 Tidal Flats (Level 2 class). The overlapping reef-habitat detail view repeats the same 37,673 features and must not be added to Level 1 totals. The 10 footprints preserve contributing source provenance; they are not habitat observations. These are mapped habitat classes, not Permit use or aggregation evidence.

USGS metadata confirms historical collection windows of July 21, 2016–February 20, 2017 and November 20, 2018–March 23, 2019, 939.4 km2 reported study coverage, 1 m binning, NAD83/UTM Zone 17N source transformed to NAD83 NSRS2011, and NAVD88/GEOID12B vertical reference. HTTP HEAD checks succeeded with byte-range support for the 3.45 GB lidar ZIP, 5.29 GB processed-TIN ZIP, and 22.8 MB habitat-clips ZIP. No archive was downloaded or raster inspected. This remains historical partial coverage, not current bathymetry.

The workflow also persisted the Biscayne candidate outputs to `main` in commit `014bdd7cf854c30bada3c5bace05e2738b627698`, including 219 source-preserving FWC tidal-flat polygons in `data/spatial/biscayne-tidal-flat-patches.geojson`. Their status explicitly says mapped tidal-flat source polygon, not a named flat or current habitat. No aggregation nodes, network edges, fish-use claims, production inputs, scores, weights, or predictions were created or changed.

**Next gate:** inspect ZIP central-directory member lists using bounded range requests, starting with the small habitat-clips archive and then the large lidar/TIN archives. Select candidate raster tiles only after member inventory; inspect actual CRS, vertical datum, pixel size, nodata, acquisition epoch, tile bounds, and vertical uncertainty before extracting any depth values. Keep FWC reef polygons as a habitat sampling frame only. Permit aggregation locations and movement edges still require independent study/receiver evidence.

## 2026-12-04 | White Grunt RVC API audit expanded to 2014–2024

Expanded the research-only migrated NOAA API probe to all years 2014–2024. Per-year diagnostics now inventory the full sample SSU universe, White Grunt SSU coverage, positive SSUs, explicit zero-only SSUs, missing target rows, and invalid NUM values. Invalid values remain unknown rather than being treated as zeros. The probe also reports optional sample_year values, missing/zero rows, and mismatches against NOAA's documented calendar YEAR; sample_year is not used in SSU keys. Focused tests cover coverage, explicit-zero classification, and fail-closed invalid values. Python tests workflow #675 ([run 47398118441](https://github.com/markeetox/LUPITA/actions/runs/47398118441)) passed: 376 tests, 0 failures, 115 existing warnings; JavaScript syntax checks and the species profile audit also completed successfully. The expanded 2014–2024 NOAA download itself has not yet been dispatched. Follow-up Python tests workflow #678 ([run 47398503352](https://github.com/markeetox/LUPITA/actions/runs/47398503352)) passed with 377 tests, 0 failures, and 115 warnings.

Official NOAA metadata confirms that RVC analysis-ready files are QA/QC-completed, replicate observations are averaged at the SSU, and zero rows are added for unobserved species. NUM is abundance at a species/length/SSU level, and fractional values can result from diver-pair length-frequency processing. This establishes the general meaning of the fields but does not resolve the 2021 source-content disagreement.

Run #19 log correction: the ERDDAP extraction step's raw log shows HTTP 404 and exit code 1; the Actions job summary labels the step conclusion=success because continue-on-error is set. The artifact has no ERDDAP CSV. The legacy parent validator did not run. The migrated API probe and its tests did pass.

**Blocker:** 94 2021 SSUs are positive in the migrated API but zero-only in the prior ERDDAP extract. Their keys and dates match. The exact source-version/QA-QC difference is not established. Keep these SSUs unresolved and do not use them as validated absences. sample_year also disagrees with YEAR on some 2021 rows; use NOAA's documented calendar YEAR plus MONTH/DAY for keys, not sample_year.

Next: run the expanded 2014–2024 probe through the existing manual White Grunt RVC audit workflow; inspect year coverage and failures; retrieve the exact archived 2021 NCEI file or obtain NOAA confirmation of the migrated API revision; then adapt the research-only validator. No production source, species profile, scoring, model, factor, endpoint, or prediction output changed.

Code commits: probe 72569c85552620e57ca61e8eeca6148c8f1c751e; tests 4961e621d044363acd55d158cfd34c5c5af19011.

## 2026-12-01 | White Grunt parent retrieval run #15: diagnostic fixed; NOAA archive still times out

The fixed source diagnostic ran successfully in [White Grunt RVC audit run #15](https://github.com/markeetox/LUPITA/actions/runs/46749959377) on commit `1b8b530c5ff9ccc59e65216aebcfb126cffb94c4`. The job completed and uploaded artifact [15542428616](https://github.com/markeetox/LUPITA/actions/runs/46749959377/artifacts/15542428616), but parent validation itself failed: all HEAD/ranged-GET probes against the 2014, 2016, and 2021 NCEI CSVs and the catalogued 2016 TAR timed out at approximately 20 seconds; all three full CSV downloads also failed after three attempts. ERDDAP extraction reproduced 5,250 rows, 2,066 SSUs, 944 positive SSUs, and 1,122 zero-only candidates. The import-path issue is closed; retrieval is the remaining blocker.

Fresh source research reconfirmed NOAA InPort RVC item 8585 (updated 2026-03-04) as the official SEFSC RVC dataset record. It identifies the RVC analysis portal `https://grunt.sefsc.noaa.gov/rvc_analysis20/` as the data-download landing page and lists Jeremiah Blondeau (`jeremiah.blondeau@noaa.gov`) as data steward/point of contact. NOAA's broader RVC project record item 3803 also identifies NCEI accessions, ERDDAP, OBIS USA, and ScienceBase as possible distribution channels. These are documented routes, but no exact alternate SEFCRI parent-file endpoint or matching schema has yet been verified.

Next: inspect the documented portal through its public interface; if it does not expose the exact parent files, request the year-specific SEFCRI analysis-ready files or a stable download route from the NOAA data steward. Verify schema before running the existing validator. Details: [WHITE_GRUNT_PARENT_RETRIEVAL_RUN_2026-12-01.md](WHITE_GRUNT_PARENT_RETRIEVAL_RUN_2026-12-01.md). All 1,122 zero-only candidates remain provisional; no production/model/NOAA endpoint changes.

## 2026-12-01 | NOAA parent retrieval diagnostics added to existing White Grunt workflow

Added a bounded research-only diagnostic step to the existing `White Grunt RVC audit` workflow. It probes each official 2014, 2016, and 2021 parent CSV URL with HEAD and a 1 KiB ranged GET, recording HTTP status, response headers, final URL, elapsed time, and time to first byte. It also probes the official 2016 accession TAR distribution URL documented by NOAA InPort item 66424: `https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/accession/download/169400` (127.988 MB catalogued package).

The diagnostic is non-blocking and does not alter the existing validator, parent source URLs, retry policy, or SSU comparison. A reachable TAR is only a candidate until its contents are inspected and the exact SEFCRI analysis-ready CSV is extracted and schema-verified. The 1,122 zero-only White Grunt SSUs remain provisional. Next: run the existing workflow and inspect the new `parent-source-probe.json` artifact before deciding on any downloader or alternate-source change.

## 2026-12-01 | Named-site SST explanation language clarified

Reviewed all 20 temperature-only named-site profiles after the evidence-status/source update. The profile audit confirms 1 `sourced` (Spanish mackerel), 14 `partly_sourced`, and 5 `provisional`. The 19 partial/provisional profiles still described an eligible SST value as being within a “preferred thermal range,” which overstated what their evidence establishes. Updated only those 19 `reason_template` strings to say “within the configured temperature band.” Spanish mackerel retains its preferred-range wording because its species-specific NOAA and ASMFC references closely support the configured band.

No factor ranges or ideal intervals, source lists, value statuses/notes, weights, active flags, gates, required flags, confidence behavior, scoring, or site eligibility changed. This is explanatory copy only. Next: inspect the automatic Python CI run and confirm all 20 profile JSONs pass validation.

## 2026-12-01 | Parent validation runner test

Existing White Grunt RVC audit run [46737132153](https://github.com/markeetox/LUPITA/actions/runs/46737132153) completed on `main`. ERDDAP extraction succeeded (5,250 rows; 2,066 SSUs; 944 positive; 1,122 zero-only candidates), but all three official parent CSV downloads (2014, 2016, 2021) timed out after three attempts. The validator report is `overall_status=failed`, `successful_year_count=0`, `failed_year_count=3`. GitHub's green workflow status reflects successful job completion/artifact upload, not successful parent validation. Artifact: [white-grunt-rvc-audit](https://github.com/markeetox/LUPITA/actions/runs/46737132153/artifacts/15535368837). All 1,122 candidates remain provisional. No source URLs, validator logic, workflow, or production model changed. Details in [retrieval report](WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md).

## 2026-12-01 | White Grunt parent-file retrieval follow-up

Identified the more specific NOAA SEFSC RVC portal route `/rvc_analysis20/samples/index`, cited in a 2025 research report as the public analysis-ready dataset page. NOAA InPort item 8585 still identifies the portal homepage as the download program. Both the homepage and index route timed out in this session; no working portal download endpoint/API was verified.

Individually confirmed the three exact parent CSV records already configured in the validator: NOAA InPort 66420 (2014, 27 MB), 66430 (2016, 18 MB), and 69165 (2021, 17 MB). The 2016 accession record additionally documents a 127.988 MB TAR package, a possible alternate packaging route not yet tested. Direct CSV link opens returned web cache-miss errors; container DNS could not resolve NOAA hosts. These are retrieval-environment failures, not proof the official files are unavailable. No URL, validator, retry policy, workflow, or production model changed.

Details: [WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md](WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md). Next: test the already catalogued NCEI URLs from the existing GitHub Actions runner with transfer diagnostics; if still blocked, inspect official accession TAR/package indexes for the exact analysis-ready CSV. The 1,122 zero-only candidates remain provisional.

## 2026-12-01 | White Grunt parent SSU validation source audit

NOAA InPort confirms the official 2021 SEFCRI analysis-ready parent CSV includes year/date, PSU, station/SSU, region, species code, and NUM fields. NOAA's dataset description states that replicate samples are averaged at the Second Stage Unit and zeros are added after QA/QC. This supports the existing explicit-zero validation design, but does not itself validate any candidate: each zero-only SSU must still match the parent key and contain an explicit White Grunt zero row.

The 2021 accession also includes a PSU sampling-point text file, sampling map, SEFCRI shape files, and raw/NTOT materials. The sampling-point file is PSU-level and is not a substitute for the SSU/date-level universe. NOAA/NPS documentation identifies the SEFSC RVC analysis portal as an alternate distribution route for analysis-ready, stratum, and taxonomic data, but it timed out during this research session and its current status/direct URLs remain unverified.

The existing validator already implements the correct conservative SSU comparison. Previous NCEI download timeouts remain the blocker; no source URL, retry policy, workflow, or validation logic was changed. Details: [WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md](WHITE_GRUNT_PARENT_SSU_VALIDATION_RETRIEVAL_2026-12-01.md). Next: investigate the documented portal for direct year-specific parent-file downloads, then run the existing validator. The 1,122 zero-only candidates remain provisional. No production changes.

## 2026-12-01 | White Grunt FWC source provenance clarified

The source attribution `SE Florida NSU, v2015` on all 944 positive White Grunt SSU matches is now linked at the regional source-family level to Nova Southeastern University's `Southeast Florida Benthic Habitat Update 2015`. FWC's Source Map Footprints layer displays multiple NSU component footprint values under `SE Florida NSU (All Maps)`, explaining why the generalized polygon source string does not exactly equal an individual footprint record.

Archived metadata describes a combined regional product covering Government Cut to Hillsboro Inlet, with content dates 2002-06-01 to 2012-12-30, a 1:1,000 mapping scale, and a 0.1 ha minimum mapping unit. It references 2013 imagery, 2008 Broward LiDAR, and 2009 NOAA bathymetry. Metadata publication/update fields are mixed, so `v2015` is not treated as the survey date of every polygon. The exact assignment of each matched polygon to a particular NSU sub-footprint and per-feature acquisition dates remain unresolved.

The detailed evidence and limitations are recorded in [WHITE_GRUNT_FWC_POSITIVE_SSU_OVERLAY_2026-12-01.md](WHITE_GRUNT_FWC_POSITIVE_SSU_OVERLAY_2026-12-01.md). Next: validate the parent survey's full station/SSU universe before interpreting any of the 1,122 zero-only candidates as non-detections. No production habitat factor, score, profile, NOAA endpoint, or prediction output changed.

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

## 2026-12-01 | Research-only FWC South Florida habitat inventory prepared

Added a machine-readable source catalog at `data/spatial/fwc-south-florida-habitat-sources.json`, source/method documentation at `docs/FWC_SOUTH_FLORIDA_HABITAT_SOURCE_INVENTORY_2026-12-01.md`, and a bounded geometry extraction script at `scripts/audit_fwc_south_florida_habitat_sources.py`. The script queries FWC source footprints (layer 0), Unified Reef Map Level 0 (layer 10), Level 1 (layer 7), reef-habitat detail (layer 13), and artificial reef deployment points (layer 12) in the SEFCRI White Grunt survey envelope (25.65–27.30 N, 80.35–79.85 W). It requests EPSG:4326 geometry without client-side simplification and preserves source IDs/attributes.

The existing manual Biscayne GIS workflow now includes this research-only audit step and adds its outputs to the same review artifact. The new step is `continue-on-error` so a transient FWC service outage does not block the established Biscayne extraction and candidate QA. No additional workflow was created.

Critical distinctions: URM Level 0, Level 1, and reef-detail layers are related views, not independent evidence. Source-footprint date ranges vary by contributor; January 2025 is the integrated map release, not every polygon's survey date. Artificial reef points represent deployment events; FWC item metadata says most locations have not been independently confirmed and they are not for navigation. No production model/scoring inputs changed.

New regression checks: `tests/test_fwc_habitat_source_inventory.py`. CI runs [46731491722](https://github.com/markeetox/LUPITA/actions/runs/46731491722) and [46731499118](https://github.com/markeetox/LUPITA/actions/runs/46731499118) both passed. The actual regional feature inventory and White Grunt spatial overlay remain pending execution of the existing **Biscayne Bay GIS geometry audit** workflow.

## 2026-12-01 | Current audit state: CI green; White Grunt RVC rows inspected

Latest Python CI run [46730058369](https://github.com/markeetox/LUPITA/actions/runs/46730058369) passed the full test suite and generated the species audit. The artifact inspected all 130 profiles: 130 structurally valid, 0 model-compatibility issues, 127 classified NEEDS MODEL REBUILD and 3 NEEDS RESEARCH; 23 are temperature-only site pilots and 68 have elevated active-evidence risk. Schema validity is not scientific validation.

White Grunt's NOAA ERDDAP extract contains 5,250 rows and 2,066 SSUs (944 positive, 1,122 zero-only candidates) across 2014, 2016, 2021, 2022, and 2024. Row-level descriptive counts and caveats are documented in [WHITE_GRUNT_RVC_ROW_AUDIT_2026-12-01.md](WHITE_GRUNT_RVC_ROW_AUDIT_2026-12-01.md). Parent-file validation remains failed: the successful workflow [46703339084](https://github.com/markeetox/LUPITA/actions/runs/46703339084) uploaded a report with 0/3 years validated because NOAA parent CSV downloads timed out. Run [46709459973](https://github.com/markeetox/LUPITA/actions/runs/46709459973) extracted rows but failed its optional legacy archive probe. All 1,122 zero-only SSUs remain provisional, not absences.

Next: continue research-only FWC habitat geometry inventory and point-to-polygon comparison; do not activate factors or use candidate zeros as negative labels. No production model/scoring change was made in this audit step.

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

## 2026-12-01 | White Grunt parent validator identifier fix passed CI; expanded audit ready for dispatch

Both Python CI runs for the alphanumeric sampling-unit identifier fix completed successfully: [46682723819](https://github.com/markeetox/LUPITA/actions/runs/46682723819) and [46682748609](https://github.com/markeetox/LUPITA/actions/runs/46682748609). The parser now preserves trimmed uppercase string values for `PRIMARY_SAMPLE_UNIT` and `STATION_NR`; date components remain integer-validated. The regression test covers alphanumeric IDs.

The expanded manual workflow remains **not yet rerun**. It is triggered only by `workflow_dispatch`; the connected GitHub tools available for this session do not expose a workflow-dispatch action. The workflow is ready on `main`: [White Grunt RVC audit](https://github.com/markeetox/LUPITA/actions/workflows/white-grunt-rvc-audit.yml). Launch with the default SEFCRI / White Grunt / 2014–2024 inputs. Do not interpret CI success as parent-data validation. The actual NOAA parent comparison remains pending the manual run and artifact inspection.

No species profiles, production scoring, model behavior, or raw observation data changed.

---

## 2026-12-01 | Parent validation first-run failure and identifier fix

The first expanded manual audit, [run 46681152237](https://github.com/markeetox/LUPITA/actions/runs/46681152237), successfully completed the NOAA ERDDAP extraction but failed in the new parent validator before downloading/processing the parent files. Root cause: the consolidated data contains alphanumeric sampling-unit identifiers (first observed: PRIMARY_SAMPLE_UNIT='3001U'), while the initial validator incorrectly forced PSU and SSU identifiers to integers. Corrected the key parser to preserve trimmed, uppercase identifier strings while retaining integer parsing for date components. Added a regression test for alphanumeric PSU/SSU IDs.

Fix commits: `773047f` (identifier handling), `547a290` (regression test). Python CI runs [46682723819](https://github.com/markeetox/LUPITA/actions/runs/46682723819) and [46682748609](https://github.com/markeetox/LUPITA/actions/runs/46682748609) were queued/in progress at documentation time. The parent-data comparison has not succeeded yet. Re-run the existing manual workflow after CI passes. No production scoring or species data changed.

---

## Current verified status | 2026-12-01 | White Grunt parent zero-validation prepared

The NOAA year-specific parent analysis-ready sources have been identified for 2014, 2016, and 2021. Added a research-only validator that compares the consolidated ERDDAP White Grunt SSU keys and NUM totals against each parent file and separately classifies explicit parent zeros, missing White Grunt rows within the surveyed SSU universe, and SSUs outside that universe. The existing manual White Grunt audit workflow now downloads the three parent files and includes them plus a JSON comparison in its expiring artifact. The direct NOAA downloads could not be retrieved from this environment, so the actual parent comparison remains pending the manual Actions run.

Code: `scripts/validate_white_grunt_parent_rvc.py`; tests: `tests/test_white_grunt_parent_rvc.py`; plan: [White Grunt parent zero validation](WHITE_GRUNT_PARENT_ZERO_VALIDATION_2026-12-01.md). Python CI run [46678047282](https://github.com/markeetox/LUPITA/actions/runs/46678047282) completed successfully; the full test suite passed. The extended manual workflow is [white-grunt-rvc-audit.yml](https://github.com/markeetox/LUPITA/actions/workflows/white-grunt-rvc-audit.yml).

Important: this only checks 2014, 2016, and 2021 parent files. It does not validate 2022/2024 or the full 1,122 candidate zero-only SSUs. Keep all candidate zeros provisional. No raw fish observations, species profile, production scoring, or runtime behavior changed.

---

## Current verified status | 2026-12-01 | White Grunt RVC artifact rerun checked

Manual extraction [workflow 46675924219](https://github.com/markeetox/LUPITA/actions/runs/46675924219) succeeded. Artifact `white-grunt-rvc-audit` (ID `15502838583`, expires 2026-12-15) was downloaded and inspected. CSV row count (5,250) matches the JSON summary. Corrected summary reports 2,066 SSUs, 944 positive SSUs, 1,122 zero-only candidate SSUs, 2,640 fractional `NUM` rows, and `sum_num=3876.34` as a derived abundance value, not a literal fish total. All SSU identifiers are present. `RUGOSITY_CD` is missing for all 833 rows in 2024. The artifact is temporary; raw rows were not committed.

**Zero-only SSUs remain provisional.** NOAA's consolidated ERDDAP schema defines `NUM` and the SSU identifier fields. The SEFCRI 2012–2016 report documents the PSU/SSU sampling design. General NCRMP/RVC analysis-ready documentation says zero records are included for species not observed, but the exact zero-row construction still needs confirmation for this consolidated Florida product across all five represented survey years. Do not convert candidate zero-only SSUs into validated absences or model weights yet.

Next validation: reconcile each year's consolidated data with its parent SEFCRI analysis-ready dataset, sample/grid universe, data dictionary, and processing notes. Preserve strata and year. No production scoring/profile changes.

## Current verified status | 2026-12-01 | White Grunt NOAA RVC extraction succeeded

Manual workflow [46673362563](https://github.com/markeetox/LUPITA/actions/runs/46673362563) completed successfully and uploaded artifact `white-grunt-rvc-audit` (ID `15501946539`, expires 2026-12-15). The artifact contains 5,250 White Grunt rows from NOAA NCEI `CRCP_Reef_Fish_Surveys_Florida`, SEFCRI, query years 2014–2024. Initial audit: 2,066 SSU keys; 944 positive and 1,122 zero-only candidate SSUs (45.7% provisional positive share); years represented 2014, 2016, 2021, 2022, 2024. The exact species code is `HAE PLUM`.

Important limitations: `NUM` includes fractional values and its sum is not a literal individual-fish count under NOAA RVC processing; `sample_year` is inconsistent with `YEAR`/survey dates; all 2024 rugosity values are missing; zero-only SSUs remain provisional until matched to the NOAA sample universe. Corrected the extractor to report SSU counts, derived `sum_num`, fractional NUM rows, and year anomalies. Python CI [run 46674253737](https://github.com/markeetox/LUPITA/actions/runs/46674253737) passed **348 tests, 0 failures, 115 warnings**, with species audit and artifact upload successful. The original extraction artifact's CSV is usable for this audit, but its JSON summary predates the corrected labels; re-run the manual workflow once to regenerate the summary. See [White Grunt validation-data audit](WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md), Section 7.

Next: verify zero semantics/denominator and dataset-specific `NUM` and `sample_year` processing, then compare the 2014/2016 results with the published SEFCRI 2012–2016 report using matched denominators. Keep the adult reef pilot separate from juvenile nursery modeling. No raw observations committed and no production model/scoring/runtime changes.

## Superseded preflight record | 2026-12-01

The preflight checks confirmed the NOAA NCEI schema and fixed the ERDDAP CSV units-row parser issue. The manual-only workflow and research-only extractor were implemented and CI passed. The extraction was still pending at the time this note was written; that status is superseded by the current verified extraction and artifact audit at the top of this file.

---

# Model rebuild research update | 2026-11-30

The 20-species rebuild plan has been expanded with a second public-source pass and an explicit site-catalog compatibility issue. Latest plan: [NAMED_SITE_20_MODEL_REBUILD_PLAN_2026-11-30.md](NAMED_SITE_20_MODEL_REBUILD_PLAN_2026-11-30.md), commit [db2eecc](https://github.com/markeetox/LUPITA/commit/db2eeccb4e1955ad3f25f955e5fd20362759f5a7).

Key finding: all 20 profiles currently target only `site_kinds: ["inlet"]`, but several species' primary documented habitats are not inlets. Examples include shad river connectivity, tautog rocky/reef/wreck/shell structure, tripletail floating objects, and flatfish substrate/depth associations. The current catalog has inlet, cut, flat, and channel-bridge points, not verified reef/wreck/floating-object habitat layers. Do not broaden site kinds without defensible site geometry and biological fit.

Second source pass added evidence leads for American shad, bluefish, false albacore, spinner shark, spot, and winter flounder. White grunt and striped bass still need stronger life-stage/stock-specific habitat source review. No new factor has been activated and no numeric setting or runtime behavior changed.

Next: finish the claim-level evidence matrix for all 20, then audit site geometry and environmental layer resolution/coverage. The first implementation target should be site-level sampling of existing gridded layers with robust neighborhood statistics and explicit coverage diagnostics, not adding unsupported biological factors.
# Current model-development priority | 2026-11-30 | Rebuild 20 named-site models before expansion

The project owner approved proceeding with a rebuild of the 20 existing named-site species models, then expanding to additional species only after the first set is validated. The implementation plan is [NAMED_SITE_20_MODEL_REBUILD_PLAN_2026-11-30.md](NAMED_SITE_20_MODEL_REBUILD_PLAN_2026-11-30.md) (commit [f8ea101](https://github.com/markeetox/LUPITA/commit/f8ea101c268adfa0be37c6cac5cdf4c230c1aff9)).

Verified starting point: all 20 profiles are currently single-factor site models, with only active `sst_c` (weight 0.35, gate=true, required=true), and `site_kinds: ["inlet"]`. The site scorer supports SST, tide, light, calendar season, and a structure shortcut that returns site catalog kind. `distance_to_inlet` currently returns a placeholder 0.0 and must not be treated as a real factor. The broader pipeline already loads additional environmental layers (including bathymetry, bottom slope/curvature, habitat/structure, and currents), but named-site scoring does not yet sample those layers at site geometries. The parameter registry's list of factors is not proof of site-scorer support.

No profile factors, numerical settings, weights, gates, activation flags, or runtime behavior changed in this first planning/research pass. Next: complete evidence matrices for the remaining species and audit actual data-layer coverage/resolution at named sites; then implement site-level spatial sampling and add only evidence-backed factors. Missing inputs remain unknown, not absence. All 20 will be evaluated in shadow/holdout mode before promotion.

---

# Current verified update | 2026-11-29 | Named-site SST evidence profiles completed and audited

The uploaded handoff's proposed profile-metadata step is already complete on `main`. The 20 named-site SST profiles were updated on 2026-11-16 in two profile commits:
- First 10 profiles: [ce5fbcd](https://github.com/markeetox/LUPITA/commit/ce5fbcdcea4892b8f7056fea165908db3cb52903)
- Remaining 10 profiles: [85070d8](https://github.com/markeetox/LUPITA/commit/85070d8d4c6d65fe88dfeaf9a8d509cdd994c4b5)
- Follow-up source review and documentation: [866dc4a](https://github.com/markeetox/LUPITA/commit/866dc4a44ea3e7a2ae819bd14c77ed5b1ccd70c0)

The completed metadata state is:
- `sourced`: Spanish mackerel (1).
- `partly_sourced`: Atlantic croaker, blacktip shark, bluefish, bull shark, ladyfish, lane snapper, scup, spot, spotted seatrout, striped bass, summer flounder, weakfish, white grunt, winter flounder (14).
- `provisional`: American shad, false albacore, spinner shark, tautog, tripletail (5).
- No `needs_source` profiles remain in this 20-profile set.

Both profile-level biological `sources` and active `sst_c` factor `sources` contain species-specific references; `value_notes` distinguish occurrence, tolerance, migration, spawning, life stage, water depth, region, and model-derived evidence from actual thermal preference. All 20 profiles retain their original SST ranges, ideal intervals, weight 0.35, active=true, gate=true, and required=true. No numerical or runtime behavior was changed.

The profile commits triggered successful Python test runs:
- [43948363786](https://github.com/markeetox/LUPITA/actions/runs/43948363786)
- [43948441071](https://github.com/markeetox/LUPITA/actions/runs/43948441071)
- Final audit run [43952010312](https://github.com/markeetox/LUPITA/actions/runs/43952010312), successful; artifact `lupita-species-audit`, ID `14269085094`.

The final audit inspected all 130 species profiles: 130 parsed, zero JSON parse errors, 130 structurally valid, zero model-compatibility issues, zero validator errors. It reported 568 warnings and 123 informational findings across the full catalog, 23 temperature-only site pilots, 64 profiles with elevated active-evidence risk, and total active uncertain weight 37.4.

For the 20 named-site SST profiles specifically, all 20 remain classified `NEEDS MODEL REBUILD` because each is a one-factor temperature-only site model. The five `provisional` SST factors (American shad, false albacore, spinner shark, tautog, and tripletail) remain active gates and required inputs, each at weight 0.35; the validator flags them as elevated evidence risk. The 14 `partly_sourced` factors are flagged as partial evidence, not fully validated thermal preference. Spanish mackerel is the only profile classified as documented for its SST factor. Runtime inspection confirms the practical consequence: in `pipeline/sites.py`, a missing required SST value makes the site unscorable, while a gate factor with score <= 0 returns a gated result and excludes that site. `value_status` is diagnostic metadata; it does not automatically disable a provisional factor. Thus all five provisional gates are still operational. Simply setting one of these sole active factors to inactive is not a safe quick fix: the site scorer has no remaining factor to evaluate, and the validator reports `no_active_weight`. The remedy requires either an approved model-scope/availability decision or adding independently supported biological dimensions before changing activation. This is a model-scope/evidence warning, not a JSON or engine-compatibility failure.

**Next decision:** review the five active provisional SST gates and the temperature-only model scope before changing any numbers or runtime behavior. Do not deactivate gates, change weights/ranges/ideal intervals, or rebuild models without explicit owner approval. The full species-by-species evidence and approved metadata changes are recorded in [NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md](NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md).

---


### NOAA Table 5 denominator clarification | 2026-11-28

The primary report captions Table 5's `n` as **site sample size**, not number of individual fish. Methods say other sportfish caught in every tow were identified/measured/counted; separately, a subset of 12 stations per month from 2009 onward had all organisms under 100 mm preserved for lab identification. Do not confuse that 12-station/month collection subset with Table 5's Southern flounder `n=12`. The ERDDAP main table still has nine Southern flounder sample rows (each SpeciesCount=1) through 2016-11-12; the report covers 2004–2019. Later-year rows could explain the difference, but this is unverified. See the [NOAA report](https://repository.library.noaa.gov/view/noaa/28764/noaa_28764_DS1.pdf). No inference or model change.

## Current verified update | 2026-11-28 | NOAA workbook remains blocked

Manual acquisition [run 46168260876](https://github.com/markeetox/LUPITA/actions/runs/46168260876) succeeded on `main` at `97d1c7419d31ae2f1c8aaaa717b67cb83681aa92`; artifact ID `15272448030` (28,887,331 bytes; expires 2026-12-12). Both the standard NOAA/AOML workbook request and the browser-header fallback returned HTTP 403. The workbook is not in the artifact.

The artifact's current ERDDAP main species table contains 11,473 rows and nine exact Southern Flounder records (`Paralichthys lethostigma`), each with SpeciesCount=1. No alternate Paralichthys/flounder taxon alias was found in the full table. The ERDDAP product ends 2016-11-12; NOAA report Table 5 reports n=12 site samples for 2004–2019. This difference remains unresolved. The NOAA/AOML Data Products page still advertises an XLSX workbook, but a different verified link target has not been recovered. Do not infer the three-row difference or alter scientific behavior.

## Current verified update | 2026-11-28 | NOAA workbook retrieval

Latest manual acquisition run [46160840439](https://github.com/markeetox/LUPITA/actions/runs/46160840439) succeeded overall on main (source SHA 92491226ff379597cb50b1cfcf3b05873f355a4f; artifact ID 15269970886). NOAA ERDDAP, NPS, FWC/FIM, and Florida Museum downloads completed, but the separate NOAA/AOML June 2019 workbook request returned HTTP 403 after retries. The workbook is not in the artifact and remains unaudited.

The acquisition script now retries the same workbook URL with browser-compatible request headers and the official NOAA/AOML data-products page as Referer after the standard request fails. This is a public-source compatibility retry, not an authentication bypass. Next: manually rerun the workflow and inspect the artifact summary. If the workbook is acquired, audit it before comparing with the nine ERDDAP detections and Table 5's n=12. If it remains blocked, resolve the current official download URL or another public NOAA-hosted copy.

No scientific model, species profile, range mask, scoring, confidence, ingestion, production source, or publishing behavior changed. No raw source data were committed.

## Current verified state | 2026-11-28 (supersedes older pending notes below)

## Southern flounder Florida Bay evidence | 2026-11-28

The manual-only [South Florida Public Evidence Acquisition workflow](../actions/workflows/south-florida-public-evidence-acquisition.yml) completed successfully in run [46158258337](https://github.com/markeetox/LUPITA/actions/runs/46158258337). Artifact `south-florida-public-evidence` (ID `15268192641`, 28,887,077 bytes) contains the acquired NOAA/AOML, NPS, FWC/FIM, and Florida Museum source files and expires 2026-12-12. The full audit is documented in [FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md](FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md). Raw data remain in the artifact, not the repository.

The NOAA/AOML main Florida Bay species-sample table contains **9 exact-name Southern flounder rows**, each with SpeciesCount=1 and a unique sample key, dated 2005-11-11 through 2016-11-10. Five rows include individual lengths (72–255 mm); four lengths are missing. The 65,454-row collection-station measurement subset contains no exact-name records, but it is a distinct 12-station-per-month lab-measurement subset and is not the full survey species table.

**Unresolved NOAA discrepancy:** NOAA Technical Report OAR-AOML-48 Table 5 reports **n=12 site samples** for 2004–2019. The ERDDAP main table ends on 2016-11-12, so the nine extracted rows do not cover the full report period. A NOAA/AOML June 2019 Excel workbook is publicly linked and cited in a 2023 paper; it is now added as a separate acquisition target in the script. Its contents have not yet been audited, so the three-sample gap remains unresolved. Next: manually dispatch the acquisition workflow, inspect the workbook sheets and target rows, and reconcile unique sample keys and salinity statistics against ERDDAP and report Table 5.

The latest acquisition workflow also returned:
- NPS Everglades recreational catch: 210 exact-name candidate rows in the full catch file (205 unique interview keys, 271 fish after disposition rows are retained); fisheries-dependent catch, not standardized abundance.
- FWC/FWRI Inshore FIM SRS: 6,008 exact-name positive-catch records; public layer is filtered to positive catches and cannot provide zero-catch denominators.
- Florida Museum Ichthyology DwC-A: 221 exact-name candidates (170 Florida records; 169 with year, 1929–2024); preserved voucher occurrences, not abundance.
These source-specific findings are detailed in the research report and must remain separate evidence classes.

No species profile, range mask, scoring, confidence, ingestion, production source, or publishing behavior changed. No raw source files were committed. Preserve the distinction between positive survey detections, sample-level non-detections, fisheries-dependent catch, and museum vouchers.



## Public South Florida evidence expansion | 2026-11-27


A manual-only, read-only acquisition workflow is now implemented: [South Florida Public Evidence Acquisition](../actions/workflows/south-florida-public-evidence-acquisition.yml), using [acquire_south_florida_public_evidence.py](../blob/main/scripts/acquire_south_florida_public_evidence.py). It is designed to retrieve NPS creel CSVs, exact-name positive-catch FWC/FIM SRS records, and the current Florida Museum Darwin Core Archive, producing a 14-day artifact without committing raw data. It has **not yet been dispatched**. First-run results must be audited before any species count or spatial inference is accepted.

A new NOAA Florida Bay monitoring source materially expands the evidence base. Kelble et al. (2021), NOAA Technical Report OAR-AOML-48, Table 5 reports *Paralichthys lethostigma* at **n=12 site samples** in the 2004–2019 juvenile sportfish monitoring program, with salinity range 33.3–40.4 ppt and mean 36.7 ± 2.31 ppt. The table defines n as site sample size, not individual fish count. It does not provide event-level dates/coordinates or annual detections. This is independent positive Florida Bay survey evidence and further rejects an absolute absence claim, but it does not establish abundance or a continuous/current population. See [FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md](FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md).

The same review verified the live FWC/FWRI Inshore FIM SRS ArcGIS feature layer and its fields (deployment reference, date, coordinates, gear, scientific/common name, total count and size fields). The public GIS export is positive-catch-only (CNT>0), with 1,765,226 features reported in metadata. Its legacy time-period section ends 2016, while a 2025 process note says the export was refreshed through the most recent records; actual returned dates must resolve this conflict. No species-specific FWC record count is claimed because feature queries were not retrieved.

The NPS Everglades recreational catch-and-effort package is publicly available for 1980-01 through 2025-04, with >270,000 surveys and >4 million reported fish. Its five CSV/XML resources were identified, but CSV ingestion did not succeed in this session; no Southern flounder catch result is claimed. The current Florida Museum UF Ichthyology Darwin Core Archive endpoint was verified but not downloaded. NOAA Powell et al. (2007) Florida Bay compendium contains no Southern flounder account; because it covers selected more-abundant juvenile/small resident species, that omission is not a non-detection.

No raw FWC/NPS/Florida Museum records were ingested in this review. No profile, range mask, scoring, confidence, ingestion, production source, or publishing behavior changed. Next: retrieve NOAA event-level data if available; query/export exact *P. lethostigma* records from the FWC layer and reconcile temporal coverage; obtain and parse NPS creel CSVs; download and filter the current Florida Museum DwC-A. Keep positive catches, survey non-detections, recreational catches, and museum vouchers as separate evidence classes.

The NOAA Southern flounder extraction is complete, not pending. Workflow [46019958931](https://github.com/markeetox/LUPITA/actions/runs/46019958931) completed successfully and produced 13,703 sample records across Gulf and Southeast Fall/Spring/Summer layers. The extractor CI run [46018508487](https://github.com/markeetox/LUPITA/actions/runs/46018508487) passed 336 tests. The full extraction findings are in [NOAA_SOUTHERN_FLOUNDER_EXTRACTION_ANALYSIS_2026-11-27.md](NOAA_SOUTHERN_FLOUNDER_EXTRACTION_ANALYSIS_2026-11-27.md).

The original SEAMAP CSV archives have now been inspected and crosswalked against the NOAA Gulf point extraction. See [NOAA_SEAMAP_CROSSWALK_ANALYSIS_2026-11-27.md](NOAA_SEAMAP_CROSSWALK_ANALYSIS_2026-11-27.md). All 4,805 NOAA Gulf SampleIDs are now crosswalked to original SEAMAP station/deployment records. 4,795 match the composite key directly; ten have a NOAA SampleID cruise segment of `2001` but independently match vessel 35, station numbers 12–18 and 20–22, and SEAMAP cruise `2101` in 2021. All 4,805 agree on survey year and exact depth, and their NOAA points match SEAMAP tow midpoints within 69.5 m. All 277 positive NOAA WTCPUE samples have matching Southern flounder BGS records; all 4,528 zero-CPUE samples have other-taxa catch records but no Southern flounder BGS record. The ten identifier discrepancies are documented, not silently rewritten. The 572 samples south of 26°N, including 73 shallow eastern samples, have recorded shrimp-trawl effort and other-species catch context. This strengthens sample-level no-catch evidence only; it does not support an absence polygon or estuary-wide exclusion.

A further check of the official FWC/FWRI 2021 and 2023 FIM annual reports independently confirms Florida Bay FIM sampling ran from 1993–1997 and is not among the later routine monitoring areas. The 2023 bibliography identifies the original 1994, 1996, and 1997 annual data summary reports (published 1995, 1997, and 1998); these are now specific archival retrieval targets. They do not publish the needed Southern flounder sample-level zero-catch table. Updated analysis: [FLORIDA_BAY_FIM_EFFORT_REVIEW_2026-11-27.md](FLORIDA_BAY_FIM_EFFORT_REVIEW_2026-11-27.md).

The next evidence tasks are to ask the NOAA/SEAMAP data steward why the ten 2021 NOAA SampleIDs encode cruise `2001` instead of `2101`; obtain the formal HAULVALUE codebook and resolve conflicting G-coded comments; ask about the single 56-minute 2024 tow despite the documented 30-minute standard; and request full Florida Museum specimen records/label images plus the original FWC/FMRI Florida Bay 1994–1997 sample-level records. See [FLORIDA_BAY_FIM_EFFORT_REVIEW_2026-11-27.md](FLORIDA_BAY_FIM_EFFORT_REVIEW_2026-11-27.md) for the survey-design review, data limitations, and exact request fields. The Florida Museum's complete-record contact is Collection Manager Rob Robins (rhrobins@flmnh.ufl.edu). A new review found a 2019 FWC/FWRI paper reporting 2,636 fixed-station samples (1,367 seine, 1,269 trawl) and 1997 SRS effort of 130 seine plus 140 trawl sets, but it does not publish Southern flounder catch records. The public statewide FWC GIS export is filtered to CNT > 0, so it cannot independently verify zero-catch samples. Request raw records, including zero-catch and invalid samples, from FIM. Historical occurrences and survey non-detections must remain separate evidence classes. No model/profile/mask/scoring/production changes are approved or made.

Historical sections below are retained as project history. Any earlier statement that the extraction workflow was awaiting dispatch or that no observations had been downloaded is superseded by the verified run and analysis above.



### Latest CI and NOAA extraction status | 2026-11-27

The latest extractor CI run [46018508487](https://github.com/markeetox/LUPITA/actions/runs/46018508487) completed successfully: **336 passed, 0 failed** (115 warnings), including map-client JavaScript syntax checks and species audit/artifact steps. The manual NOAA extraction workflow [46019958931](https://github.com/markeetox/LUPITA/actions/runs/46019958931) also completed successfully; 13,703 target sample records were downloaded and audited. See [NOAA_SOUTHERN_FLOUNDER_EXTRACTION_ANALYSIS_2026-11-27.md](NOAA_SOUTHERN_FLOUNDER_EXTRACTION_ANALYSIS_2026-11-27.md).

### CI correction and latest verification state | 2026-11-27

The first CI attempt on the initial extractor failed one new test because the generic profile alias "flounder" was included in matching. Fixed by excluding one-word aliases, adding compound common/scientific-name handling, and adding distinct-query pagination without assuming an ObjectID field. The corrected run `46018358533` passed **335 tests, 0 failures**; species audit and artifact steps also completed successfully. The latest run includes one additional compound-name test and subsequent no-match diagnostic preservation; it was still in progress at last inspection. Latest extractor hardening commit: `848ad0fbcbd375742da8dbcad7637bfaa72226c2`.

The manual NOAA extraction workflow has not yet been dispatched, so no NOAA target observations have been downloaded. Use the workflow link above to run it after the latest CI finishes.
## NOAA Southern flounder extraction workflow | implemented, awaiting first run | 2026-11-27

Added a read-only extractor (`scripts/extract_noaa_southern_flounder.py`), unit tests (`tests/test_noaa_dismap_extractor.py`), and manual GitHub Actions workflow (`.github/workflows/noaa-southern-flounder-extraction.yml`). It reads the accepted common/scientific name from the existing Southern flounder profile, discovers actual values in NOAA's species/name fields, and uses exact full-name matching. Generic "flounder" matching is intentionally excluded. No separate species-filter table was identified in the repository tree; the species profile is the canonical target.

The extractor writes target observation CSVs, same-SampleID context CSVs, and a JSON summary by source/season/year/stratum, including coordinate/depth/WTCPUE completeness. Same-SampleID context is not treated as a complete effort record or verified non-detection. The workflow uploads results as a 14-day artifact; it does not commit raw data. No mask, scoring, profile, confidence, ingestion, production or publication behavior changed.

Manual workflow: https://github.com/markeetox/LUPITA/actions/workflows/noaa-southern-flounder-extraction.yml

Python CI was triggered and remained in progress at this status update (runs 46018349544 and 46018358533). The new extraction workflow has not yet been manually run; actual NOAA species records/counts remain unknown. Next: confirm CI, manually run the extraction workflow, inspect the artifact and resolve whether separate survey-effort/non-detection records can be obtained.
## Southern flounder survey evidence and public point-layer discovery | 2026-11-27

NOAA Fisheries' June 2026 DisMAP technical report lists Paralichthys lethostigma in the Gulf of Mexico and Southeast U.S. Shelf Fall, Spring, and Summer survey products. The report documents survey-year and stratum filtering, including Gulf years retained from 2010 onward with 2022 dropped, and Southeast seasonal series from 1989–2025 with season-specific exclusions/stratum-coverage thresholds. The report's inclusion rules are based on catch frequency (at least 5% of tows in required proportions of years); they do not define native occupancy limits.

Identified NOAA InPort 69743, Survey Catch-per-unit-effort CURRENT, as the correct public point-level source. It links current ArcGIS Feature Services for Gulf of Mexico and Southeast Fall, Spring, and Summer sample locations. Their schemas expose sample ID, year/time, species identifiers/names, WTCPUE, stratum, latitude, longitude, depth, and point geometry. The separate DisMAP Indicators service contains summary metrics, not the tow-level point records. The NOAA point-data metadata declares CC0-1.0. The ArcGIS query endpoints could not be retrieved through this session, so no species-specific point counts or observations have yet been downloaded.

The DisMAP interpolation uses a 200 km IDW search radius with 10–15 sample sites, a five-year temporal window, and 2 km grid cells. Therefore its interpolated surfaces must not be used as hard occupancy polygons. The portal also labels the Species Persistence module as a preliminary pilot. Florida Museum's current IPT resource reports 241,689 occurrence records under CC-BY-NC 4.0, but no archive records have yet been acquired.

Details and source links are recorded in the species geographic mask design review. No raw data, profile, mask, scorer, scoring factor, gate, confidence, ingestion, or production behavior changed. Next: query the four NOAA point layers, resolve the Species string value against the current Species Filter table, retrieve tow-effort/sample footprints, and audit actual Southern flounder observations by region/season/year/stratum before any geometry is proposed.

## Species-specific geographic mask design review | research complete, geometry still gated | 2026-11-25

Reviewed authoritative and agency sources for Southern flounder and white sturgeon and documented the evidence and spatial-mask requirements in [SPECIES_GEOGRAPHIC_MASK_DESIGN_REVIEW_2026-11-25.md](SPECIES_GEOGRAPHIC_MASK_DESIGN_REVIEW_2026-11-25.md), commit `8c08aabb032386b2c9cad169e49059a8c23490b8`.

Southern flounder: SCDNR and USGS NAS support a discontinuous Florida range (Atlantic occurrence to the Loxahatchee/Jupiter Inlet area, a gap south and around the peninsula tip, and a separate Caloosahatchee Estuary/Gulf occurrence). Seafood Watch 2023 repeats the gap but is not an independent geospatial dataset. FWC supplies habitat context but no polygon; Florida Museum's broad Florida distribution summary requires reconciliation against underlying georeferenced records; the 2021 NC FMP supports distinct Atlantic/Gulf population contexts. No source reviewed supplies a ready-to-use authoritative coastal occupancy polygon. Do not infer coordinates from named endpoints or turn occurrence-point convex hulls into occupancy boundaries.

White sturgeon: CDFW, CA Marine Species Portal and WDFW describe a broad coastal range but dominant riverine/estuarine use and only occasional open-coast movements. The current SST/ETOPO marine grid lacks river flow, channel hydraulics and estuary habitat. A geographic mask alone would not correct this model-domain mismatch. Evaluate exclusion from the marine-grid product versus a separately designed river/estuary model; no deactivation or catalog change made.

Documented future mask requirements: optional/backward-compatible, versioned WGS84 geometry with provenance, multiple disjoint polygons and holes, explicit edge semantics, synthetic tests, before/after eligible-cell audit, and no change to scoring factors/weights/gates/confidence. No profile, scorer, data-source, ingestion, or publication behavior changed. Browser smoke test passing was user-reported; the exact run/artifacts have not yet been independently inspected in this update.

## Live frontend browser QA | no-favorable-areas assertion scope corrected | 2026-11-25

Manual run [45707532332](https://github.com/markeetox/LUPITA/actions/runs/45707532332) again completed Chromium installation and reached the Gopher rockfish no-favorable-areas check in both desktop and mobile contexts. The test still timed out because it searched only inside `#opportunityContent`, but the live UI renders the status in the separate **Target Predictions** panel. The screenshots show the expected message, “Gopher rockfish: No favorable areas right now,” while the modeled-opportunities panel separately reports no modeled areas for that species in the selected region. No uncaught browser errors or failed API-v1 responses were recorded. Updated the smoke test to assert the species name and no-favorable-areas status against rendered page text, rather than the wrong component. Test-only correction; no frontend application or scientific model behavior changed. Browser QA remains pending until a full desktop/mobile run passes and its screenshots are reviewed.

## Live frontend browser QA | no-favorable-areas assertion corrected | 2026-11-25

Manual run [45704137281](https://github.com/markeetox/LUPITA/actions/runs/45704137281) completed Chromium installation and the Spanish mackerel opportunity checks in both desktop and mobile contexts. The map-distance refresh and opportunity detail-sheet checks also completed, as evidenced by the uploaded opportunity and detail screenshots. The final Gopher rockfish check timed out because the test required the exact sentence "No favorable areas in the current snapshot for: Gopher rockfish", while the live UI reports "Gopher rockfish: No favorable areas right now." Failure screenshots show the species selected and the no-favorable-areas message displayed. No uncaught browser errors or failed API-v1 responses were recorded. Updated the assertion to require both the species name and the no-favorable-areas meaning, case-insensitively, without prescribing exact copy. Test-only correction; no app or scientific model behavior changed. Browser QA remains pending until another full run passes and its screenshots are reviewed.

## Live frontend browser QA | case-sensitive assertion corrected | 2026-11-25

Manual run [45703423878](https://github.com/markeetox/LUPITA/actions/runs/45703423878) installed Chromium and reached the public site at desktop and mobile sizes. Both contexts displayed the Spanish mackerel modeled-opportunities heading and cards. The smoke test nevertheless failed because it compared the rendered species name case-sensitively against title case, while the UI heading is uppercase. Screenshots confirm the species label and opportunity cards are present. No uncaught browser errors or failed API-v1 responses were recorded. Updated the test to compare the species name case-insensitively. This is a test-harness correction only; no frontend application behavior or scientific model behavior changed. Browser QA remains pending until the next full desktop/mobile run passes and its screenshots are reviewed.

## Live frontend browser QA harness | 2026-11-22

**Status:** implemented on `main`; manual execution pending.

Added `scripts/frontend_live_smoke.mjs` and `.github/workflows/frontend-live-smoke.yml`. The workflow installs pinned Playwright 1.55.0 and Chromium, then exercises the public LUPITA site in desktop (1440×1000) and mobile (390×844) contexts. It verifies:
- at least 100 species checkboxes load from the published catalog;
- selecting Spanish mackerel returns 1–3 modeled opportunity cards;
- cards show habitat-match score, model confidence and measured buoy input attached at prediction time;
- selecting a card opens the existing species/area detail sheet;
- Gopher rockfish is reported as having no favorable areas;
- the mobile control sheet remains within the viewport and has vertical scrolling; opportunity distances change after map panning;
- no uncaught browser errors or failed API-v1 requests occur.

Separate opportunity, area-detail and final-state screenshots plus a JSON report upload as `lupita-frontend-live-smoke` with 14-day retention, including failure screenshots when possible. Python CI triggers when the smoke script changes and syntax-checks it. The workflow is manual-only and defaults to `https://lupita.fuglymon.com`; it has not yet been dispatched. The Python CI workflow now syntax-checks the smoke script in addition to the map client and data adapter. Follow-up CI [45037948643](https://github.com/markeetox/LUPITA/actions/runs/45037948643) passed all three JavaScript syntax checks and **329 Python tests, 0 failures**. The live-browser workflow itself remains unrun. The final smoke-test assertion and UI disclaimer changes triggered Python CI run [45038221665](https://github.com/markeetox/LUPITA/actions/runs/45038221665); JavaScript syntax checks have passed, but the Python test job was still in progress at the last check.

Commits: browser script `365a8616324010204200f8d880b487407ac7b197`; workflow `4662991784fd5405a2ee7246223fed5f00f68626`; workflow expression fix `b77303d62115d1a129830c2829a9dab1674b96f2`; panning assertion `1b609964dd21d79eca013b06ad2828130a809d9f`; view screenshots `65b5652b1671b1d34aa40a3687723b8ae0ef3d40`; CI syntax check `de09ff09161cdae1e2b62a6ad05d170995f7f855`; CI path trigger `a8aba194f3dedbfc7aa18e121631d7941ce1346f`.

No production frontend, species, scoring, source, or ingestion behavior was changed by this QA harness.

---

## Species-conditioned opportunity shortlist and API v1 fallback | 2026-11-22

**Status:** implemented on `main`; Vercel reports a successful deployment for latest web commit `77b92b3603a11f1d3eb741655f17aa0321c7e70f`. Python CI run [45037594236](https://github.com/markeetox/LUPITA/actions/runs/45037594236) completed successfully: inline map-client and standalone adapter JavaScript syntax checks passed; **329 Python tests passed, 0 failed, 115 warnings**; the species audit artifact was generated. The audit found 130 structurally valid profiles, 0 model-compatibility issues, and 130 still needing research or model rebuilding.

### Why this was needed
The published `data` branch currently has an empty legacy root `fish.json`, while `api/v1/index.json` is populated with 130 species, 125 species with modeled areas, 5 with no favorable areas, and 960 mapped areas. The previous map client depended on `fish.json`, so it could load the catalog and buoy panel but could not reliably populate modeled fishing areas from the current published API. The UI now falls back to the versioned API rather than inventing a sample dataset.

### Implementation
- Added `web/lupita-data-adapter.js` to normalize API-v1 species detail records into the map client's spot shape and rank areas by model score, then distance for ties.
- Added lazy loading: the client fetches `api/v1/index.json` once, then retrieves only the detail files for selected species. It caches details in memory for the current page session.
- Added a **Modeled opportunities** panel with up to three highest habitat-match areas per selected species in the active region. Each card shows habitat-match percentage, model confidence, distance from map center, declared profile-evidence labels, and any measured buoy input/station observation time attached to that prediction.
- Selecting a card opens the existing map detail sheet and centers the map on the area. Nearby buoy conditions continue to update from the current map center.
- The UI does not recalculate or alter scores. The opportunity panel explicitly states that habitat match is not catch probability, and that measured inputs shown on a prediction are from prediction time while current nearby buoy readings are displayed separately. Measured buoy context at prediction time remains distinct from current nearby station readings and from modeled environmental layers. Opportunity distances refresh after map panning; the top control sheet is height-constrained and scrollable on smaller screens; API detail requests are limited to batches of eight to avoid a 130-request burst in Nola Mode.
- Added `tests/test_frontend_opportunity_adapter.py` covering API-v1 normalization, invalid coordinates, species scoping, score ranking and distance tie-breaking. CI now syntax-checks the standalone adapter as well as the inline map client.

Commits: adapter `805535ae01f7e5d5bd2b967aa65624cbdc101d83`; adapter tests `f06a44db267bb95eaec68f2899e86381fe65fa6e`; UI integration `11566d3090aa1bdf95aca55d9432a1b490d9e41c`; robustness follow-up `c0059d7851a154055dce2f6f474cbde025087ea2`; CI adapter syntax check `0b2fa1be968a823dacf69990526a52daf04f6a53`.

No species biology, factor values, scoring weights, gates, confidence calculations, production source settings or pipeline behavior changed. Node smoke checks and the full GitHub CI passed. Desktop/mobile interaction QA remains the outstanding acceptance check. Workflow: [Python tests](https://github.com/markeetox/LUPITA/actions/workflows/python-tests.yml).

---

## Front-end results and model transparency | 2026-11-22

**Status:** first user-facing diagnostics and explainability batch committed to `main`; latest frontend commit `85bcbccb50cc4e4286414f07c973db257642f2e3` deployed successfully through Vercel. Python CI run [45035145928](https://github.com/markeetox/LUPITA/actions/runs/45035145928) completed successfully: inline map-client JavaScript syntax check passed, **326 Python tests passed, 0 failed, 115 warnings**, and the species audit artifact was generated.

### Front-end changes
- `web/index.html` now has a collapsible **Data health** panel using the published `latest.json` diagnostics.
- The panel reports prediction snapshot freshness, total mapped areas, species with areas, SST/chlorophyll/HF Radar freshness and coverage, ETOPO depth coverage, FWC habitat mapping, and reef-structure inventory.
- Overall prediction status now distinguishes a successful but degraded refresh from a healthy refresh and from last-known-good predictions.
- The hardcoded fabricated `SAMPLE` species/spot fallback has been removed. If live prediction data cannot load, the page reports that predictions are unavailable instead of showing invented fishing locations.
- Added a **South Florida & Florida Keys** region (24.0–28.5°N, 83.5–78.0°W) and made it the first-visit default. Previously saved region choices remain respected; the wider regional and all-coasts views remain available.
- Added a **Nearby conditions** panel sourced from the published `latest.json` buoy observations. It ranks reporting stations by haversine distance from the current map center, displays water temperature in °C/°F, wind/direction/gust, wave height in metres/feet, station distance, and separate observation ages. It refreshes when the map view changes; selecting a station opens its existing detailed buoy view. Missing fields remain unavailable rather than estimated. It does not request precise device location.
- Selecting a mapped area now exposes active factor match scores, configured weights, declared evidence statuses, profile notes, listed source links, input coverage, and confidence limitations.
- The score badge explicitly labels the percentage as habitat match and says it is not catch probability. Evidence tags are described as profile assessments; source links are not treated as proof of the exact numeric claim.
- `.github/workflows/python-tests.yml` now checks the inline map-client JavaScript with `node --check` and runs when `web/**` changes.

### Published snapshot inspected before the UI change
Source: `data/api/v1/index.json` and `data/latest.json`, generated **2026-11-22 11:06:59 UTC**.
- 130 species catalog entries.
- 125 species with at least one modeled area; 5 report no favorable areas.
- 960 modeled areas across the current snapshot.
- Pipeline health: **degraded**, with no critical issues and a refreshed prediction snapshot.
- SST: 50.1 hours old, delayed; 55.2% aligned grid validity.
- Chlorophyll: 167.1 hours old, stale; 21.6% aligned grid validity.
- NOAA HF Radar: 8.1 hours old, fresh; 152 of 10,101 cells in the local query grid (1.5%) have valid aligned vectors. Freshness does not imply broad coverage.
- ETOPO: static, 53.2% sampled depth coverage; broad regional context, not reef-scale navigation data.
- FWC habitat: 49,903 source features and 514 mapped cells in the local query area.
- Reef structure: 4,548 artificial reef records and 25,362 natural reef polygons.

These counts describe the published model output and input inventory, not validated catch performance. No Copernicus bottom-temperature research data, NOAA validation artifacts, species factor ranges, scoring weights, gates, or production ingestion settings were changed in this front-end batch.

### Next
1. Inspect the deployed map at desktop and mobile sizes, including the diagnostics popover and a selected-area factor breakdown.
2. Improve the selected-area panel based on real device use and verify long evidence notes/source lists remain readable.
3. **Completed:** nearby-conditions overview now uses published buoy observations, distance from map center, and explicit observation ages. Next, test the panel at desktop/mobile sizes and improve the view based on actual use.
4. Continue independent Copernicus validation separately; do not expose exploratory bottom-temperature results as production inputs before validation.

---



## Actual pinned parser attempt blocked by NCEI delivery outage | 2026-11-19

GitHub Actions run [44531684748](https://github.com/markeetox/LUPITA/actions/runs/44531684748) successfully checked out the repository and installed the exact pinned IQuOD wodpy commit 116480b257a227ce38281d3836c40812246e5156 (package wodpy==2.0.0b0; the built wheel hash is omitted because the commit pin is the stable provenance identifier). The run failed at the NOAA WODSelect GLD download: NCEI returned HTTP 503 on all retry attempts. Consequently the ETOPO artifact download, actual parsing, join, and comparison steps were skipped. No parser parity result exists yet.

NCEI's public Alerts page currently reports WODSelect performance issues (Nov 5–7, 2026) and broader data-access delays through Nov 30 associated with its cloud migration, including intermittent degraded order-fulfillment services. This is consistent with the observed service-side failure but does not prove the specific cause of this 503. Sources: https://www.ncei.noaa.gov/alerts and https://www.ncei.noaa.gov/access.

Next: retry the same exact GLD download after NCEI service recovery, preserving the expected source SHA-256 c75b110c4eba09c0a55aed34cf31d12f2693d3053fad09216d2794ff370fb0e3. Do not replace the requested GLD archive with a different dataset or accept the preliminary parser transcription as parity. The pinned parser installation is now verified; the real archive execution remains blocked solely at source delivery. No production behavior changed.


## Actual parser run: package installed; NOAA output endpoint unavailable from runner | 2026-11-19

The first actual-run attempt, [run 44531684748](https://github.com/markeetox/LUPITA/actions/runs/44531684748), installed the exact pinned IQuOD `wodpy` commit successfully, but NOAA's WODSelect output URL returned HTTP 503 on all download retries. A second attempt confirmed the same response. This does not prove the file expired; the user-submitted WODSelect files were still within the stated 72-hour availability window at the time. The actual GLD archive remains available in the ChatGPT working upload, but the GitHub runner cannot directly access that session-local file.

Prepared a controlled fallback branch `research-wod-gld-input-20261119` from `main`. Its workflow copy listens only for the original GLD gzip being uploaded to `research-inputs/ocldb1794949360.1820758.GLD.gz`, then verifies the expected source SHA-256 `c75b110c4eba09c0a55aed34cf31d12f2693d3053fad09216d2794ff370fb0e3`, downloads the exact ETOPO artifact, runs the installed pinned parser, and uploads the join output. The branch is temporary and must be deleted after the run and results are captured. Upload page: `https://github.com/markeetox/LUPITA/upload/research-wod-gld-input-20261119/research-inputs`.

The `main` workflow remains manual-only; no production data or prediction behavior changed. Full parser parity remains pending until the original archive is available to the GitHub runner and the resulting CSV can be compared with the preliminary local join.


## Alternate NOAA profile inventory route identified | 2026-11-19

Rather than repeatedly retrying the WODSelect GLD output URL during the current NCEI access disruption, a parallel GTSPP inventory route has been documented in [NOAA_GTSPP_REGIONAL_INVENTORY_PLAN_2026-11-19.md](NOAA_GTSPP_REGIONAL_INVENTORY_PLAN_2026-11-19.md). NCEI's GTSPP query interface supports regional boxes, a 1990-present date range, Best Copy / Real Time / Delayed modes, data-type selection, station counts, DBID lists, and downloadable data. NCEI describes Best Copy as a curated archive that can replace real-time lower-resolution records with delayed-mode full-resolution CTD/XBT or fully processed QC submissions.

The GTSPP query page was reachable during reconnaissance, but no query has yet been submitted and no counts or files have been retrieved. GTSPP is a parallel candidate source, not a substitute proven equivalent to the original WODSelect GLD extraction. Overlap with WOD and other archives must be deduplicated before counting independent observations. The four candidate regional boxes and query protocol are recorded in the new plan. NCEI currently reports cloud-migration access delays and intermittent degraded order fulfillment.

Next: obtain regional GTSPP Best Copy station counts, beginning with South Florida to establish comparability, then Gulf, Atlantic, and Pacific. Capture exact data-type selections and query receipts. Download only after the station inventory is understood. Keep the preliminary South Florida GLD-to-ETOPO join unverified against the installed parser until exact parser parity is completed. No production behavior changed.


## GTSPP interface unavailable; IOOS Glider DAC alternative identified | 2026-11-19

The user attempted the GTSPP regional query interface and received Service Unavailable. NCEI's Alerts page currently reports intermittent degraded order fulfillment during its cloud migration, and the NCEI Access page warns that many access portals/data folders are unavailable. No GTSPP station count or data file was obtained. Do not keep retrying the interactive form while the service notice remains active.

A separate IOOS National Glider DAC route has been investigated. Its ERDDAP and THREDDS catalogs distribute measured glider profiles outside the GTSPP query interface. A candidate University of South Florida/GCOOS deployment, `usf-sam-20240216T0000`, has metadata coverage 2024-02-16 to 2024-03-15, 27.588–28.039°N, -84.567 to -83.122°W, and maximum observed depth 140.68 m. It is in the Gulf of Mexico but outside the existing Copernicus Gulf pilot box; treat it as a possible separate West Florida shelf/slope stratum only. Its per-profile bottom separation and QARTOD flags have not yet been inspected. No glider data have been downloaded or paired to Copernicus.

Protocol: [IOOS_GLIDER_DAC_REGIONAL_INVENTORY_PLAN_2026-11-19.md](IOOS_GLIDER_DAC_REGIONAL_INVENTORY_PLAN_2026-11-19.md). No production behavior changed.


The USF Sam dataset metadata was inspected more deeply. Temperature is measured CTD data in Celsius (accuracy 0.004°C; precision/resolution 0.001°C). Depth is calculated from the CTD m_depth sensor, positive down in metres, referenced to sea surface (accuracy 0.01 m). Pressure is measured in bar; metadata says the alias is multiplied by 10 to convert bar to dbar. Both profile-level coordinates/time and point-level precise_lat/precise_lon/precise_time are described as calculated/interpolated, not raw direct observations. Temperature QARTOD primary flag values are PASS=1, NOT_EVALUATED=2, SUSPECT=3, FAIL=4, MISSING=9; metadata range is 1–4, but actual observation counts by flag are not yet retrieved. No actual profile rows downloaded or paired.


## IOOS USF Sam raw profile inventory workflow added | 2026-11-19

Added manual-only research workflow `.github/workflows/ioos-usf-sam-profile-inventory.yml` and script `scripts/download_ioos_glider_profile_inventory.py`. It discovers the dataset variables from live ERDDAP metadata, downloads the raw observation CSV including all available temperature/pressure/depth/location QARTOD fields, and produces a JSON summary with row counts, distinct profile IDs, WMO IDs, missingness, and QC flag counts. Artifact: `ioos-usf-sam-profile-inventory`.

Four focused tests were added for member listing without payload reads, strict Content-Range validation, cumulative-budget enforcement, and single-range limits. The workflow has not yet been dispatched, so those tests have not yet run in Actions. Actual rows and QC counts are not yet retrieved. No ETOPO join, Copernicus pairing, or production behavior change.



## IOOS inventory workflow failure diagnosed and parser fix committed | 2026-11-19

The first manual IOOS inventory run [44534528629](https://github.com/markeetox/LUPITA/actions/runs/44534528629) failed in the downloader before requesting observations. The script looked for compact CSV dictionary keys `rowName` and `variableName`, but ERDDAP's standard `info/{dataset}/index.csv` format uses headers `Row Type` and `Variable Name`. The resulting empty variable list caused the required-variable check to fail. This is a script parsing bug, not evidence of missing dataset variables or a failed observation download.

Fixed `scripts/download_ioos_glider_profile_inventory.py` to normalize ERDDAP metadata headers and support both standard and compact variants. Added `tests/test_ioos_glider_profile_inventory.py` covering standard headers, legacy headers, invalid headers, and empty responses. The changes are on main; automated Python CI will validate them. The inventory has not yet been rerun, and no observation rows or QC counts have been retrieved. No ETOPO/Copernicus analysis or production behavior changed.

The ERDDAP header correction and new parser tests passed full Python CI in runs [44534825300](https://github.com/markeetox/LUPITA/actions/runs/44534825300) and [44534837360](https://github.com/markeetox/LUPITA/actions/runs/44534837360). This confirms the parser behavior against fixtures, not the live dataset or observation download. Next step is a fresh manual dispatch of the IOOS inventory workflow. No data/QC results exist yet.

## IOOS inventory second failure diagnosed; CSVp header fix committed | 2026-11-19

The second manual run [44535135692](https://github.com/markeetox/LUPITA/actions/runs/44535135692) passed metadata discovery and downloaded the ERDDAP observation response, then failed because the script expected the literal header `temperature`. ERDDAP `.csvp` uses `variable (units)` headers, e.g. `temperature (degree_C)`, as documented at https://www.ncei.noaa.gov/erddap/tabledap/documentation.html. The downloaded response was not uploaded because the workflow stopped before the artifact step. No observations/QC counts have been inventoried yet.

Committed a normalizer that strips unit annotations only for in-memory column keys while preserving the original downloaded CSV unchanged. Added unit tests for CSVp headers with and without units. Await Python CI, then rerun the manual inventory. No ETOPO/Copernicus analysis or production behavior changed.

The CSVp header normalizer and unit tests passed Python CI in [44535325946](https://github.com/markeetox/LUPITA/actions/runs/44535325946) and [44535361351](https://github.com/markeetox/LUPITA/actions/runs/44535361351). This validates the parser against fixtures, not the live data download. The IOOS inventory workflow is ready for another manual run; no observation/QC results exist yet.

## IOOS USF Sam first live inventory completed | 2026-11-20

Successful run [44737352618](https://github.com/markeetox/LUPITA/actions/runs/44737352618); artifact [ioos-usf-sam-profile-inventory](https://github.com/markeetox/LUPITA/actions/runs/44737352618/artifacts/14628762755), ID 14628762755. Artifact includes raw observations, dataset metadata, and JSON summary.

Results: 201,645 total ERDDAP rows; 2,387 unique profiles; 72,426 rows with temperature/depth/pressure; all 2,387 profiles have some temperature-bearing observations. Temperature 16.8621–21.7797 °C; depth 0.5761–140.6833 m; pressure 0.58–141.67 bar. Period 2024-02-16T16:23:37Z to 2024-03-15T10:52:41Z. Temperature primary QARTOD: 72,382 PASS, 43 SUSPECT, 1 FAIL. Temperature spike flag has only 9,954 PASS, 4,774 NOT_EVALUATED, 18 SUSPECT, 1 FAIL; 57,679 temperature rows have no spike flag. Do not treat missing or NOT_EVALUATED as PASS.

Per-profile maximum depth median 35.09 m, 90th percentile 59.42 m, 95th percentile 68.83 m, maximum 140.68 m. Therefore maximum deployment depth does not establish typical near-bottom coverage. 129,219 of the 201,645 ERDDAP rows contain no temperature/depth/pressure; keep total table rows separate from usable observations.

Next: export ETOPO 2022 30-arc-second bathymetry for the actual glider footprint, join observations with coordinate provenance, calculate per-profile bottom separation and sensitivity bands. No Copernicus pairing, accuracy claim, or production behavior change yet. Full protocol/results: [IOOS_GLIDER_DAC_REGIONAL_INVENTORY_PLAN_2026-11-19.md](IOOS_GLIDER_DAC_REGIONAL_INVENTORY_PLAN_2026-11-19.md).

## IOOS USF Sam depth-distribution and pressure-metadata screening | 2026-11-20

A second pass over the raw artifact from [run 44737352618](https://github.com/markeetox/LUPITA/actions/runs/44737352618) found that profile maximum depth is highly uneven: 512/2,387 profiles reach at least 50 m; 112 reach 75 m; 52 reach 100 m; 10 reach 125 m; and 4 reach 140 m. These are maximum-depth counts only, not bottom-proximity counts. No seabed separation can be inferred without local bathymetry.

A pressure metadata inconsistency must be resolved before using pressure: observed values span 0.58–141.67, but ERDDAP labels units as bar while its comment says the variable is multiplied by 10 to convert from bar to dbar. Values near 141 at depths near 140 m appear dbar-like, but that is not enough to override source metadata. Preserve the original values; do not use pressure for the ETOPO join until source-sensor units/transformation are verified. Use the separate depth variable, documented as calculated from CTD m_depth, as the candidate depth coordinate.

ETOPO join caveat: ETOPO 2022 30-arc-second z is height positive up with EGM2008 vertical CRS, while glider depth is sea-surface referenced. Bottom separation is therefore a preliminary screening estimate unless vertical-datum equivalence is established. Keep negative separations visible. Point coordinates are interpolated estimates. No Copernicus pairing, accuracy claim, or production change.

## IOOS USF Sam ETOPO screening workflow implemented | 2026-11-20

Added `scripts/join_ioos_glider_etopo.py`, manual workflow `.github/workflows/ioos-usf-sam-etopo-screening.yml`, and tests `tests/test_join_ioos_glider_etopo.py`. The workflow takes inventory run ID `44737352618`, downloads its artifact, requests a NOAA NCEI ETOPO 2022 30-arc-second subset for the actual glider footprint, and creates per-observation nearest-cell bathymetry joins, a per-profile signed-separation CSV, and a JSON sensitivity summary. It preserves signed bottom separation, negative values, QC, interpolated coordinate provenance, and grid-center offsets. Pressure is excluded pending source-unit resolution. The live workflow succeeded in [run 44740669528](https://github.com/markeetox/LUPITA/actions/runs/44740669528), artifact 14631270203. It joined 201,645 coordinate-bearing rows from 2,387 profiles; all mapped to ETOPO ocean cells. 72,426 rows had finite depth and temperature (72,382 primary-QC PASS, 43 SUSPECT, 1 FAIL). Nonnegative bottom-separation sensitivity: 8,446 rows / 2,180 profiles within 5m; 17,261 / 2,212 within 10m; 35,075 / 2,250 within 20m; 63,765 / 2,298 within 50m. There were 1,062 negative separations, retained and excluded from these bands. The vertical-datum mismatch, interpolated positions, single deployment, and regional mismatch with the current Gulf Copernicus box remain limitations. See `docs/IOOS_GLIDER_DAC_REGIONAL_INVENTORY_PLAN_2026-11-19.md` for full results. A missing-value/NaN summary defect and a longitude test expectation were fixed in code; The missing-value fix, regression test, and corrected longitude assertion passed full Python CI in [run 44741832591](https://github.com/markeetox/LUPITA/actions/runs/44741832591). No Copernicus pairing or production change.


## IOOS ETOPO join interpretation and follow-up | 2026-11-20

The first live artifact exposed a summary-statistics defect: NaN depth/temperature rows caused JSON medians to be NaN. The underlying finite-row CSV was independently analyzed; code now retains rows with position/time/profile but only calculates bottom separation for finite depth+temperature, includes usable observation/QC counts, and computes finite medians. A regression test was added. CI run [44741683803](https://github.com/markeetox/LUPITA/actions/runs/44741683803) failed only because an existing longitude test expected 275 for -83.3° instead of the correct 276.7° after conversion to 0–360; assertion corrected. Latest CI reruns are pending. No production changes.


## IOOS ETOPO screening fix validated | 2026-11-20

Python CI run [44741832591](https://github.com/markeetox/LUPITA/actions/runs/44741832591) passed, including the new missing-depth/temperature regression test and full project test suite. The prior CI failure was a test expectation error for -83.3° converted to 276.7° in the 0–360 longitude convention; corrected and revalidated. No production behavior changed.


## Next validation requirement: potential-temperature comparability | 2026-11-20

Copernicus `bottomT` is sea-floor potential temperature, while IOOS `temperature` is measured CTD in-situ temperature. These are not directly interchangeable. IOOS metadata confirms a calculated practical-salinity variable and QARTOD salinity flags are available. Updated the research inventory downloader to retrieve salinity and all salinity QARTOD flags; CI is pending in [44742300164](https://github.com/markeetox/LUPITA/actions/runs/44742300164) and [44742308838](https://github.com/markeetox/LUPITA/actions/runs/44742308838). No salinity rows or potential-temperature conversions have been produced yet. After CI, rerun the manual IOOS inventory, inspect salinity QC, assess depth-derived sea-pressure calculation as an alternative to the unresolved pressure variable, then use TEOS-10 for a documented conversion. Only after that should the West Florida Copernicus reanalysis daily `bottomT` subset be extracted and compared. Daily P1D-m values are daily means, so temporal support must be respected. The deployment is outside the existing Gulf candidate box. No production changes.

## Salinity acquisition code and tests passed CI | 2026-11-20

Both pending CI runs completed successfully: [44742300164](https://github.com/markeetox/LUPITA/actions/runs/44742300164) (inventory script/dependency update, job 136308729869) and [44742308838](https://github.com/markeetox/LUPITA/actions/runs/44742308838) (test update, job 136308758566). The downloader now requests practical salinity and all available salinity QARTOD flags and reports salinity/primary-QC nonmissing counts. This is code/test validation only; no salinity observations have been downloaded yet.

Next: manually rerun [ioos-usf-sam-profile-inventory.yml](https://github.com/markeetox/LUPITA/actions/workflows/ioos-usf-sam-profile-inventory.yml), inspect salinity completeness/QC and alignment with temperature/depth, then decide whether TEOS-10 potential-temperature conversion is supportable. Do not use the unresolved pressure variable without source verification. No Copernicus pairing or production changes.


## IOOS salinity inventory retrieved | 2026-11-21

Manual inventory run [44956578185](https://github.com/markeetox/LUPITA/actions/runs/44956578185) succeeded on main; job 137005919171 succeeded and artifact 14727950637 was downloaded and inspected (SHA-256 d38d19b3e87d54629c6bacf181af044d439c5ad21cee99c05be32c4c17e9ebd8). Dataset remains 201,645 rows / 2,387 profiles / WMO 4801942. Finite depth+temperature rows: 72,426; finite practical salinity rows: 72,406 (20 missing salinity values among temperature/depth observations). Practical salinity range 35.333313–36.759933; median 36.508830.

Salinity primary QARTOD: 72,145 PASS, 237 SUSPECT, 24 FAIL. Temperature primary QARTOD: 72,382 PASS, 43 SUSPECT, 1 FAIL. On the same finite depth+temperature+salinity rows, 72,138 have both temperature and salinity primary QC PASS; 202 are temperature PASS/salinity SUSPECT; 22 are temperature PASS/salinity FAIL; 7 are temperature SUSPECT/salinity PASS; 35 both SUSPECT; 1 temperature SUSPECT/salinity FAIL; 1 both FAIL. Individual salinity spike flags include 4,771 NOT_EVALUATED and must not be counted as PASS. These are observation rows nested in one deployment, not independent casts.

Pressure metadata conflict remains unresolved: units say bar but comment says multiplied by 10 to dbar. The research path is to assess TEOS-10 sea pressure derived from CTD depth and latitude, explicitly documented, rather than silently use the raw pressure field. No TEOS-10 conversion or Copernicus pairing has yet occurred. Next: build a research-only conversion preserving raw values/QC, begin with both-primary-PASS rows, and report sensitivity; then extract the West Florida daily Copernicus bottomT subset. No production/species/scoring changes.


## TEOS-10 source-input caveat | 2026-11-21

The live IOOS metadata identifies this deployment's sensor as Sea-Bird Scientific GPCTD serial 9013 (calibration date 2012-07-08; factory calibrated, not user calibrated), but does not specify whether the published temperature is ITS-90 or IPTS-68. TEOS-10 GSW functions require ITS-90 input. Pressure metadata also conflicts (units bar vs comment describing conversion by factor 10 to dbar). Do not convert yet. First establish temperature scale and pressure provenance from source DBA/CTD processing or calibration documentation. A depth+latitude-derived sea-pressure estimate using GSW p_from_z is a possible separately labelled sensitivity route, not a measured pressure substitute. Sources: [IOOS dataset metadata](https://gliders.ioos.us/erddap/info/usf-sam-20240216T0000/index.html), [GSW-Python docs](https://teos-10.github.io/GSW-Python/conversions.html). No TEOS-10 conversion, Copernicus pairing, or production changes.


## USF Sam CTD provenance gate | 2026-11-21

Public metadata identifies the source merged DBA (0000339.dba), example SBD source file, and converter dba_to_ngdac_profile_nc.py. It marks the dataset Level 0 / product version 0.0. Temperature scale (ITS-90 vs IPTS-68) is not stated; pressure units conflict (declared bar, comment describes conversion ×10 to dbar). IOOS says original submitted files are archived but not publicly exposed; GANDALF says raw mission data access is password-controlled and PI-limited. Added research request document docs/IOOS_USF_SAM_CTD_PROVENANCE_REQUEST_2026-11-21.md specifying the exact calibration, configuration, pressure, depth, salinity-processing and source-file evidence needed from USF/GCOOS. No TEOS-10 conversion or Copernicus pairing until provenance is resolved. No production changes.


## GPCTD manual and pressure/depth evidence | 2026-11-21

Sea-Bird GPCTD User's Manual revision 004 states engineering OutputFormat 0/1 uses ITS-90 temperature and decibar pressure; OutputFormat 2 is raw counts. The deployment's actual OutputFormat is not published, so temperature scale remains strongly suggested but not confirmed. Row-level analysis of 72,426 paired values gives pressure/depth correlation 0.9999999964 and mean pressure/depth ratio 1.006743, consistent with pressure in dbar and depth in metres. This aligns with the ERDDAP comment that source pressure is multiplied by 10 from bar to dbar, suggesting the units='bar' attribute is stale. Treat dbar as the leading research interpretation, preserve original source values/metadata, and request provider confirmation before formal conversion. Provenance request doc updated. No TEOS-10 conversion or production changes.


## Alternative validation data-source assessment | 2026-11-21

Identified NOAA OMAO Nancy Foster CTD accession 0283250 as the strongest technical-provenance candidate to inspect next: SBE-9 source suite with t090C ITS-90, prDM dbar, sal00, altM and bottom-depth fields. It is raw originator data and still requires processing/QC review; western Gulf coverage is a separate stratum. NOAA SEFSC SEFIS CTD 2010–2024 documents ITS-90 temperature, pressure psi, practical salinity and 1-metre averaged bins, but has limited per-row position/time and no published per-level QC/altimeter fields. SEFSC CTD_PROC_CAST bottom-longline data and Argo delayed-mode/CCHDO GO-SHIP are additional candidates with stated limitations. Detailed assessment: docs/ALTERNATIVE_IN_SITU_VALIDATION_DATASETS_2026-11-21.md. No new data have been downloaded and no validation or production changes have been made.


## NOAA source priority reassessment | 2026-11-21

Cruise-report inspection corrected the initial Nancy Foster recommendation: accession 0283250 CTD casts were at roughly 1,043–1,862 m water depth, making it a deep-water reference rather than a shelf validation candidate despite its excellent documented t090C ITS-90 / prDM dbar / sal00 / altM fields. A better primary candidate emerged: NOAA Pulley Ridge / Dry Tortugas moorings. Peer-reviewed methods state near-bottom temperature recorders were 0.5 m above seafloor at three sites (bottom depths 54.5, 66.7 and 69.5 m), with 27–34 month time series. Related NOAA accessions: 0181331 ADCP time series, 0190271 separate temperature logger time series, 0190533 CTD casts. Must inspect exact files and confirm which accession contains the actual near-bottom logger temperature before implementation. Also identified SEAMAP accession 0131259: 1,761 observations, seven annual Oregon II cruise child datasets, 2009–2015 Gulf CTD archive with sampling maps/points. Full assessment and revised order: docs/ALTERNATIVE_IN_SITU_VALIDATION_DATASETS_2026-11-21.md. No NOAA files retrieved yet, no Copernicus matchup or production changes.


## NOAA Pulley Ridge archive role clarification | 2026-11-21

NOAA project records confirm accession 0181331 is the moored ADCP archive and explicitly includes hourly bottom temperature at Northern Dry Tortugas, Southern Dry Tortugas and Pulley Ridge; this is the direct bottom-temperature candidate. Accession 0190533 is CTD profiles from the mooring sites (2013/2014) with manufacturer processing details in file headers. Accession 0190271 is a separate lower Florida Keys temperature-logger series at shallow 0–10 m and deep 20–30 m shelf sites, not automatically the same near-bottom mooring series. Added manual read-only archive endpoint probe workflow and script to inspect availability/listings for these accessions plus SEAMAP 0131259. Awaiting manual workflow dispatch; no archive data retrieved yet. No Copernicus matchup or production changes.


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


## NOAA Pulley Ridge sample files inspected | 2026-11-22

Run [45032750496](https://github.com/markeetox/LUPITA/actions/runs/45032750496) succeeded; artifact 14757849720 (6,752,796 bytes; SHA-256 `33b568828bfc0ce3afa3ab3547f02c4c7474a859616e14491ba02e2f2a8d016c`; expires Dec 6). Every downloaded file passed NOAA manifest size/SHA-256 verification.

- **0181331 ADCP:** nine hourly deployments, 69,687 rows with finite `bottom_temperature`; 15.86–28.48°C. NOAA documentation: bottom-mounted upward-facing ADCPs, transducers ~0.5m above seabed; temperature is from an internal instrument thermistor, precision ±0.4°C/resolution 0.01°C. Data are marked preliminary. Strongest bottom-temperature candidate, but internal thermistor coupling/offset and calibration uncertainty remain caveats. Raw hourly and 40-hour low-pass temperatures are separate fields.
- **0190533 CTD:** six distinct cast events represented by 18 CNV files (WS/dWS/uWS variants, not 18 independent casts). Sea-Bird SBE9plus; processed by Win32 Data Processing Suite v7.26.7; NOAA calls final. Headers specify ITS-90 temperature, Digiquartz dbar pressure, salt-water depth, potential temperature, GPS position and UTC. Six WS casts reach 48.68–67.553m. Excellent candidate for bottom-proximate profiles after ETOPO clearance screening.
- **0190271 logger:** 216,929 rows (66,044 deep shelf 20–30m; 150,885 shallow shelf 0–10m), HOBO U22-001, 5-minute intervals in 2012 and 10-minute from 2013-10-07, 20.222–31.74°C. Documented site coordinates. Sensor height above bottom is unspecified; supplementary context only, not proven bottom reference.

Next: parse ADCP time-series quality/completeness and CTD profiles/cast identities; join CTD depth to ETOPO for bottom clearance; then consider carefully time-matched Copernicus comparison. No conversion, matchup, species/scoring, ingestion or production changes.

### Frontend browser smoke runner fix (2026-11-22)
The first live browser smoke attempt, GitHub Actions run [#45045780761](https://github.com/markeetox/LUPITA/actions/runs/45045780761), failed before launching Chromium. GitHub assigned Ubuntu 26.04 through `ubuntu-latest`; Playwright 1.55.0 does not support Chromium installation on that image. The workflow is now pinned to `ubuntu-24.04` (commit `61b0701fa983400050e3eebea01ed73b5586aa46`). The desktop/mobile smoke assertions have not run yet; rerun the manual workflow and inspect its results/screenshots before claiming browser QA passed.


## Live frontend browser QA | first execution result | 2026-11-22

Manual browser run [45047547674](https://github.com/markeetox/LUPITA/actions/runs/45047547674) successfully installed Chromium on the pinned Ubuntu 24.04 runner and reached the public site in both desktop and mobile contexts. The first assertion then failed because the test waited for a visible checkbox while the species checklist was intentionally collapsed behind `#selectBtn`. The DOM contained all 130 checkbox entries; the test simply had not opened the selector. No uncaught page errors or failed API-v1 responses were recorded before the timeout. Failure screenshots confirm the page rendered and the selector was closed. Updated the smoke script to open the selector before waiting for visible checklist items and removed the now-redundant later click. This is a test-harness correction, not an application behavior change. Desktop/mobile interaction QA remains unverified until the corrected workflow is run and its screenshots/results are inspected.


Occurrence-data acquisition review added in commit `7ecb97d91d9cbe9cd6c4736f083510b5c9e2ece2`: Florida Museum's Ichthyology Darwin Core Archive (CC-BY-NC 4.0) is the leading candidate for georeferenced voucher records, subject to taxonomic/coordinate/effort review. NOAA DisMAP is a candidate for fishery-independent survey context, but coverage and sampling metadata must be confirmed. Important limitation: the USGS NAS occurrence API serves its Nonindigenous Aquatic Species database; its species fact sheet is useful range context, but its occurrence API must not be treated as a primary native Florida occurrence dataset or as evidence of absence. Next research action: inspect museum occurrence records and DisMAP survey coverage without committing raw records or deriving a hard mask from sparse points.

## NOAA Southern flounder extraction and first-pass audit | 2026-11-27

Manual workflow [46019958931](https://github.com/markeetox/LUPITA/actions/runs/46019958931) completed successfully on `main`. Artifact `noaa-southern-flounder-survey-extraction` (ID `15206869499`, 58,180,821 bytes) was downloaded and inspected; it contains 13,703 target-species sample records across Gulf, Southeast Fall, Spring and Summer layers. The artifact expires 2026-12-11. Full analysis: [NOAA_SOUTHERN_FLOUNDER_EXTRACTION_ANALYSIS_2026-11-27.md](NOAA_SOUTHERN_FLOUNDER_EXTRACTION_ANALYSIS_2026-11-27.md).

First-pass results: 1,658 records have WTCPUE > 0 and 12,045 have WTCPUE = 0. NOAA's June 2026 DisMAP technical report states that its compiled dataset is expanded with zeroes for trawls where a regionally recorded species was not caught; therefore these are sample-level no-catch values, not merely missing records. They do not prove absence outside those sampled tows. All 572 Gulf sample records south of 26°N have WTCPUE = 0, but their depth range is 4.3–103.2 m and this bottom-trawl footprint does not represent South Florida estuaries. Southeast survey samples reach approximately 28.75°N and do not cover South Florida. Southern flounder is marked `CoreSpecies=No` throughout.

The current InPort time extents end in 2024 for Gulf/Fall/Spring while extracted point layers contain 2025 rows; this metadata mismatch is documented for follow-up. No raw records were committed and no profile, mask, scoring, confidence, ingestion, source or production behavior changed.

The latest extractor CI run [46018508487](https://github.com/markeetox/LUPITA/actions/runs/46018508487) also completed successfully: **336 passed, 0 failed** (115 warnings); map-client JavaScript syntax checks and species audit/artifact steps passed.



### NOAA–SEAMAP original-record crosswalk audit | 2026-11-27

Inspected the uploaded SEAMAPDATAV3 CSV/Access archives, Bottom Longline archives, and ichthyoplankton archive. Added [NOAA_SEAMAP_CROSSWALK_ANALYSIS_2026-11-27.md](NOAA_SEAMAP_CROSSWALK_ANALYSIS_2026-11-27.md) with archive hashes, methods, counts, exceptions, and interpretation.

All 4,805 NOAA Gulf SampleIDs are crosswalked to original SEAMAP station/deployment records. 4,795 match the composite key directly; ten NOAA SampleID cruise segments contain `2001` but independently match SEAMAP cruise `2101` in 2021. All 4,805 agree on survey year and exact depth, and NOAA points match SEAMAP tow midpoints within 69.5 m. All 277 positive WTCPUE samples match a Southern flounder BGS record; all 4,528 zero-CPUE samples have other-taxa catch records but no Southern flounder BGS record. The ten identifier discrepancies are documented rather than silently rewritten.

The 572 samples south of 26°N are all corroborated, have recorded ST-trawl effort and biological catch context, and have no Southern flounder BGS record. The 73 shallow eastern samples (4.3–20.1 m) show the same pattern; all have 29–31 minutes recorded and no non-empty operation code. This remains sample-level bottom-trawl no-catch evidence, not estuary-wide absence. The plankton archive adds one species-level *P. lethostigma* record from 2008 in the northern Gulf (7.8 mm); genus-level *Paralichthys* records remain taxonomically unresolved.

The uploaded data dictionary does not define the HAULVALUE code G. One 56-minute tow requires protocol review, and the ten mismatched vessel-35 records remain excluded. No raw archives were committed and no profile, mask, scoring, confidence, ingestion, production source, or publishing behavior changed.


### South Florida public evidence acquisition audited | 2026-11-28

The manual-only [acquisition workflow](../actions/workflows/south-florida-public-evidence-acquisition.yml) ran successfully on main: [run 46154737377](https://github.com/markeetox/LUPITA/actions/runs/46154737377). Artifact `south-florida-public-evidence` (ID `15266424962`) was downloaded and audited; no source failures were reported.

- FWC/FWRI Inshore FIM SRS: 6,008 exact-name positive-catch records, 1996-04-15 to 2023-12-21, representing 10,482 fish in `TotalNum`. Only one record is south of 27°N (26.843167°N); none is south of 26.5°N. The public layer contains positive-catch records only, so missing target records cannot be treated as non-detections.
- NPS Everglades creel: full source catch file parsed (828,222 rows); 210 Southern flounder catch rows across 205 interview keys, with 271 reported fish, all between 1980-01-05 and 1997-03-16. Almost all are from Flamingo. This is fisheries-dependent angler-intercept data, not standardized abundance; later missing records do not establish absence.
- Florida Museum UF Ichthyology: 241,669 occurrence rows in the downloaded archive; 221 exact-name candidates, including 170 Florida records. Ten Florida vouchers are at or south of 27°N, including Port Everglades, Buttonwood Canal / Everglades National Park, and Sands Key / Miami-Dade. Museum records are preserved-specimen occurrences, not abundance estimates. License CC-BY-NC 4.0.

The evidence streams remain separate. Together they document historical South Florida occurrence, but do not establish current occupancy, abundance, or an ecological range boundary. No hard mask or model change is justified. Full methods, counts, caveats, and next steps are in [FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md](FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md). No species profile, model, mask, scoring, confidence, ingestion, production source, or publishing behavior changed.


### FWC gear and NPS creel metadata audit | 2026-11-28

Resolved the FWC gear codes in the 6,008-record positive-catch extract using the agency's FGDC metadata: 20 = 21.3-m bay seine; 23 = 21.3-m river seine; 160 = 183-m haul seine; 300 = 6.1-m straight-tow otter trawl; 301 = 6.1-m arc-tow otter trawl. The same metadata confirms all FWC size fields are millimeters. The southernmost positive catch is still the single 1997-07-09 gear-160 record at 26.843167°N, with two fish, 85–105 mm. This is not an absence boundary because the export contains positive-catch records only.

FWC's program page distinguishes seven routine current estuarine regions from similar Florida Everglades and Florida Bay surveys supported by special funding. The 2023 core SRS annual report's study-area table does not include Florida Bay or the Everglades. Keep those special-program sources distinct from the statewide Inshore SRS extract until original records can be crosswalked; do not infer that the GIS layer's broad bounding box proves sampling in every southern habitat.

NPS area codes are resolved: historical numeric areas 1/2/3 correspond to later paired Florida Bay / Cape Sable subzones; 4 = Whitewater Bay; 5 = Shark River; 6 = Ten Thousand Islands. The 210 catch rows (271 reported fish) distribute across areas 1–6 as documented in the detailed research report. NPS metadata says the catch table's four-field compound key should be unique, but the Southern flounder subset has 210 rows and only 205 unique key combinations; five are split harvested/released records. Preserve disposition as an additional discriminator. QA flags concern trip-hours, party composition, species preference, and one high-party-size check; none directly invalidates the species identification or fish count. Do not automatically discard flagged catches.

Detailed methods and caveats added to [FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md](FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md). No raw source data committed and no species profile, model, mask, scoring, confidence, ingestion, production source, or publishing behavior changed.


### NOAA/AOML Florida Bay event-level data source located | 2026-11-28

Located two public NOAA/AOML juvenile sportfish ERDDAP datasets hosted by GCOOS. The main species-sample dataset covers 2004-09-21 through 2016-11-12 and exposes scientific name, species count, individual length (mm), coordinates, station/zone, salinity, temperature, and seagrass fields. A complementary collection-station dataset covers 2009-06-06 through 2016-11-12 and contains measured individual fish from a subset of 12 stations each month, with standard/total length and weight.

Important: the ERDDAP data currently end in 2016, while the NOAA report summarizes 2004–2019. The collection dataset's 12 stations/month must not be confused with Table 5's n=12 Southern flounder site samples. Neither source supplies a complete survey-wide zero-catch denominator through these public tables. Updated `scripts/acquire_south_florida_public_evidence.py` to download both raw CSVs and metadata pages and create separate exact-name candidate extracts. The expanded workflow is committed but not yet run. Next: manually dispatch [South Florida Public Evidence Acquisition](../actions/workflows/south-florida-public-evidence-acquisition.yml), then audit headers, counts, event keys, lengths, coordinates, and temporal coverage. No species profile, model, mask, scoring, confidence, ingestion, production source, or publishing behavior changed.


### NOAA/AOML Florida Bay raw observations acquired and audited | 2026-11-28

Workflow [run 46158258337](https://github.com/markeetox/LUPITA/actions/runs/46158258337) succeeded on `main`; artifact ID `15268192641` (28.9 MB, expires 2026-12-12). Acquired 11,473 rows from the NOAA/AOML juvenile sportfish main table and 65,454 rows from its collection-station measurement subset.

The main table contains **nine exact Southern flounder rows**, each `SpeciesCount=1`, with nine unique sample keyfields. Dates span 2005-11-11 to 2016-11-10; positions 25.100–25.167°N, 80.967–80.664°W; zones West (6), Crocodile (2), Rankin (1). Five rows have individual lengths (72, 84, 120, 180, 255 mm); four lengths are missing. Salinity is 33.3–40.4 PSU (mean 36.82; sample SD 2.43); temperature 23.61–32.30°C.

The NOAA 2021 report Table 5 says n=12 site samples and reports salinity 33.3–40.4 PSU, mean 36.7 ± 2.31. The raw extract reproduces the range and closely matches the mean, but contains nine rows, not 12, and its sample SD differs. This discrepancy remains unresolved; do not claim the nine rows fully reproduce Table 5. The collection-station subset has zero exact-name target rows, which does not negate the main-table detections because it is a separate 12-stations/month subset.

This is direct georeferenced fishery-independent Florida Bay occurrence evidence through 2016, not an abundance estimate, current occupancy statement, complete zero-catch denominator, or range boundary. Detailed row-level table and caveats are in [the research report](FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md). No raw source files committed and no production/model/profile/mask/scoring changes.


### NOAA/AOML workbook acquisition status | 2026-11-28

Latest manual acquisition [run 46160840439](https://github.com/markeetox/LUPITA/actions/runs/46160840439) succeeded on `main` at `92491226ff379597cb50b1cfcf3b05873f355a4f`. Artifact ID `15269970886` (28,887,271 bytes; expires 2026-12-12). All existing public-source downloads succeeded. The 2019 NOAA/AOML juvenile sportfish workbook was attempted but returned HTTP 403 Forbidden after retries; it is not in the artifact and has not been audited. The error is captured in `acquisition_summary.json`.

NOAA/AOML's current data-products and Juvenile Sportfish Survey pages continue to advertise a downloadable survey workbook, so the next task is to recover the current official download target or test an appropriate browser-style request/referer. Until then, the nine ERDDAP detections and report Table 5 n=12 remain separate, unreconciled evidence. No model, species profile, geographic mask, scoring, confidence, ingestion, production source, or publishing behavior changed.

### NOAA/AOML Florida Bay report update | 2026-11-28

Located the 2024 NOAA/AOML annual report covering juvenile sportfish monitoring in Florida Bay from 2004 through 2023 (SeFSC-PEMD-HEB 2024-02). Southern Flounder remains included in the report's list of species observed in the study area. Its Methods section confirms that all sizes of other sportfish caught in every tow were identified, measured, and counted; a separate subset of 12 stations per month from 2009 onward had all organisms under 100 mm preserved and lab-identified. Do not confuse that monthly processing subset with Southern Flounder's sample count.

A key denominator distinction is now documented: the 2021 NOAA OAR-AOML-48 report labels Southern Flounder's n=12 as **site sample size**, while the 2024 report's Table 5 caption defines n as **number of individuals sampled**. Those counts are not directly comparable. The 2024 report confirms continued inclusion in the program through its 2004–2023 reporting period, but its rendered table's Southern Flounder numeric row and event-level records were not extracted. The nine exact Southern flounder ERDDAP sample rows (2005–2016) therefore remain a separate bounded extract; the difference from 2021 n=12 remains unresolved. The 2018 report's searchable text omits the rendered Table 4 species rows, so no absence inference can be made from its failed text search.

Latest acquisition run [46168260876](https://github.com/markeetox/LUPITA/actions/runs/46168260876) succeeded, but both the standard and browser-header NOAA/AOML workbook requests returned HTTP 403. Artifact ID 15272448030 contains the other public evidence sources but not the workbook. No missing rows are imputed. Detailed findings and citations are in [FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md](FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md).

No species profile, geographic mask, scoring, confidence, ingestion, production source, or publishing behavior changed.

### FWC full FIM export lead assessed | 2026-11-28

Located the Florida SEACAR Data Discovery record for FWC Fisheries-Independent Monitoring Program 69. The program is described as monthly stratified-random monitoring from 1989 to current, with roughly 10,000 net deployments annually and species/catch, length, temperature, salinity, habitat, and location fields. SEACAR lists standardized Nekton and Discrete Water Quality exports updated September 2026. However, the page says data are available by request from the FWC program director and the download form requires valid email and identifying organization/occupation/purpose details. No form was submitted and no contact information was used. Florida Bay coverage in those full exports is not yet verified.

Also assessed the public SECOORA ERDDAP FIMMAP_Counts dataset. Its own summary lists Tampa Bay, Charlotte Harbor, Northern/Southern Indian River Lagoon, Cedar Key, Apalachicola Bay, and Jacksonville, not Florida Bay. It is therefore not a valid substitute for Florida Bay survey events or no-catch denominators. Its schema defines zero individualCount as absence only when the absence methodology is documented.

No FWC full export was acquired and no new target records are claimed. Existing FWC positive-catch-only GIS limitation remains. Detailed access assessment is in [FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md](FLORIDA_SOUTHERN_FLOUNDER_PUBLIC_DATA_EXPANSION_2026-11-27.md). No model/profile/mask/scoring/production changes.

### Florida Bay acoustic telemetry lead | 2026-11-28

Located the FACT/SECOORA project *How are Fish using Florida Bay: Impacts and Effects of Seagrass Distribution*, which describes 70 listening stations and 250 internal fish tags to study recreational sportfish movement in relation to seagrass distribution and the 2015 die-off. Lead organizations include FIU, NOAA, FWC/FWRI, with Everglades National Park as a partner. The Ocean Tracking Network public catalog lists project dataset V2LCELASE with 20,730,746 records (catalog last-modified 2026-10-16), 100 stations, and 478 deployments. These are not unique fish counts or target-species detections. Tagged species have not yet been verified; no Southern Flounder occurrence is claimed. Treat as a candidate movement/habitat-context source only until tagged-animal metadata are checked. Details in the Florida Southern Flounder public data expansion report.

Additional OTN catalog leads: SOFLOAR (*Southern Flounder on Artificial Reefs*) and SOFLONC (*ECU Southern Flounder Spawning Study*) are listed as species-specific data projects associated with East Carolina University. Both show Records=NA and LastModified=NA in the catalog. Geography, methods, dates, and public data accessibility are unverified; do not treat them as South Florida or Florida Bay evidence. No outreach or data download performed.

### Acoustic telemetry research update | 2026-11-28

The Florida Bay FACT/SECOORA CELASE project has a likely species crosswalk. Its related Coastal Fisheries Research Lab / 3D Fish Telemetry page identifies Spotted Seatrout (*Cynoscion nebulosus*), Goliath Grouper (*Epinephelus itajara*), and Grey Snapper (*Lutjanus griseus*) as the species studied using two fine-scale arrays. The project framing, Florida Bay seagrass focus, FIU lab, and Jonathan Rodemann connection strongly link this page to CELASE, though the page titles differ. Southern Flounder is not named as a tagged target. OTN's public V2LCELASE listing exposes 100 stations and 478 deployments but no public Animal release file. Treat as ecosystem/habitat context, not Southern Flounder occurrence evidence.

Located direct Southern Flounder acoustic telemetry studies in the Carolinas:
- Charleston Harbor/Ashley River, SC: a 2016 conference abstract reports 119 fish (>275 mm TL) tagged; 96% detected, 88% remained in the river, and 12% moved into the Atlantic in fall. A later GSMFC synthesis reports 118 analyzed fish and release-to-last-detection distances of 0–263 km. Preserve the 119 versus 118 source-specific counts; discrepancy unexplained.
- North Carolina ECU project: 210 adult females tagged in Albemarle, Pamlico, and Core Sounds in fall 2020/2021; 85 fish had detections in the 2022 abstract. Adult telemetry documented some southward movement as far as Georgetown and Charleston, SC, and Savannah, GA. A separate larval-dispersal model suggested episodic connectivity as far south as Florida. That Florida statement is model inference, not a direct tagged-fish detection.
- SCDNR coastal receiver network: 120 VR2W receivers across roughly 100 nautical miles of SC coast; SCDNR results describe Southern Flounder detections, with two-thirds of detection days within five miles of shore.

OTN catalogs SCSOFL (SCDNR Southern Flounder tracking), SOFLONC (ECU Southern Flounder Spawning Study), and SOFLOAR (Southern Flounder on Artificial Reefs), but the listings show Records=NA and LastModified=NA. No tag-level files were downloaded; exact project-to-publication crosswalks and tag data availability remain unverified.

**South Florida conclusion unchanged:** no direct Southern Flounder telemetry detection in Florida Bay or South Florida was established in this review. The new Carolinas studies support movement/connectivity context only; the Florida larval connection is a model inference. No new South Florida locations added and no profile, mask, scoring, confidence, ingestion, or production changes.

### Northern Gulf Southern Flounder acoustic telemetry sources | 2026-11-28

Located three additional Gulf telemetry projects:
- Galveston Bay Complex, TX: peer-reviewed 2023 study tagged 60 adult Southern Flounder; 42 receivers recorded 370,918 detections (Nov 2016–Jul 2018). Twenty-one fish were classified as migrators, 11 residents, 26 unclassified, and two never detected. A separate conventional-tag recapture moved 221 km south within Texas. No Florida detections established.
- Saint Louis Bay, MS: 2025 paper reports 80 acoustically tagged Southern Flounder; 11 migrators to offshore spawning locations and 16 residents overwintering inshore. Repository abstract does not report Florida detections.
- Mobile Bay, AL: Dauphin Island Sea Lab's CAAMP was redesigned in 2019 to study Southern Flounder offshore migration; project page describes 68 receivers in Mobile Bay and tidal rivers, but no tag count or event-level results.

These studies support Gulf estuarine residency and offshore migration context, but no event-level Southern Flounder detections in Florida/South Florida were verified. No new Florida points or model inputs added. Detailed sources and caveats are in the Florida Southern Flounder public data expansion report.

### NOAA Gray's Reef Southern Flounder telemetry detection | 2026-11-28

NOAA's 2019 Gray's Reef connectivity report documents one Southern Flounder tagged in the Ashley River, South Carolina (368 mm TL), then detected at Gray's Reef National Marine Sanctuary, Georgia, in January 2017. The fish produced five detections over ten minutes at the sanctuary, after a prior detection 54 days earlier approximately 181 km south of its tagging location. It was not detected again after leaving the sanctuary. This confirms one South Carolina-to-Georgia acoustic movement, not a Florida detection. The report cautions that one fish cannot support generalizations and notes that receiver coverage gaps limit interpretation. The report's acknowledgements confirm it used outside detections from FACT and ACT networks, but its Southern Flounder account does not report a Florida receiver detection. No verified Florida/South Florida telemetry point identified so far. Do not infer absence from missing receiver detections.

### Cross-network telemetry data access assessed | 2026-11-28

FACT and iTAG both operate cross-array matching systems. FACT describes an online system that matches detections across FACT, ACT-MATOS, Migramar, ATAP, and OTN. iTAG describes an orphan-tag database for members to search detections on other members' arrays and upload orphan detections. FWC reports FACT scale as 850+ receivers and 3,000+ tagged individuals across 60 species. These services are not exposed in the reviewed public sources as unrestricted tag-ID search endpoints or downloadable full detection feeds. Since public-source-only/no-outreach is the constraint, no membership or contact request was made.

This means public evidence currently verifies one South Carolina-tagged Southern Flounder detection at Gray's Reef, Georgia, but does not establish a Florida detection. Lack of public detection records is not evidence of biological absence. No restricted network data accessed and no new Florida points added.



## Named-site 20-species model rebuild | 2026-11-30

The active development priority remains the owner-approved rebuild of the 20 named-site species models before expansion. The current profiles are inlet-only, single-factor SST pilots; no production model settings have been changed.

Completed a first claim-level evidence matrix for **Striped Bass** and **White Grunt**, and audited the actual layer-to-scorer path. Details: [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md).

Key findings:
- Striped Bass must be scoped by population/stock. Northern Atlantic migratory stocks, southern Atlantic riverine populations, and the remnant Apalachicola–Chattahoochee–Flint Gulf population do not support one generic coastal-inlet migration model. Current named sites do not represent river reaches/spawning tributaries.
- White Grunt has distinct adult reef/hardbottom habitat, juvenile inshore seagrass/shallow habitat, and nocturnal feeding movements across nearby bottom types. This is a credible South Florida habitat-model candidate, but the current catalog is inlet-only and does not represent reef/seagrass habitat as site geometries.
- The FWC Unified Benthic Habitat v2.2 layer is sampled at 250 m for display summaries around sites, with mapped coverage/composition and explicit unknown semantics. `pipeline/predict.py` passes these summaries into site context, but `pipeline/sites.py` does not use them in scoring.
- Reef/structure, ETOPO depth/slope/curvature, HF Radar currents, and chlorophyll are loaded in the broader pipeline but are not sampled by the named-site scorer. ETOPO is requested at stride 15 (~3.75 arc-minutes, roughly 6–7 km at South Florida latitudes); HF Radar is nominally 2 km, hourly, surface-only, and limited to the South Florida request window. Satellite altimetry is nominally 25 km and unsuitable for inlet-scale current inference.
- The current `structure_type` site function returns the catalog kind, not measured reef/substrate. `distance_to_inlet` remains a constant placeholder and is not a usable measurement.

Next: build a reproducible per-site layer-coverage report (source footprint, effective resolution, site-buffer overlap, valid cells, mapped coverage, and unknown reasons) before implementing any new factor sampler. Keep all 20 profiles' SST ranges, weights, gates, required/active flags, scoring, and production behavior unchanged pending review and validation.


## Published layer-coverage snapshot for the 20 named-site species | 2026-11-30

Audited the latest published `data` branch outputs from [Pull ocean data run 46326192547](https://github.com/markeetox/LUPITA/actions/runs/46326192547), generated 2026-11-29 23:59:34 UTC (main SHA `e998d586618b7a8c9f6736a16cef247a68050496`, data export commit `d91052bdb7ffde5deb0c0b70bca47585649da431`). Report: [NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md](NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md), commit [67c289b](https://github.com/markeetox/LUPITA/commit/67c289ba741ea5193e1750bed5780c786376e0eb).

Snapshot findings:
- All 20 species outputs are present. Every returned site has one active factor (`sst_c`) and Low confidence.
- The output's `environmental_data_coverage: 1.0` means the sole active SST factor was available; it does not mean complete environmental or habitat coverage.
- The 20 profiles return 18 distinct named-site points. FWC benthic summaries are mapped for 8 site buffers and unknown for the other 10.
- FWC mapped-buffer coverage: Government Cut 93%, Haulover 91%, Port Everglades 48%, Hillsboro 46%, Bear Cut 90%, Boca Raton 63%, Boynton 33%, Lake Worth 53%. The other site buffers remain unknown in this regional layer, not habitat absence.
- NDBC SST buoy distances reach 30.70 km (Boca Raton Inlet); MUR SST was about 39 hours old at snapshot generation and flagged delayed. NDBC freshness is currently unconfigured. These observations are diagnostics, not authorization to alter SST selection or thresholds.

No profiles, scoring, confidence, factor settings, ingestion, or production output were changed. Next: build a testable site-layer sampling interface with provenance, effective resolution, valid coverage, and explicit unknown status; begin by testing the existing FWC habitat summaries as a shadow diagnostic, not an active scoring factor.


## Blocking named-site longitude filter defect | 2026-11-30

A follow-up audit compared every published site coordinate with its species profile's configured longitude range. In `pipeline/sites.py`, `score_sites()` filters by `site_kinds` and `lat_range` but does not apply `lon_range`. All 20 profiles declare `lon_range: [-100, -50]`.

The latest published snapshot therefore contains **52 out-of-range species-site rows across 18 of 20 profiles**. Six distinct western site points are outside the configured longitude range: San Diego Bay Entrance, San Pedro Harbor Entrance, Golden Gate Entrance, Humboldt Bay Entrance, Columbia River Entrance, and Strait of Juan de Fuca. The 52 rows must not be used as valid model candidates or validation observations. The other 2 profiles had no out-of-range output rows because their latitude ranges already excluded those sites.

Updated [NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md](NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md) with per-species published counts, in-range counts, and affected sites. The snapshot's 185 published species-site rows include 52 rows outside profile longitude bounds; 133 remain within the configured longitude range.

A minimal code correction would add longitude-range filtering to `score_sites()` and regression tests for boundary inclusivity and missing `lon_range`. This changes production site eligibility and has **not** been implemented without explicit approval. No current published outputs, profiles, scoring, or factor settings were changed.


## Additional claim-level matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md) with full claim-level matrices for **American Shad** and **Atlantic Croaker**, bringing the completed detailed matrices to four of the 20 species: Striped Bass, White Grunt, American Shad, and Atlantic Croaker.

- American Shad: Florida spawning-run evidence points to the St. Johns and St. Marys rivers in northeast Florida. The current catalog has no river-reach sites there. Freshwater spawning temperature/flow evidence does not validate the current coastal SST gate. Florida timing differs among sources, so preserve source-specific date windows.
- Atlantic Croaker: adults and juveniles use different habitats and salinity zones; juveniles use shallow muddy/detritus-rich upper estuaries, while adults use mud/sand and structured bottom and spawn offshore in fall/winter. FWC describes typical Florida occurrence north of Tampa Bay and north of Cape Canaveral; UF/IFAS also reports limited occurrence farther south. This makes the current broad South Florida site scope weakly supported, not absolutely absent.
- Neither matrix approves a new factor or numerical curve. Existing factor values and production behavior remain unchanged.

The next evidence batch should prioritize Blacktip Shark and Bull Shark (life-stage-specific Florida nursery evidence), then continue the remaining species. The longitude-filter defect remains unresolved and blocks use of the affected published rows for model calibration.


## Blacktip Shark and Bull Shark evidence matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [294a6e5](https://github.com/markeetox/LUPITA/commit/294a6e5284ff6a2c8d70b53fc5000ae3189aacc4). Detailed claim-level matrices now cover 6/20 species: Striped Bass, White Grunt, American Shad, Atlantic Croaker, Blacktip Shark, and Bull Shark.

- Blacktip Shark: FWC describes spring/early-summer pupping in shallow bays and juvenile use of barrier-island, salt-marsh, and estuarine habitats, with southward/deeper winter migration. NOAA GULFSPAN 2022 provides field observations but only nine blacktips across a broad northern Gulf survey; too small and geographically mismatched for a South Florida response curve. Existing timing weights remain `angler_lore`.
- Bull Shark: strongest local adult/subadult evidence is the Biscayne Bay telemetry study (16 analyzed sharks), with mature-female residency highest in the cooler dry season and lower in the warmer wet season; the relationship to SST differs among regions, and the Florida Keys may act as a corridor. Juvenile Caloosahatchee studies show salinity/freshwater inflow and life-stage-specific estuary use; Shark River telemetry documents ontogenetic shifts and individual variation. These are distinct models, not one universal thermal band.
- The current bull-shark factor cites both adult/subadult and juvenile evidence; those life stages cannot be pooled into one calibrated factor. Juvenile salinity/freshwater inputs are not currently available to the site scorer.

No factors, numeric intervals, weights, gates, required/active flags, timing rules, scorer behavior, or production outputs changed. Next matrix batch: Spanish Mackerel and Spotted Seatrout, then continue the remaining cohort. The longitude filter defect remains unresolved and blocks calibration from the affected published rows.


## Spanish Mackerel and Spotted Seatrout evidence matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [e2c3c4e](https://github.com/markeetox/LUPITA/commit/e2c3c4ee9b1d1eed7e5ca747f1c23c27402c387d). Detailed claim-level matrices now cover 8/20 species.

- Spanish Mackerel: current SST interval has species-specific support as a broad thermal association, but Atlantic and Gulf populations are distinct and migrate differently. Current one-profile range spans both stocks. Open-water schooling and bait aggregation are not represented by inlet points or current layers. Timing weights remain `angler_lore`.
- Spotted Seatrout: strong Florida evidence supports estuary-limited use, seagrass/sand habitat, shallow nursery areas, seasonal depth shifts, and regional spawning windows. Tampa Bay acoustic spawning research identifies seagrass, shallow depth, shoreline proximity, and dissolved oxygen as correlates, but that study is not a universal threshold set. Florida Bay temperature findings are local and differ from some broader source summaries.
- Spotted Seatrout is a strong South Florida candidate for a habitat-aware estuary model once site geometry and FWC map coverage are suitable. Its current inlet-only site set does not represent grass flats, tidal creeks, or channels.

No factors, numeric intervals, weights, gates, timing rules, scorer behavior, or production outputs changed. Next matrix batch: Spinner Shark and Tripletail. The longitude filter defect remains unresolved; affected published rows are excluded from model calibration.


## Spinner Shark and Tripletail evidence matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [d07c715](https://github.com/markeetox/LUPITA/commit/d07c715ca158ccc9246aa6ca4419bcbc44ec78c3). Detailed claim-level matrices now cover 10/20 species.

- Spinner Shark: Florida sources document spring/summer inshore movement and pupping, with specific nursery evidence at Apalachicola Bay and Cape Canaveral–Cocoa Beach. Those are location-specific nurseries; NOAA notes the primary Florida pupping grounds are not fully defined. Small nursery observations do not validate the current adult SST ideal. Timing weights remain `angler_lore`.
- Tripletail: the defining habitat cue is floating objects. Juveniles associate with Sargassum/drift algae; adults associate with buoys, markers, pilings, jetties, and wrecks. LUPITA has no floating-object/Sargassum availability layer. The FWC benthic map and current site-kind field are not valid substitutes. Larval temperature conditions do not validate adult SST preferences. Keep the current factor provisional.

No factors, ranges, weights, gates, timing rules, scoring, or production outputs changed. Next matrix batch: Bluefish and False Albacore. The longitude-filter defect remains unresolved and the 52 affected published rows remain excluded from calibration.


## Bluefish and False Albacore evidence matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [b22d487](https://github.com/markeetox/LUPITA/commit/b22d4876539313f9fdf386031cba7ed2abce7b55). Detailed claim-level matrices now cover 12/20 species.

- Bluefish: Atlantic seasonal movement is temperature/photoperiod-linked; Florida east-coast presence is strongest in winter for the northeast Atlantic stock. Adults and juveniles are mobile and follow prey schools; juvenile estuarine habitat differs from adult offshore/inshore use. The current SST interval is broad occurrence context, not a local South Florida optimum. Timing weights remain `angler_lore`.
- False Albacore is Little Tunny (*Euthynnus alletteratus*), not Albacore Tuna. It is a mobile, size-schooling coastal-pelagic fish. The Gulf 24–28°C evidence is a spawning window, not an adult year-round habitat optimum. Western Atlantic life-history data are limited, and there is no stock assessment. Prey-school availability is a major missing input; current FishBase-derived SST factor remains provisional.

No profile settings, factors, ranges, weights, gates, timing rules, scoring, or production outputs changed. Next matrix batch: Summer Flounder and Winter Flounder. The longitude-filter defect remains unresolved and the 52 affected published rows remain excluded from calibration.


## Summer Flounder and Winter Flounder evidence matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [e95bef8](https://github.com/markeetox/LUPITA/commit/e95bef82df3dcd266eeed71d89d9bccd543cb318). Detailed claim-level matrices now cover 14/20 species.

- Summer Flounder: Atlantic-only according to FWC, range Nova Scotia to east Florida, most abundant Mid-Atlantic. Adults move inshore in warm months and offshore in fall/winter; juveniles use marsh creeks, seagrass, mud flats, and bays. The current profile longitude envelope incorrectly spans Gulf waters; the current inlet-only sites do not represent the species' benthic habitat. The SST factor is seasonal occupancy context, not a calibrated optimum.
- Winter Flounder: cold-water Northwest Atlantic species, most common north of Delaware Bay, with three managed stocks. Seasonal spawning/estuary movements and thermal patterns differ by stock and latitude. The current profile's latest published output had only one site within its configured longitude range, and its broad geographic rectangle does not encode the Northwest Atlantic. Not a South Florida model candidate.
- Both current timing blocks remain `angler_lore`; no factor settings changed.

No profiles, factor ranges, gates, weights, scoring, or production outputs changed. Next matrix batch: Ladyfish and Lane Snapper, then Scup and Spot, followed by Tautog and Weakfish.


## Ladyfish and Lane Snapper evidence matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [1dd7202](https://github.com/markeetox/LUPITA/commit/1dd7202269d4e603318d604a6039c6af3a49e87a). Detailed claim-level matrices now cover 16/20 species.

- Ladyfish: direct Florida field research in Tampa Bay and Indian River Lagoon documents age-0 ontogenetic movement along estuarine salinity gradients, with spring larval abundance and autumn movement toward higher salinity/lower estuary/beaches. The species tolerates a broad range, including hypersaline conditions; no narrow salinity gate is justified. Current scorer lacks salinity/freshwater inflow. The SST range is collection/tolerance context, not an optimum.
- Lane Snapper: strong South Florida candidate. Juveniles use inshore seagrass, mangrove/grass flats, shallow reefs and soft bottom; adults use natural/artificial reefs, channels and offshore structure; spawning March–September. Existing FWC benthic map is a promising broad diagnostic, but current inlet-only sites do not represent these habitats. Adult/juvenile and surface/bottom temperature contexts must remain distinct.

No profile factors, numeric ranges, weights, gates, timing rules, scoring, or production outputs changed. Next matrix batch: Scup and Spot, followed by Tautog and Weakfish.


## Scup and Spot evidence matrices completed | 2026-11-30

Expanded [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](docs/NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [d31a206](https://github.com/markeetox/LUPITA/commit/d31a206aefe38d439126cf98b5a2d9e44e0a01af). Detailed claim-level matrices now cover 18/20 species.

- Scup: northern/mid-Atlantic schooling demersal species, spring/summer inshore spawning and autumn/winter offshore migration. It is not a South Florida candidate. The latest published output had three sites, two outside configured longitude bounds and only one in-range site. Benthic habitat and stock geography are not represented adequately by current site catalog.
- Spot: estuarine bottom-feeding croaker using muddy/sand-mud bottoms, low-salinity juvenile creeks, and offshore fall-to-early-spring spawning. South Florida occurrence evidence conflicts: Florida Museum collection information includes South Florida, while VIMS/FishBase summaries describe the southern tip as outside regular seasonal fisheries or absent. Species ID confusion with Atlantic Croaker is a material data-quality risk. Local records must be verified before relying on Miami-area sites.

No profile settings or production behavior changed. Final evidence batch: Tautog and Weakfish. The longitude-filter defect remains unresolved and the 52 affected published rows remain excluded from calibration.


## All 20 species claim-level evidence matrices completed | 2026-11-30

Completed the remaining Tautog and Weakfish matrices in [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md), commit [1298ff0](https://github.com/markeetox/LUPITA/commit/1298ff0dd6ed0a7013e5ca5f94dfe6e4bd2891e8). **All 20/20 named-site species now have claim-level evidence matrices.**

- Tautog: a northern Atlantic structure specialist. Adults require complex rocky/reef/wreck/jetties/mussel/oyster habitat; juveniles use shallow eelgrass/macroalgae/mussel cover. The current scorer's `structure_type` shortcut is only the catalog kind, not mapped structure. Current SST thresholds are seasonal movement cues, not an optimum. Not a South Florida model.
- Weakfish: primarily Mid-Atlantic/Southeast estuarine; seasonal spring inshore spawning and fall offshore migration, with juvenile nursery use of deeper estuary/river habitats and sand/seagrass. Florida records require caution because of weakfish/seatrout hybridization; pure Weakfish are uncommon farther south. Current timing weights remain `angler_lore`.

**Evidence phase complete.** The next phase is not to activate 20 factors. It is to resolve model geography/site eligibility and build the site-level sampling/validation layer:
1. Obtain approval for the minimal `lon_range` filter correction in `pipeline/sites.py` and regression tests. The published snapshot has 52 out-of-range rows across 18 profiles; these are excluded from calibration.
2. Define each model's region/stock/life-stage and the site geometries needed (river reaches, estuaries, reef/hardbottom, seagrass, floating objects, northern shelf, etc.).
3. Build per-site sampling diagnostics with source, timestamp, effective resolution, valid-cell count, coverage, vertical layer, and explicit unknown state.
4. Use existing FWC habitat summaries as a shadow diagnostic first; do not activate a habitat score until geometry and independent validation are approved.
5. Only then design species-specific factors and holdout validation. Keep all current profile values and production scoring unchanged.

No production code, factor settings, scoring, ingestion, or published output changed during the evidence phase.


## Non-scoring site-layer sampler added | 2026-11-30

Added `pipeline/site_sampling.py` and `tests/test_site_sampling.py`:
- Commit `2fb2a30`: diagnostic sampler implementation.
- Commit `b5b102a`: initial regression tests.
- Commit `5849b73`: corrected site-buffer test radius after the first full-suite run exposed a mistaken expected cell count.
- Commit `1a2b169`: corrected nearest-valid-cell test expectation because the center cell is intentionally NaN.
- Full Python test workflow passed: [run 46420320681](https://github.com/markeetox/LUPITA/actions/runs/46420320681), **341 passed, 115 warnings**. Species profile audit also completed successfully.

The new helper is deliberately not connected to scoring or prediction output. It samples only grid-cell centers inside a named site's circular radius and returns:
- total, valid, and unknown cell counts plus valid coverage;
- min, p10, median, p90, and max for available values;
- nearest valid-cell distance;
- aligned-grid spacing separately from caller-supplied native source resolution;
- caller-supplied source dataset, timestamp, and vertical-layer provenance;
- explicit unknown reasons when the layer/grid is unavailable, no cells fall inside the buffer, or no valid cells exist.

It does not substitute a nearest cell when the buffer contains no grid centers, does not fill missing values, and does not generate a suitability score. Missing remains unknown. This is a development diagnostic primitive only; actual layer adapters and a reproducible per-site report are still needed.

The existing FWC polygon sampler remains the current habitat summary source: 250 m sample grid with 4x sub-sampling, static FWC v2.2 release metadata, and explicit unmapped-as-unknown semantics. It is not yet wired into a model factor.

The longitude filter defect remains unchanged pending explicit approval. No species factors, numeric ranges, gates, weights, scoring, ingestion, or production outputs changed.


## Named-site geometry audit completed | 2026-11-30

Added [NAMED_SITE_20_SITE_GEOMETRY_MATRIX_2026-11-30.md](NAMED_SITE_20_SITE_GEOMETRY_MATRIX_2026-11-30.md), commit [a43491b](https://github.com/markeetox/LUPITA/commit/a43491bc2646faab37ffa45a06e9c095b56e821e).

Read-only audit of `config/places.json` and all 20 profiles found:
- Every profile is `model: "sites"`, `site_kinds: ["inlet"]`, and `lon_range: [-100, -50]`.
- Catalog has 26 approximate point buffers: 8 South Florida inlet-kind points, 4 cuts, 3 flats, 1 channel/bridge point, and 10 non-South-Florida inlet points.
- Catalog documentation says positions are approximate, intended for orientation/snook sites, and not for navigation.
- The 4 cuts, 3 flats, and 1 channel/bridge point are currently excluded from all 20 models because every profile allows only `inlet`.
- The 20 species need at least seven non-interchangeable geometry families: river connectivity, estuarine nursery, shallow benthic flats, reef/hardbottom, coastal pelagic/shelf, floating surface structure, and northern regional habitats.

The new matrix specifies the required geometry and current catalog fit for each species. It confirms that the current inlet points are proxies, not validated biological habitat boundaries. No profile or site catalog values were changed.

Next: design a small, verified South Florida pilot geometry set before wiring habitat factors. Candidate pilot species are White Grunt and Lane Snapper, but both need reef/hardbottom and seagrass site geometries rather than generic inlet circles. The longitude eligibility defect remains separate and unmodified pending explicit approval.


## White Grunt selected as first South Florida habitat-model pilot | 2026-11-30

Added [WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md](WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md), commit [72a07f8](https://github.com/markeetox/LUPITA/commit/72a07f88ea0c6b945bf485c5f68452dc38de91ce).

White Grunt is the first pilot because its documented South Florida ecology aligns with the existing regional FWC habitat layer:
- Adults use coral reef/hardbottom; juveniles use inshore seagrass.
- Florida Museum describes adult daytime reef aggregation and nocturnal movement to nearby sand/mud/grass feeding areas.
- Florida spawning peaks are reported in May–June.
- FWC Unified Reef Map v2.2 Level 0 covers Martin County through the Florida Keys and Dry Tortugas and maps broad benthic classes.

The design separates juvenile nursery, adult daytime refuge/aggregation, adult nocturnal feeding context, and Florida spawning context. Candidate inputs are ranked by evidence and data readiness. It rejects generic timing weights, the site scorer's catalog-kind `structure_type` shortcut, and the placeholder `distance_to_inlet` as White Grunt habitat factors.

A user-facing profile inconsistency was found: the current SST factor notes say its ideal band is not a validated local optimum, but its `reason_template` calls it the “preferred thermal range.” This is documented for correction before future activation; no profile wording was changed.

Next: research-only inventory of actual FWC natural reef/hardbottom, artificial reef, seagrass, and sediment features in the South Florida pilot region, preserving original source IDs and scale/date metadata. Then identify independent White Grunt occurrence/effort data for validation. No factors, ranges, weights, gates, scores, site catalog, ingestion, or production output changed.


## White Grunt validation sources identified | 2026-11-30

Added [WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md](WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md), commit [3960e99](https://github.com/markeetox/LUPITA/commit/3960e998248d3b03cf197a5123e339e4600c965f). Refined pilot design in commit [bb1288b](https://github.com/markeetox/LUPITA/commit/bb1288bf105c8a3e12c9ca83eb323fd8c6131912).

Key discovery: the SEFCRI 2012–2016 fishery-independent reef assessment is directly relevant to adult White Grunt habitat validation. It covers 1,360 PSUs, more than 1.2 million fish, and reports southeast Florida White Grunt mean occurrence 43.8% and mean density 1.89 fish/SSU. The survey area spans Martin County to Government Cut, with 177 m² SSUs, and includes habitat/depth/relief stratification.

NOAA NCEI also lists public analysis-ready CSVs:
- 2016 SEFCRI file (18 MB), NCEI accession 0169400.
- 2021 SEFCRI file (17 MB), NCEI accession 0253454.
Both use 7.5 m radius stationary point counts and include coordinates, depth, habitat, rugosity or habitat context, species, lengths, and counts. Analysis-ready data include zeros at surveyed SSUs; a zero must only be interpreted after confirming the surveyed-unit join. A missing row is not a non-detection.

Critical limitation: the 2012–2016 report notes that early juvenile (0–5 cm) fish are poorly represented by the point-count approach. The currently exposed SECOORA FWC FIM subset includes White Grunt but its current subset is Sarasota Bay only, not South Florida.

**Pilot scope refined:** adult reef/hardbottom model first. Juvenile seagrass nursery remains separate until local nursery observations are found. The 2021 data are a promising temporal holdout if earlier observations are used for development, but remain within the NCRMP/RVC survey family.

The CSVs were identified but not downloaded or ingested. Row-level counts, species code, coordinates, and zero records remain unverified. No model factors or production settings changed.


## Consolidated NOAA RVC ERDDAP source identified | 2026-11-30

Expanded [WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md](WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md), commit [72adde7](https://github.com/markeetox/LUPITA/commit/72adde793a32e06d265c6cce02dd9a3b2a75c82b).

Found NOAA NCEI's consolidated `CRCP_Reef_Fish_Surveys_Florida` ERDDAP table:
- 2014-05-06 through 2024-11-26.
- Survey footprint 24.4306–27.18972° N and 83.10363–79.9938° W.
- Includes coordinates/date, depth, habitat code and description, rugosity, subregion, species scientific/common names and code, length, count, time seen, region, and protection fields.
- `NUM` includes zero in its metadata range; parent NOAA RVC metadata states zeros are added at surveyed SSUs in analysis-ready products.

The ERDDAP metadata page is accessible, but the constrained row query was not accessible from this environment. No White Grunt-specific row counts or coordinates were extracted. This is now the preferred candidate for a reproducible row-level validation extraction, ahead of separately downloading the 2016/2021 files.

No profile or production behavior changed.


## White Grunt juvenile-stage and seagrass sources audited | 2026-11-30

Expanded [WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md](WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md), commit [42ba540](https://github.com/markeetox/LUPITA/commit/42ba540b5e8a174f5f84d4c65995b5c25056eafc), and pilot design, commit [8932f11](https://github.com/markeetox/LUPITA/commit/8932f11fe1cbd7cff02f26cc1e71a949d56cd356).

New findings:
- NOAA's 2007 Florida Bay juvenile fish report summarizes 1,606 White Grunt collected by otter trawl in Florida Bay basins during 1984–2001; most were juvenile stages, with strong basin/stratum differences. These are historical regional summaries, not current site-level Biscayne observations.
- The same report summarizes Lindeman (1997) Biscayne Bay habitat use: recently settled fish use attached/detached seagrass and macroalgae, invertebrate assemblages, and sedimentary habitats; 15–50 mm SL juveniles additionally use exposed hardbottom and mangrove prop roots; >50 mm SL juveniles use mangrove prop roots and invertebrate assemblages and were absent from attached seagrass/macroalgae in that study.
- FWC statewide seagrass MapServer layer 15 is public polygon data with source date/metadata attributes and continuous/patchy categories. Component source dates range 1987–2025; compilation is complete as of August 2026 data available to FWRI. Not all areas are mapped, and the dataset is not appropriate for time-series comparison or navigation.
- FWC FIM is a strong candidate for juvenile fish data (monthly stratified-random estuary surveys, ~10,000 net deployments/year, species/length/count/location/water quality/habitat metrics), but SEACAR Program 69 requires request-based access and valid email/organization/purpose. The current SECOORA subset is Sarasota Bay only. No request/contact was made.

Juvenile model scope refined into at least three distinct length-stage habitat states: recently settled, 15–50 mm SL, and >50 mm SL. A single seagrass factor cannot represent all juvenile stages.

**Adult reef/hardbottom remains the first pilot.** Juvenile nursery remains separate and deferred until accessible South Florida survey data and stage-specific validation are available. No production or profile changes.


## White Grunt RVC extraction utility implemented | 2026-11-30

Added:
- `scripts/audit_white_grunt_rvc.py` (commits [162175f](https://github.com/markeetox/LUPITA/commit/162175ff1761fedb5e9a9d4e34c739e680871497), [3cdc196](https://github.com/markeetox/LUPITA/commit/3cdc196b2455b87f62f1575c1c8354f90b8253f3), [94ebf95](https://github.com/markeetox/LUPITA/commit/94ebf9502bb17347855942b9fb69ec33695fe65f), [b19ce17](https://github.com/markeetox/LUPITA/commit/b19ce1743acf803f5e2d2098e62c0b98fe21f1ab)).
- `tests/test_white_grunt_rvc.py` (commits [ad60bd9](https://github.com/markeetox/LUPITA/commit/ad60bd9ef2f81d93532914c4f8033841aac368de), [0517585](https://github.com/markeetox/LUPITA/commit/05175853f7cb44d3303c361a48e5e1b01c5a4ae9), [feed170](https://github.com/markeetox/LUPITA/commit/feed170a28ee5c1394325eb213cc970a95714e7f), [559e6ed](https://github.com/markeetox/LUPITA/commit/559e6ed7b9eda48ac2d4eb547b3c41c66538bb62)).

The extractor queries NOAA NCEI's consolidated ERDDAP table by scientific name, region, and year; writes a local CSV subset and JSON diagnostic summary; and is not connected to production scoring. It defaults to `Haemulon plumierii`, region `SEFCRI`, years 2014–2024, with optional alternate scientific-name spelling. It reports station groups, positive/zero-only station groups, habitat, depth, length, and coordinate ranges. It does not infer absence from missing rows; zero-only groups remain provisional until the station universe is verified. The `-9` missing-length sentinel is excluded from length ranges and counted separately.

Validation passed: [workflow run 46422372523](https://github.com/markeetox/LUPITA/actions/runs/46422372523), **346 passed, 115 warnings**, and species audit succeeded.

Run when network access is available:
```bash
python scripts/audit_white_grunt_rvc.py --region SEFCRI --start-year 2014 --end-year 2024
```

No raw fish observations have been downloaded or committed. Row-level counts, stations, species code, and zero semantics remain unverified. No production factors, scores, or profiles changed.


## White Grunt parent-file download reliability | 2026-12-01

Manual audit run [46684710115](https://github.com/markeetox/LUPITA/actions/runs/46684710115) passed the ERDDAP extraction (5,250 rows; 2,066 SSUs; 944 positive; 1,122 zero-only candidates) but failed while downloading a year-specific NOAA parent CSV. The redirected request returned HTTP 502 Proxy Error before any parent comparison ran. The uploaded artifact therefore contains the ERDDAP extraction only; no parent validation result exists yet.

Updated `scripts/validate_white_grunt_parent_rvc.py` to retry transient HTTP/network failures (including 502, 503, 504, 429 and timeouts) up to five attempts, honor Retry-After, use bounded exponential backoff, and write downloads to a temporary file before atomic replacement. Non-transient HTTP errors fail immediately. Added tests for retry-after-502 success and immediate 404 failure in `tests/test_white_grunt_parent_rvc.py`.

Change commits: [da82b6c](https://github.com/markeetox/LUPITA/commit/da82b6cf8e909665e13cf1123666b4911792b27e), [d583cd2](https://github.com/markeetox/LUPITA/commit/d583cd271b7270ce57e4741088f9002e50bd7df0). Python CI run [46686517851](https://github.com/markeetox/LUPITA/actions/runs/46686517851) was in progress when this status entry was written. No production model, source endpoint, or scoring behavior changed.

Next: confirm CI passes, then rerun the manual White Grunt audit on current `main`. If NOAA continues returning 5xx, investigate alternate official NCEI download paths or retrieval through the NOAA archive listing rather than weakening the SSU matching rules.

## 2026-12-01 | White Grunt parent validation now isolates source failures by year

Updated `scripts/validate_white_grunt_parent_rvc.py` so each year-specific parent CSV is downloaded, parsed, and compared independently. A failed 2014 source no longer prevents 2016 or 2021 from being validated. The JSON report now records:
- `overall_status`: `complete`, `partial`, or `failed`;
- successful and failed year counts;
- successful year comparisons in `results`;
- per-year `source_errors` with year, URL, filename, exception type, and error message.

The validator still fails closed for each affected year: an unavailable or malformed source is marked unvalidated, never treated as zero evidence. Successful years remain usable as year-specific evidence only. This is research-only and does not change the NOAA ERDDAP extractor, production endpoints, species profiles, scoring, or model behavior.

Added regression tests for a 2014 download failure followed by successful 2016/2021 processing, all-success, and all-failure outcomes. Code commit: `85a58f0`; test commit: `52a64ac`. CI validation is pending. After CI passes, rerun the existing manual workflow and inspect its artifact for partial-year results.



## Longitude eligibility fix verified in published predictions | 2026-12-01

Published-output comparison completed for [Pull Ocean Data run 46715081697](https://github.com/markeetox/LUPITA/actions/runs/46715081697), published data commit `7dcdd8f`. Compared the new `fish.json` (generated 2026-12-01 18:29:10 UTC) with the previous data-branch snapshot at `144ced2` (2026-11-30 21:16:06 UTC).

The new export has **zero spots outside configured species latitude or longitude ranges**. The previous snapshot had 52 longitude violations across 18 species and zero latitude violations. All 52 invalid named-site records are now excluded.

Counts: total spots 942 → 870; named-site spots 254 → 199; grid spots 688 → 671. Of the 55 fewer named-site spots, 52 are the confirmed longitude exclusions. Three additional previously in-range Bluefish sites did not appear in the new refresh; this is a separate between-refresh prediction change and is not attributed to the longitude filter. Grid count changes are also separate from the named-site longitude filter.

The workflow completed tests, catalog generation, prediction generation, and publication. Pipeline health is degraded solely by stale chlorophyll (342.5 hours); no critical issues or recorded errors, and predictions were refreshed. See [LONGITUDE_FILTER_PUBLISH_VERIFICATION_2026-12-01.md](LONGITUDE_FILTER_PUBLISH_VERIFICATION_2026-12-01.md) for the full comparison and species breakdown.

**Status:** longitude filtering is verified in the published output. No further scoring, factor, threshold, profile-range, habitat, or source-endpoint changes were made. Next: continue the South Florida White Grunt pilot with verified habitat geometries and independent validation before activating additional factors.

## Named-site confidence now exposes biological evidence uncertainty | 2026-12-01

Reviewed the 20 profiles from the 2026-11-16 named-site SST evidence audit against the current `main` implementation. All 20 remain `sites` models with one active `sst_c` factor (`weight: 0.35`, `gate: true`, `required: true`). Their current factor statuses are 1 `sourced`, 14 `partly_sourced`, and 5 `provisional`; all have species-specific factor references. The validator already separates `partly_sourced` weight from elevated uncertainty (`provisional`, `estimated`, `unsourced`, `needs_source`, missing/invalid status, or unusable source metadata), and labels these profiles as temperature-only pilots.

Found a transparency gap in runtime confidence: `pipeline/sites.py` exposed `value_status` and `value_notes` in factor diagnostics, but `confidence_basis` considered only model-input count, environmental coverage, and explicit profile caps. Updated named-site confidence diagnostics so `partly_sourced` factors add `partly_sourced_biological_evidence`, while provisional/estimated/unsourced/needs-source/missing statuses add `provisional_biological_evidence`. Existing one-factor profiles remain Low confidence; this makes the evidence limitation explicit rather than changing the score.

Added regression coverage in `tests/test_species_v2.py` for both statuses and documented the behavior in `docs/species-validator.md`.

**No score calculation, factor weight, temperature range/ideal, gate, required flag, data input, site eligibility, or prediction ranking changed.** Next: confirm the Python CI run passes and inspect its species-audit artifact for the 20-profile evidence breakdown.


## FWC regional GIS artifact inspected | 2026-12-01

The rerun of [Biscayne Bay GIS geometry audit run 46734439743](https://github.com/markeetox/LUPITA/actions/runs/46734439743) succeeded with all 13 steps passing. Its uploaded artifact now retains all five FWC source inventory outputs. The 11,487 Unified Reef Map polygons are identical geometries across Level 0, Level 1, and reef-detail views (same OBJECTIDs and geometry hashes), so these are one integrated dataset with alternative class detail, not three independent samples. Level 0 counts: 3,962 sediment, 3,680 seagrass, 2,880 coral reef/hardbottom, 812 artificial, 84 not classified, and 69 dredged/excavated. Eight source footprints span 2002–2013; URM v2.2's 2025 release date must not be mistaken for each component's mapping date. The 660 artificial reef records are deployment points, not verified current structures or fish occupancy.

Next: descriptive spatial overlay of positive White Grunt SSUs only against one canonical URM polygon set. Keep SEFCRI habitat labels separate from FWC UC classes; use authoritative YEAR, Date_UTC, and survey coordinates. The 1,122 zero-only candidate SSUs remain excluded from absence labels pending parent SSU validation. Biscayne ecological subregion boundary geometries remain pending validation. No production model/scoring behavior changed.


## White Grunt positive-SSU overlay completed | 2026-12-01

A research-only point-in-polygon comparison matched all 944 positive White Grunt SSUs to exactly one FWC Unified Reef Map Level 1 polygon. FWC classes: Aggregate Reef 393, Ridge 294, Pavement 136, Individual/Aggregated Patch Reef 73, Unconsolidated Sediment 43, and Scattered Coral/Rock in Unconsolidated Sediment 5. All matched polygons carry source attribution `SE Florida NSU, v2015`; the returned source-footprint inventory has no exact matching source label, so provenance/footprint metadata must be resolved before any vintage or scale claim. The original SEFCRI habitat field remains separate from FWC classes.

This is a descriptive overlay of positive survey locations, not independent validation, habitat preference, occupancy, absence, or suitability. The 1,122 zero-only SSU candidates remain excluded pending parent SSU validation. Full methods and cross-tab: [WHITE_GRUNT_FWC_POSITIVE_SSU_OVERLAY_2026-12-01.md](WHITE_GRUNT_FWC_POSITIVE_SSU_OVERLAY_2026-12-01.md). No production scoring or prediction behavior changed.


## NOAA RVC API migration discovered | 2026-12-04

The NOAA-SEFSC maintained RVC R package documents a February 2026 server migration. Its current `R/api.R` sets the default data server to `https://ncrmp-data-entry.fisheries.noaa.gov/rvc_analysis20/` and documents year/region analysis-ready sample ZIP requests at `/samples/index.zip?year={YEAR}&region={REGION}`. The package README identifies version 2.0.0 and instructs users to reinstall after the server move. This is a stronger candidate than repeatedly retrying the older NCEI archive URLs, but it is not yet a validated replacement source.

The package documents fields including `PRIMARY_SAMPLE_UNIT`, `YEAR`, `MONTH`, `DAY` (EST), `STATION_NR`, `SPECIES_CD`, `NUM`, and `REGION`. The existing LUPITA validator expects the corresponding year/month/day fields with different capitalization and compares the SSU date key. Exact headers, timezone/date equivalence, complete SSU universe, and explicit zero-row semantics must be verified from actual year-specific payloads before adapting the validator.

The new host could not be fetched from the current web/container environment; local DNS failed before an HTTP request. This is not evidence that NOAA's host is down. Workflow run #15 did not test the migrated host. Documented in [WHITE_GRUNT_NOAA_RVC_API_MIGRATION_2026-12-04.md](WHITE_GRUNT_NOAA_RVC_API_MIGRATION_2026-12-04.md).

**Next:** with approval, add a non-blocking bounded probe for the documented 2014, 2016, and 2021 SEFCRI sample ZIP routes to the existing audit workflow. Do not change validator URLs, matching rules, date handling, or production sources until downloads and schema/SSU semantics are verified. All 1,122 zero-only candidates remain provisional. No production model or prediction behavior changed.


## NOAA RVC migrated API diagnostic implemented | 2026-12-04

Added research-only script `scripts/probe_noaa_rvc_api.py` and regression tests `tests/test_probe_noaa_rvc_api.py`. The script requests the NOAA package-documented SEFCRI sample ZIP for 2014, 2016, and 2021, caps each archive at 250 MiB, saves successful ZIPs as workflow artifacts, inventories archive members/CSV headers/row counts/region counts, and reports White Grunt (`HAEPLUM`) row counts and observed `NUM` values. It records failures per year without aborting the diagnostic. It does not classify absences or adapt the validator.

Integrated the diagnostic and its focused pytest into the existing manual White Grunt RVC audit workflow as non-blocking steps. Existing NCEI parent validation remains unchanged. Trigger the existing **White Grunt RVC audit** workflow manually with the standard SEFCRI/2014–2024 inputs; leave the legacy-archive-only toggle off. Inspect the `noaa-api-probe.json` report and any downloaded ZIPs in the artifact. The job may still report failure later if the legacy NCEI parent validator times out; that does not erase the new diagnostic result.

No production source, scoring, model, prediction, or NOAA endpoint was changed. The 1,122 zero-only candidates remain provisional pending explicit parent SSU validation and date-key equivalence checks.


## White Grunt audit workflow decoupled from legacy ERDDAP failure | 2026-12-04

Manual run #17 failed before the migrated NOAA RVC API diagnostic could execute. The first step, `Extract NOAA RVC observations`, failed while querying the existing NCEI ERDDAP dataset with HTTP 404; GitHub then skipped all subsequent steps, including the new API probe. This is a retrieval failure from the legacy ERDDAP path, not a failure of the new diagnostic. The separate Python test workflow passed.

Updated `.github/workflows/white-grunt-rvc-audit.yml` so the ERDDAP extraction is an independent, continue-on-error step. The parent validator now runs only when that extraction succeeds. The migrated API test and probe can therefore execute even when the old ERDDAP route returns 404, and the artifact upload still runs. This changes workflow control flow only: no source URL, data interpretation, SSU matching, zero semantics, validator logic, or production model behavior changed.

**Next:** rerun the existing White Grunt RVC audit workflow with the same SEFCRI/2014–2024 inputs and legacy-archive-only toggle disabled. Inspect the `noaa-api-probe.json` report and downloaded ZIPs. A successful workflow run will mean the diagnostic completed, not that the API data has been approved for parent validation. The 1,122 zero-only SSU candidates remain provisional.


## White Grunt audit run #18: ERDDAP isolated, test dependency missing | 2026-12-04

Run #18 (`47361827167`) confirmed the prior workflow-control repair worked: the ERDDAP extraction still returned HTTP 404, but because it is non-blocking the workflow continued. The official NCEI parent-source diagnostic also ran and recorded request timeouts for 2014/2016 and a slow 302 redirect followed by timeout behavior for 2021. These are retrieval diagnostics only; they do not validate archive contents or SSU zero semantics.

The migrated NOAA API probe did **not** execute. The workflow stopped at its preceding test step because the runner did not have `pytest` installed (`No module named pytest`). The probe was skipped as a consequence. Added an explicit `python -m pip install pytest` step before the focused test. Workflow-only fix; no scientific interpretation, source endpoint, validator, model, scoring, or prediction behavior changed.

**Next:** rerun the existing workflow. Confirm the focused test passes and inspect `noaa-api-probe.json` plus the downloaded sample ZIP artifacts. ERDDAP remains unavailable through its current query route; parent archive retrieval remains slow/unreliable. The 1,122 zero-only SSU candidates remain provisional.


## White Grunt migrated NOAA API run #19 reviewed | 2026-12-04

The corrected existing workflow ran successfully and the migrated NOAA RVC API probe downloaded/inspected SEFCRI 2014, 2016, and 2021 ZIPs (HTTP 200). The legacy ERDDAP extraction still returned HTTP 404; legacy NCEI parent CSV probes timed out. The migrated API test passed and its probe ran independently. Full evidence: [WHITE_GRUNT_NOAA_RVC_API_RUN_2026-12-04.md](WHITE_GRUNT_NOAA_RVC_API_RUN_2026-12-04.md).

The three migrated API files contain 287,786 / 190,423 / 170,580 rows and 1,356 / 1,480 / 797 White Grunt rows for 2014 / 2016 / 2021. API composite SSU keys (PSU, station, calendar date, region) match the previous ERDDAP extract exactly for all 605 / 570 / 305 SSUs in those years. Every SSU in each full parent CSV has an explicit White Grunt row. API dates match ERDDAP Date_UTC calendar dates exactly for these tested years.

Important: NUM classification agrees for all 2014 and 2016 SSUs (344 and 272 zero-only; 261 and 298 positive). In 2021, API has 141 zero-only and 164 positive SSUs, while ERDDAP has 235 zero-only and 70 positive; 94 SSUs change from ERDDAP zero-only to API positive. The same keys and row counts exist, so this is a NUM/source-content disagreement, not a key-coverage issue. Cause is unresolved. Do not use the disputed 2021 ERDDAP zero labels as absences or silently choose one version.

Next: investigate the 2021 NUM discrepancy and NOAA's analysis-ready zero semantics; then compare the remaining 2014–2024 years through the migrated API. Only then adapt the research-only parent validator. No production model, profile, scoring, NOAA endpoint, or prediction behavior changed.


## 2026-12-04 | South Florida named-site layer diagnostics added in shadow mode

Added a non-scoring site-by-layer coverage inventory for the 15 South Florida inlet, cut, and flat locations used by the Bonefish/Permit pilot. It samples SST, SST gradient, chlorophyll, chlorophyll gradient, bathymetry, bottom slope, bottom curvature, current speed, and current convergence inside each configured site radius. Chlorophyll uses its primary source grid before SST alignment when available; other fields retain their actual grid role and source metadata. Aligned grid spacing is reported separately from native source resolution and configured stride.

The diagnostics are attached only to `data/live/latest.json` under `research_diagnostics.named_site_layer_coverage`. They are explicitly research-only and do not feed `fish.json`, API v1, factor scoring, confidence, site eligibility, or publication ranking. Missing or unmapped inputs remain unknown. The sampler crops grid axes to each site buffer before calculating distances to keep the audit bounded.

Focused tests cover buffer statistics, South Florida site/kind filtering, native chlorophyll grid selection, and unknown-layer behavior. Next: inspect the automatic Python CI run, then review the next existing Pull Ocean Data output for per-site coverage and resolution. NOAA chlorophyll/ETOPO retrieval issues remain documented for later; this change does not modify their endpoints or retry behavior.


## 2026-12-04 | NOAA RVC run #20 reviewed; lineage work deferred

Reviewed [White Grunt RVC audit run #20](https://github.com/markeetox/LUPITA/actions/runs/47403980536) and retained its detailed results in [WHITE_GRUNT_NOAA_RVC_API_RUN_20_2026-12-04.md](WHITE_GRUNT_NOAA_RVC_API_RUN_20_2026-12-04.md). The migrated API returned seven of eleven requested years (2014, 2015, 2016, 2018, 2021, 2022, 2024). Each successful year had 100% target-species SSU coverage: 3,064 SSUs total, 1,478 positive and 1,586 explicit zero-only candidates; zero missing target rows, invalid keys, invalid NUM rows, or unknown target NUM SSUs. Years 2017, 2019, 2020, and 2023 returned HTTP 404 from this route.

The 2021 migrated API versus legacy ERDDAP NUM discrepancy remains unresolved: 94 SSUs change from legacy zero-only to migrated API positive. Legacy ERDDAP extraction still returns 404 and official NCEI parent archive retrieval still times out. Per owner decision, this source-lineage work is deferred and will not block model development. Do not use disputed 2021 zero-only rows as confirmed absences or calibrate absence response from them. The four unavailable years are not evidence of no surveys.

Python CI after the shadow site-diagnostic implementation passed: [run #682](https://github.com/markeetox/LUPITA/actions/runs/47406406400), **382 passed, 0 failed**, 115 warnings. The new South Florida named-site coverage diagnostics remain research-only and do not change production scores or eligibility.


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


## 2026-12-04 | Pull Ocean Data #265 verifies published FWC habitat diagnostics; environmental grid support is sparse

Inspected [Pull Ocean Data run #265](https://github.com/markeetox/LUPITA/actions/runs/47412956970), dispatched against main commit `8c1d517c758d41bd1072e4aa8d52bd9fe40b64ae`. The workflow completed, ran the full test suite (**384 passed, 0 failed, 115 warnings**), regenerated predictions, and published the new diagnostics to the `data` branch (publication commit `01098e1`). The published `latest.json` contains `research_diagnostics.named_site_layer_coverage` with all 15 pilot sites and all nine environmental layers.

FWC Unified Reef Map v2.2 is loaded and all 15 sites have mapped Level 0 habitat coverage. Coverage ranges from 32.84% (Boynton Inlet) to 99.90% (Featherbed Bank). Site-specific seagrass, soft-bottom, hard-bottom, dredged, and artificial category coverage is retained; unmapped area remains unknown. This confirms the new FWC diagnostic is published and usable as descriptive habitat context.

The environmental grid diagnostic exposes a major scale limitation: only five of the 15 sites contain any sampled SST/depth/current cells, generally a single grid cell. Ten sites have no grid-cell centers inside their site buffers across all nine layers. Chlorophyll has no within-buffer samples at any site. These are sampling-support limitations, not environmental or habitat absences. The grids' aligned spacing is several kilometres for SST/bathymetry and about 19–21 km for primary chlorophyll; the current site buffers are much smaller. Do not treat one-cell values as stable site distributions or infer local gradients from them.

The pipeline health is `degraded`, not fully healthy: predictions refreshed, zero critical issues, current layer partial; chlorophyll is stale by 391.9 hours and currents delayed by 67.9 hours. NOAA HF Radar primary dataset `ucsdHfrE2` returned HTTP 404 (unknown dataset ID); timestamp-qualified satellite altimetry fallback `nesdisSSH1day` was used for currents. The optional-source issue did not block publication. The GitHub Pages action's initial `git remote rm origin` message (“No such remote”) is harmless initialization noise: it immediately adds the remote, commits, and successfully pushes the `data` branch.

Next: retain FWC habitat as the first measurable local Bonefish flat-context observation; do not use sparse one-cell environmental samples as local predictors. Design a separate, explicitly distance-tagged regional environmental-context sampler (or use coarser spatial units) before treating SST/current/chlorophyll as site-level evidence. This is research-only. No production score, weight, gate, threshold, endpoint, or prediction behavior changed.


## 2026-12-04 | First Bonefish shadow-observation implementation

Added a research-only Bonefish shadow output under `data/live/latest.json` → `research_diagnostics.bonefish_shadow_observations`. It keeps shallow-flat FWC coverage separate from channel/refuge, spawning movement, thermal, productivity and surface-transport dimensions. SST, primary chlorophyll and surface-current speed are sampled as nearest-cell **regional context**, with distance, cell center, aligned grid spacing/cell diagonal, source metadata, freshness/status and 0.5x/1.0x/1.5x grid-diagonal sensitivity flags. The candidate windows are diagnostic only; no inclusion threshold is selected and no site buffer is expanded. Chlorophyll prefers the primary source grid before alignment. Channel/refuge remains `not_established` even when a depth summary exists, because depth alone does not prove connected channel geometry or fish use. The output is not consumed by production scoring, `fish.json`, API v1, confidence, eligibility or rankings. Focused/full CI and first live publication review remain pending. Details: [BONEFISH_SHADOW_OBSERVATIONS_2026-12-04.md](BONEFISH_SHADOW_OBSERVATIONS_2026-12-04.md). No NOAA source or production model changes.


**CI correction:** Initial Python CI runs #685 and #686 each reported 388 passed and one failed. The failing test fixture omitted the site's latitude/longitude, so the regional sampler correctly returned `unknown`; the real named-site diagnostics include those coordinates. The fixture was corrected and a dedicated coordinate regression test added in commits `9c95a2e0b6724881ca6a762d6599b5876787fdd9` and `cc1fb012f940811923585a41e1a0c140945198b8`. A successful CI run for the corrected test commit has not yet been confirmed. Do not mark this milestone CI-verified until that is established.


**Verification update (2026-12-04):** Corrected Bonefish test fixture and coordinate regression test are now green. Python CI #687 passed **389 tests** (115 warnings); CI #688 passed **390 tests** (115 warnings). The #688 job completed all steps, including species profile audit and artifact upload. Workflow run: https://github.com/markeetox/LUPITA/actions/runs/47419833104. Reviewed the production layer-loading path: SST and current arrays are aligned to the SST reference grid; primary chlorophyll retains its own source coordinates in `chl_raw`; the Bonefish sampler uses those chlorophyll coordinates and the SST reference coordinates for SST/current. The published `data/latest.json` is still the pre-integration snapshot (`2026-12-04T19:54:15Z`, commit `d0db89d`), so live output verification remains pending the next hourly Pull Ocean Data run. The existing pipeline workflow runs hourly at minute 10 UTC and also supports manual dispatch in GitHub Actions; no new workflow was created. No NOAA source, production model or scoring behavior changed.

## 2026-12-07 | Bonefish shadow publication verified; Permit source audit

Inspected scheduled Pull Ocean Data workflow [#274](https://github.com/markeetox/LUPITA/actions/runs/47849017630), which completed successfully on main and published data/latest.json at 2026-12-07T15:03:05Z. The live research_diagnostics.bonefish_shadow_observations object is complete for all 15 South Florida pilot sites. FWC habitat is mapped at all 15; SST and chlorophyll are exposed as regional context at all 15 with distances and source metadata. SST distances are 0.522–3.443 km; chlorophyll distances are 4.203–57.021 km and the scene is stale (435.1 hours old). HF Radar ucsdHfrE2 returns HTTP 404, so surface transport remains unknown at all 15 sites. Pipeline health is degraded, but predictions refreshed and there are no critical issues. This closes the Bonefish implementation's CI and first-publication acceptance checks; it does not validate predictive skill or local environmental representativeness.

Completed a research-only Permit network geometry source audit in [PERMIT_NETWORK_GEOMETRY_SOURCE_AUDIT_2026-12-07.md](PERMIT_NETWORK_GEOMETRY_SOURCE_AUDIT_2026-12-07.md). Robichaud et al. (2026) supports seasonal, regionally structured reef-to-flat connectivity, but its data are available on request. NOAA InPort 26461 / child table 24301 initially appeared relevant, but NOAA's metadata limits the species values to the snapper/grouper complex; it is not valid evidence for Permit aggregation locations and is excluded. FWC URM v2.2 is a candidate habitat geometry source only, not aggregation evidence. USGS/NOAA Florida Reef Tract lidar products are candidates for depth-support inspection, not fish-use locations.

Next: request approved receiver/site metadata from the 2026 study authors; inspect FWC detailed habitat classes/source-map provenance and actual USGS/NOAA lidar tiles; then build a separate offshore reef-tract sampling frame only from admitted authoritative geometries. Keep the existing 15 inshore sites distinct. No coordinates, geometry, NOAA endpoints, acquisition settings, species profiles, production scoring, or predictions changed.

## 2026-12-07 | Permit habitat inventory and lidar metadata audit tooling

Added scripts/audit_fwc_permit_reef_habitat.py to extract the FWC URM v2.2 source-map footprints, reef zones, detailed unified Level 1 habitat polygons, and overlapping reef-habitat detail view within the USGS FRT lidar study-area envelope. The extraction retains provider/source and ClassLv0–ClassLv4 fields, paginates ArcGIS responses, validates polygon ring closure and WGS84 coordinate bounds, and reports source/class counts. The overlapping reef-detail layer is explicitly not additive to Level 1 totals. Added focused tests in tests/test_fwc_permit_reef_habitat.py; Python CI #47865782560 passed after this addition.

Added scripts/audit_usgs_frt_lidar_metadata.py to fetch the USGS release metadata and inspect archive response headers without downloading large raster archives. It records collection dates, spatial extent, bin size, reference systems, and archive sizes/range support when exposed. Tests are in tests/test_usgs_frt_lidar_metadata.py; CI is pending at time of this update. The public metadata describes 2016/2017 and 2019 survey epochs, a 939.4 km2 study area, and 1 m binning; this is historical partial coverage, not current continuous bathymetry.

Both audits were added to the existing manual Biscayne Bay GIS geometry audit workflow, with outputs included in its review artifact. No new workflow or branch was created. The live FWC feature extraction and USGS archive-header inspection have not yet been executed; run the existing workflow manually and inspect the resulting artifact before admitting any polygons or depth values. No aggregation coordinates, network edges, production inputs, species profiles, scores, weights, or predictions changed.

**CI verification:** Python tests workflow #693 ([run 47866395666](https://github.com/markeetox/LUPITA/actions/runs/47866395666)) passed: **400 tests**, 115 warnings; JavaScript syntax checks, species profile audit, and artifact upload also passed. An earlier #692 run found a metadata-parser regex that over-captured the horizontal datum label; tightened the parser to capture the datum token only, then #693 passed. Live FWC extraction and USGS archive-header inspection still require running the existing manual GIS workflow.


## 2026-12-08 | Single-main branch consolidation

Completed a repository-wide branch audit and consolidation. At audit time the repository had 28 refs: `main`, the generated-data export branch `data`, and 26 historical development branches. Every file path present in each historical branch tree was also present in the current `main` tree. Key habitat, layer-quality, species-validator, spatial-context, temperature-research, and Biscayne GIS modules were spot-checked; the current `main` versions contain the maintained implementations. No open pull requests remained.

Created merge commit `e4e4270d6862438d40c57f0df00e44296c977d27` with the existing `main` tree unchanged and all 25 unique historical development-branch tips recorded as additional parents. This preserves the historical commit graph without replacing current files with older snapshots. The guarded one-time cleanup workflow [#47999926906](https://github.com/markeetox/LUPITA/actions/runs/47999926906) verified that every old branch tip was reachable from `main`, found no open PRs or protected refs, and deleted all 26 obsolete development branch refs. Final branch inventory: `main` and `data` only. The temporary cleanup workflow was removed after success in commit `fd6209bdb22d726b67bb71b6f67ea8facda48b0d`.

Operating rule: all future code, research, tests, workflows, and documentation changes go directly to `main`. `data` remains only the generated publication/export target used by the existing pipeline and map client. Do not create feature, fix, or research branches.

Python CI after the ZIP-reader diagnostic change: [#47999624146](https://github.com/markeetox/LUPITA/actions/runs/47999624146) passed 404 tests; [#47999628462](https://github.com/markeetox/LUPITA/actions/runs/47999628462) passed **405 tests**, 115 warnings. JavaScript syntax validation, species profile audit, and artifact upload also succeeded.

No production scoring, weights, gates, thresholds, species profiles, prediction behavior, or source endpoints were changed by this consolidation.

## 2026-12-08 | USGS ZIP inventory findings and diagnostic follow-up

The GIS audit [#47997995739](https://github.com/markeetox/LUPITA/actions/runs/47997995739) completed successfully and uploaded review artifact [16141030236](https://github.com/markeetox/LUPITA/actions/runs/47997995739/artifacts/16141030236). The bounded ZIP inventory completed for `HabitatClips.zip`: 43 members were listed using 4,677 transferred bytes across three HTTP range requests. No member contents were downloaded or extracted.

The larger `2016_2019_LidarFiles.zip` and `2016_2019_ProcessedTINs.zip` inventories failed with `BadZipFile: File is not a zip file`. The first failure occurred before any range bytes were counted; the second occurred after 22 bytes. These are not successful inventories and do not establish that the archives are invalid. The likely issue is that Python's `zipfile` end-of-central-directory probe can swallow an underlying range I/O error and report a misleading BadZipFile exception.

Added transport-error wrapping in `scripts/inventory_usgs_frt_zip_members.py` (commit `0442d45c40a82a15455b4b149cb5939927b4f617`) and a regression test ensuring the underlying range I/O failure is preserved (commit `15396ca03f9da867cc5c6144d9e1295fd6ce923c`). The Python suite passed 405 tests. The subsequent GIS audit runs are checking the improved diagnostic; inspect their ZIP inventory output before deciding whether to change the range reader or use a different central-directory parser. No raster tiles or depth values are admitted yet.


## 2026-12-08 | USGS ZIP inventory follow-up

GIS audit [#47999624399](https://github.com/markeetox/LUPITA/actions/runs/47999624399) completed successfully and uploaded artifact [16140709043](https://github.com/markeetox/LUPITA/actions/runs/47999624399/artifacts/16140709043). The earlier ZIP inventory diagnosis is now superseded:

- `HabitatClips.zip`: 43 members inventoried; 4,677 bytes transferred in 3 requests.
- `2016_2019_ProcessedTINs.zip`: **67 members inventoried successfully**; 7,876 bytes transferred in 4 requests. Five block folders each contain small `metadata.xml` and `prj.adf` sidecars alongside large TIN structures.
- `2016_2019_LidarFiles.zip`: inventory still incomplete. The actual error is a timeout reading the final 22 bytes (`3454578614-3454578635`) of the 3.45 GB archive. This is an upstream range-request timeout, not evidence of ZIP corruption.

The inventory downloaded no member payloads and extracted nothing. Full findings: [USGS FRT ZIP inventory follow-up](USGS_FRT_ZIP_INVENTORY_FOLLOWUP_2026-12-08.md).

Added a research-only, range-backed sidecar extractor restricted to the five `metadata.xml` and five `prj.adf` files in the ProcessedTIN archive. It refuses files over 64 KiB and caps total range transfer at 2 MiB. Tests and workflow wiring are committed; Python CI #700 and GIS audit #148 were pending at the time of this update. No TIN elevation payloads, raster values, or depth surfaces have been admitted.

No production scoring, model parameters, predictions, NOAA endpoints, or acquisition settings changed.


**Verification update:** Python CI [#48000975479](https://github.com/markeetox/LUPITA/actions/runs/48000975479) completed successfully: **408 tests passed**, 115 warnings. JavaScript syntax validation, 130-species profile audit, and artifact upload also passed. The profile audit reported 130 structurally valid profiles, zero model compatibility issues, and 130 profiles still needing research/model rebuilding. GIS audit #148 remains queued behind the preceding GIS audit run; the live sidecar extraction is not yet verified.


**Superseding verification:** GIS audit [#47999628547](https://github.com/markeetox/LUPITA/actions/runs/47999628547) completed successfully; artifact [16141034105](https://github.com/markeetox/LUPITA/actions/runs/47999628547/artifacts/16141034105) was inspected. All three USGS ZIP central directories are now inventoried successfully: HabitatClips 43 members (4,677 range bytes / 3 requests), LidarFiles 60 members (5,390 bytes / 3 requests), ProcessedTIN 67 members (7,876 bytes / 4 requests). The previously reported LidarFiles final-range timeout was transient and is superseded. The LidarFiles archive contains 2016 and 2019 GeoTIFF members (~2.87 GB and ~2.82 GB uncompressed) plus small metadata/georeferencing sidecars. No member payloads were downloaded. The next workflow run [#48001011482](https://github.com/markeetox/LUPITA/actions/runs/48001011482) includes the ProcessedTIN sidecar-only extraction and is still running.


A second sidecar-only diagnostic has been added for the LidarFiles archive: `scripts/extract_usgs_frt_lidar_sidecars.py` extracts only the two GeoTIFF world files, two auxiliary XML files, and two TIFF metadata XML files. It has an exact six-member allowlist, a 64 KiB per-file cap, and a 1 MiB cumulative transfer cap; it cannot read the GeoTIFF or overview payloads. Tests are in `tests/test_usgs_lidar_sidecars.py`. The GIS workflow now runs both TIN and lidar sidecar extractors and includes their outputs in the review artifact. Python CI #702 is running; GIS audit #149 is queued behind #148. Live extraction remains unverified.


**Correction to GIS audit #149:** Although the overall run concluded successfully, log review found both USGS sidecar extractor commands failed with `ModuleNotFoundError: No module named 'scripts'`. Their `continue-on-error: true` settings masked the failures, and the artifact contains neither sidecar output. No TIN/lidar metadata was extracted. Fixed direct-execution imports in commits `658d376` and `14e2bd8`, and removed `continue-on-error` from ZIP inventory and both sidecar steps in `7044b02`. Corrective GIS audit [#152](https://github.com/markeetox/LUPITA/actions/runs/48003436517) is pending; inspect its artifact before accepting sidecar results. Geometry and candidate validation in #149 passed and remain valid. No elevation/TIN payload or model input was admitted.


**USGS lidar sidecars verified (GIS audit #157):** all six Deflate64 sidecars extracted and CRC-verified; 13,855 bytes transferred in 21 range requests. World files and TIFF XML describe 1 m grids in NAD83(2011)/UTM 17N over the shared FRT extent, with 32-bit float single-band rasters. The 2019 XML identifies NAVD88 (VCS 5703); the 2016 XML says vertical datum unknown, conflicting with the dataset-level USGS process record that says both epochs retained NAVD88/GEOID12B. This remains unresolved. No TIFF/overview payload downloaded and no elevation model input admitted. Details and exact limits are in the USGS archive follow-up. GIS audit #157 candidate build/validation passed; because it was push-triggered, rebase/persist steps were skipped and no new candidate commit was made by that run.


## 2026-12-08 | GIS audit #163: GeoTIFF header-only inspection verified

GIS audit [#163](https://github.com/markeetox/LUPITA/actions/runs/48055365157) passed on `main` commit `6570a1862bf61a4b5d5d00ddaa2dc25e5295c0b8`. The actual bounded GeoTIFF header-inspection step ran and its artifact [16164034872](https://github.com/markeetox/LUPITA/actions/runs/48055365157/artifacts/16164034872) was inspected. All job steps passed; the push-triggered candidate persistence step was skipped, so no new candidate outputs were committed by this run.

The inspector read 38,332 bytes over 9 HTTP range requests. Both TIFFs identify as little-endian BigTIFF. Their first IFD offsets are 99.042636% (2016) and 99.026872% (2019) into their respective uncompressed members, beyond the bounded 4 MiB prefix. Status is correctly `header_only_ifd_beyond_prefix`. No raster samples, full TIFF/overview payload, complete Deflate64 stream, or whole-member CRC were read/verified. Therefore the IFD tags and actual raster values remain unverified.

The same artifact confirms all five ProcessedTIN metadata/projection sidecars extracted and CRC-verified; their projection sidecars specify NAD83(2011) / UTM Zone 17N, and metadata records ArcGIS CreateTin lineage in March 2021. This is not validation of the large TIN elevation structures or their vertical reference/accuracy. Preserve the previously documented 2016 vertical-CRS discrepancy; 2019 sidecar metadata explicitly reports NAVD88 (VCS WKID 5703).

Next: assess the smaller HabitatClips archive and whether ProcessedTIN structures offer a bounded, documented way to validate elevation metadata. Do not expand TIFF decompression to chase IFDs near the end of multi-gigabyte streams. No production model, scoring, NOAA source, prediction, or export changed.


## 2026-12-08 | USGS HabitatClips and ProcessedTIN lineage checkpoint

Official USGS catalog metadata identifies HabitatClips as the original FWC Unified Florida Reef Tract Map v2.0 clipped to the intersection footprint of the 2016/2019 DEMs, with additional unclassified polygons where DEM coverage extended beyond the source habitat map. It is therefore a historical analysis mask/habitat-context layer, not a new independent survey or current map. Preserve the v2.0 lineage and treat unclassified polygons as coverage mismatch, not biological habitat. [USGS catalog metadata](https://cmgds.marine.usgs.gov/catalog/spcmsc/Seafloor_Elevation_Change_Analysis_from_2016_to_2019_along_the_Florida_Reef_Tract_USA.html).

The five ProcessedTIN metadata sidecars show Delaunay CreateTin lineage from `Diff_m Mass_Points` inputs (March 2021). Given the release's 2016–2019 elevation-change purpose, these TINs are likely difference surfaces, not absolute depth. Do not use their Z values as bathymetry unless data structure/field semantics independently establish otherwise.

Added a bounded 43-member HabitatClips extractor and tests. Python CI #718 ([run 48058110837](https://github.com/markeetox/LUPITA/actions/runs/48058110837)) passed: 420 tests, 0 failures, 115 warnings. GIS audit #169 ([run 48058110885](https://github.com/markeetox/LUPITA/actions/runs/48058110885)) is still running; inspect its artifact before accepting extracted geometry details. No production/model/scoring/source/prediction/export changes.


## 2026-12-08 | HabitatClips artifact inspected (GIS audit #169)

GIS audit #169 passed on commit `408832dc86cd642c35a4fb74bc9184f6617a79b6`; artifact `16167455643` was inspected. All 43 HabitatClips allowlisted members were extracted with ZIP CRC verification (42,928,572 uncompressed bytes). Five polygon shapefiles use NAD83(2011) / UTM zone 17N. Their DBFs contain 73 class records total, but these are class-dissolved multipart aggregates, not individual habitat patches: 31,871 geometry parts and 2,663,207 vertices. Metadata records Merge/Clip/Dissolve by `ClassLv2` and clipping to five analysis blocks.

The data dictionary attributes class definitions to FWC-FWRI Unified Florida Reef Tract Map v2.0, Class Level 2. The XML records source `UR_HabMap_2011_GM_Export` plus a footprint-derived USGS `Unclassified` layer, clipped to the 2016/2019 lidar intersection. `Unclassified` means area outside the v2.0 map; keep it distinct from `Not Classified`. This is historical derived analysis context, not a current independent habitat survey. No comparison overlay against FWC v2.2 has yet been run.

Artifact run: https://github.com/markeetox/LUPITA/actions/runs/48058110885. Candidate persistence was skipped; no new candidate data committed. No production behavior changed.


## 2026-12-08 | Historical USGS v2.0-lineage vs FWC v2.2 comparison baseline

Added research-only comparison code in `scripts/compare_usgs_fwc_habitat_versions.py` and regression tests in `tests/test_usgs_fwc_habitat_comparison.py`; GIS audit workflow now runs the comparison and uploads its JSON. Python test stage passed in GIS audit #171 after adding GeoPandas to the workflow dependencies. Full run [#48090330689](https://github.com/markeetox/LUPITA/actions/runs/48090330689) was still running at this documentation update.

Independent reproduction from the inspected #169 artifact confirms 73 historical records (51 valid, 22 invalid), 37,673 FWC v2.2 features (96 invalid overall), and 27,512 FWC features intersecting the union of the five USGS block extents (89 invalid; 27,423 valid candidates). The valid-geometry baseline produced 14,585 positive-area feature-pair intersections, totaling 290.1304 km² as a **pairwise sum**, not dissolved unique coverage. The prior preliminary count of 19,706 pairs was not reproduced and is superseded.

The largest class discrepancy is historical Seagrass Continuous: 98.1017 km² valid historical area versus 13.3966 km² pairwise intersection with valid FWC v2.2 features. This is a map-version/coverage discrepancy to investigate, not proof of ecological change. Historical Unclassified remains distinct from Not Classified and is not absence. All original labels are retained; no automatic class normalization or geometry repair was applied. Geometry-repair sensitivity and dissolved unique-area accounting remain separate gates.

Report: `docs/USGS_FWC_HABITAT_VERSION_COMPARISON_2026-12-08.md`. No production inputs, scoring, species profiles, NOAA settings, predictions, or data exports changed.


## 2026-12-08 | GIS audit #171 completed

GIS audit [#171](https://github.com/markeetox/LUPITA/actions/runs/48090330689) completed successfully on commit `d2c0c0abbecf0d29e144217b1cabf0607d6fc1b3`. All workflow steps passed, including the research-only USGS v2.0-lineage vs FWC v2.2 comparison, GeoTIFF bounded header inspection, candidate validation, and artifact upload. Artifact `16182790224` was downloaded and the comparison JSON inspected.

The workflow independently reproduced 14,585 positive-area feature-pair intersections and 290.130374 km² summed pairwise intersection area (not dissolved unique coverage). It confirmed 73 historical USGS class-dissolved records (51 valid, 22 invalid), 37,673 FWC v2.2 features (96 invalid overall), 27,512 FWC features in the union of five USGS block extents (89 invalid, 27,423 valid candidates). CRS transform to EPSG:6346 was applied. All invalid geometries were excluded without repair.

Important precision correction: Unclassified did have 35 extremely small positive-area sliver intersections totaling approximately 3.62e-6 km², not literal zero. This is negligible at the report scale and does not change the interpretation that it is a footprint-derived outside-source category, not biological absence. It remains distinct from Not Classified.

The Seagrass Continuous discrepancy remains: 98.101728 km² valid historical area vs 13.396638 km² pairwise intersection area (13.66% of historical area). This is a mapping/version discrepancy requiring investigation, not proof of ecological change. No production model or data was changed. Next gates remain bounded geometry-repair sensitivity, dissolved unique-area accounting, and source-definition review.

## 2026-12-08 | Bounded geometry-repair sensitivity implemented

Added a research-only Shapely `make_valid` sensitivity pass to `scripts/compare_usgs_fwc_habitat_versions.py`. Original geometries remain untouched. Per-invalid-feature output records validity reason, original/repaired types, validity, emptiness, area delta, and percentage delta where defined. A hard cap of 256 invalid features per source prevents unbounded repair work. A second pairwise overlay uses successful diagnostic repairs and reports its delta against the valid-only baseline; it is explicitly not unique dissolved coverage or a replacement source layer.

Added a regression test with a self-intersecting bow-tie polygon demonstrating that repair can change area and create a positive-area intersection while the original valid-only baseline remains unchanged. Added GeoPandas to `requirements-research.txt` and made changes to that dependency file trigger Python CI. Python CI [#48096558113](https://github.com/markeetox/LUPITA/actions/runs/48096558113) passed 423 tests, 0 failures, 115 warnings. GIS audit run #48096431215, which contains the updated diagnostic and test, remains queued behind an earlier GIS audit; full source-artifact sensitivity results are not yet available.

No production geometry, scoring, species profile, NOAA setting, prediction, or data export changed.

## 2026-12-08 | Dissolved unique-area accounting implemented

Added a separate unique-area calculation to `scripts/compare_usgs_fwc_habitat_versions.py`. It dissolves valid historical USGS and FWC v2.2 geometries by their original class, calculates global source unions, and reports one global dissolved common-overlap area. FWC candidates are clipped to the union of the five USGS block bounding boxes before the FWC union is measured. Per-class and class-pair results are also emitted, with explicit warnings that class-level results can overlap across classes and must not be summed as global unique totals.

Invalid source geometries remain excluded; geometry repair sensitivity is reported separately. Added an overlap regression test confirming dissolved unique area is smaller than pairwise intersection sum when input polygons overlap. Latest implementation commits: `8ef52c88bb4ddba0600c9523555b7558a8c12564` (calculation) and `35fe4357c3f6fdd8354ae739e9e4e22f8a2ffffb` (test). Python CI #48098593055 and GIS audit #48098592742 are pending. No real-source unique-area figures are claimed until the GIS artifact is inspected.

## 2026-12-08 | Conservative FWC class crosswalk source review

Reviewed official FWC sources: the 2016 Mapping Guide, the URM v2.0 User Guide, and v2.2 metadata. Confirmed that the v2.2 `ClassLv2` field is Unified Classification Level 2. FWC warns that comparisons across time can be inaccurate because of mapping conventions, collection methods, and processing differences; the URM is not a survey dataset. The mapping guide also documents scale/MMU sensitivity in seagrass and patch-reef delineation and inconsistent hardbottom classification.

Documented four conservative label variants with definition support: Dredged Excavated ↔ Dredged/Excavated; Seagrass Continuous ↔ Seagrass (Continuous); Seagrass Discontinuous ↔ Seagrass (Discontinuous); and Scattered Coral or Rock in Unconsolidated Sediment ↔ Scattered Coral/Rock in Unconsolidated Sediment. Other non-identical classes remain unmapped absent a direct definition match. `Unclassified` and `Not Classified` remain distinct and are not habitat types or absence evidence. See `docs/USGS_FWC_HABITAT_VERSION_COMPARISON_2026-12-08.md` for the decision table and source links.

Research documentation only; no source labels, geometry, production data, or model behavior changed.

## 2026-12-08 | Actual geometry-repair sensitivity results

Inspected GIS audit #48096391177, artifact 16184583910. The baseline valid-only overlay was 14,585 positive-area pairs and 290.130374 km² pairwise area. Shapely `make_valid` succeeded for all 22 invalid historical records and 89 invalid FWC candidates; all 111 outputs were valid and non-empty, with zero failures. All original invalidity reasons were ring self-intersections. Historical geometries remained MultiPolygons; FWC geometries remained Polygons.

Individual geometry area changes were effectively floating-point noise: historical net +1.3977e-12 km² (maximum absolute per-feature delta 8.9407e-13 km²); FWC net -1.1317e-11 km² (maximum absolute per-feature delta 9.4771e-12 km²). Including repaired formerly-invalid features increased the pairwise overlay to 35,033 positive-area pairs and 940.117157 km², a +649.986783 km² difference from the valid-only baseline.

This difference is an inclusion effect from previously excluded invalid features, not area created by repair. Pairwise areas may double-count overlaps and are not unique coverage. FWC invalid candidates are concentrated in Unconsolidated Sediment (35), Seagrass (Continuous) (27), and Seagrass (Discontinuous) (17). See the comparison report for full details.

Latest attribution-summary refinement is committed; Python CI #48100236714 and GIS audit #48100236776 are pending. Unique-area accounting implementation has a passing 424-test run (#48098593055), but actual source-layer unique-area figures are not yet available.

Latest Python CI #48100236714 passed **424 tests, 0 failures, 115 warnings** on commit `926d99c517033663710e46c2eb5e0b4d99e68730`, including the new repair-attribution summary test. Latest GIS audit #48100236776 is queued behind an earlier audit and will validate the current unique-area and repair-attribution output.

## 2026-12-08 | Unique-area index-alignment correction and local validation

A local validation exposed an index-alignment bug in the first unique-area implementation: assigning clipped geometries with a default GeoSeries index to the original non-contiguous FWC feature index caused Pandas to align by labels. The preliminary 150.88 km² overlap was invalid and is superseded. Fixed by constructing the clipped GeoSeries with `index=fwc_valid.index`; added a regression test using FWC indexes [7, 19].

Corrected local calculation against GIS artifact #48096391177 inputs:
- Historical valid dissolved unique area: 377.410355 km².
- FWC valid dissolved unique area within the union of USGS block bounding boxes: 2,658.825290 km².
- Global dissolved common overlap: 290.130364 km².
- Existing pairwise sum: 290.130374 km².
- Difference: 0.000009897 km² (about 9.9 m²; 0.0000034%).

Therefore the pairwise sum is effectively the same as global unique overlap for this source comparison; no material global double-counting is present. The FWC area denominator uses a broad bounding-box envelope, not an exact lidar footprint. The global common overlap is the appropriate unique comparison metric. Seagrass Continuous remains 13.396638 km² overlap from 98.101728 km² historical area (13.6559%).

The corrected code and regression test are committed. Latest GIS audit for the fixed implementation is queued; local calculations will be checked against its workflow artifact before final sign-off.

Python CI #48101861783 passed **424 tests, 0 failures, 115 warnings** on the corrected non-contiguous-index implementation.


## 2026-12-08 | Corrected USGS/FWC unique-area comparison verified

The corrected non-contiguous-index implementation completed successfully in [Biscayne Bay GIS audit #48101861767](https://github.com/markeetox/LUPITA/actions/runs/48101861767), run #179, on commit `955b521ac505cd364aff07c4ac3a9a57897b6d82`. Downloaded and inspected review artifact 16187249701, including the workflow-produced comparison JSON.

Workflow-verified values:
- Historical USGS valid-geometry dissolved unique area: **377.410355 km²**.
- FWC v2.2 valid-geometry dissolved unique area within the union of five USGS block bounding boxes: **2,658.825290 km²**. This is a broad bounding-box envelope, not the exact lidar footprint.
- Global dissolved common overlap: **290.130364 km²**.
- Valid-only pairwise sum: **290.130374 km²**, only about **9.9 m²** above the global dissolved overlap for this input set.
- **14,585** positive-area feature-pair intersections.
- Historical Seagrass Continuous: **98.101728 km²** unique area; **13.396638 km² (13.6559%)** overlaps the valid FWC v2.2 union.

The workflow output confirms the index-alignment fix and local calculations. The repair sensitivity diagnostic also confirms 111 successful diagnostic-copy repairs (22 historical, 89 FWC), zero failures, and only floating-point-scale per-feature area changes. Repaired-inclusive pairwise totals remain a separate sensitivity result, not the unique-area baseline.

The complete class-pair matrix is retained in `artifacts/usgs-frt-habitat-comparison/habitat-v20-v22-comparison.json` in the artifact. Class-level rows are non-additive across classes. The Seagrass Continuous discrepancy remains a map-version/source-coverage investigation, not evidence of ecological change. No production inputs or model behavior changed.


## 2026-12-08 | Seagrass Continuous source-lineage correction

A targeted follow-up of GIS artifact #179 traced the historical USGS Seagrass Continuous multipart record (Block03, **98.101727708 km²**) to the FWC **Florida Keys NOAA** source-map footprint (2006–2011; 1 acre MMU), which covers 100% of that historical geometry.

The FWC v2.2 valid-only baseline overlap of **13.396618 km² (13.6559%)** was incomplete for interpretation because one invalid FWC Keys NOAA feature had been excluded. FWC OBJECTID **27246** (Sand, Seagrass (Continuous), source row index 24663) is a ring-self-intersection polygon. Its original area is 432.449910108 km²; make_valid changes its area only by floating-point noise, while its repaired diagnostic copy overlaps **84.705094 km²** of the historical class. Combining valid FWC geometry with that repaired diagnostic copy produces **98.101712 km²** unique overlap, approximately 99.9999845% of the historical class area (about 15.2 m² short).

This supersedes the earlier interpretation of the 13.6559% valid-only overlap as a broad map-version/source-coverage gap. The dominant difference is explained by one invalid FWC polygon excluded from the baseline. The FWC feature source label Keys NOAA and footprint source label Florida Keys NOAA remain verbatim and are not automatically normalized. The footprint's 2006–2011 date range is source lineage metadata, not a 2025 survey date.

Added repeatable source-lineage diagnostics to scripts/compare_usgs_fwc_habitat_versions.py, passed the source-footprints GeoJSON through .github/workflows/biscayne-gis-audit.yml, and added a regression test. Python CI #733 passed **425 tests, 0 failures, 115 warnings**. Full GIS audit #48112068145 (run #183) completed successfully. Its artifact independently confirms the source-lineage output: 2,578 continuous-seagrass candidates (2,551 valid, 27 invalid); 635 `Keys NOAA` candidates (629 valid, 6 invalid); 14 valid intersecting features with 13.396618148 km² unique overlap; and invalid OBJECTID 27246 contributing 84.705094341 km² after temporary repair. Combined unique overlap is 98.101712489 km², or 99.9999845% of the historical class. The Florida Keys NOAA source footprint intersects 100% of the historical geometry. Every GIS workflow step succeeded.

All repair work remains in temporary diagnostic copies. No source geometry, production habitat, Permit network, species profile, scoring, prediction, or NOAA acquisition behavior changed.


## 2026-12-08 historical invalid-record lineage diagnostic

Added `historical_invalid_lineage` to the research-only USGS HabitatClips v2.0 vs FWC URM v2.2 comparison output. For each of the 22 invalid historical USGS records, the diagnostic applies `shapely.make_valid` to a temporary copy and records its source row index, USGS block, original class, validity reason, original/repaired geometry types, validity, area delta, FWC feature-intersection count, dissolved overlap by original FWC v2.2 class, and any intersecting FWC source-map footprints.

FWC v2.2 candidate geometries are included when valid or when a temporary repair succeeds. Within each FWC class, overlaps are dissolved before measuring area; valid FWC overlap and repaired-invalid FWC overlap are reported separately. Different FWC classes may overlap, so their areas are not additive. Each historical record is also an independent diagnostic; per-record overlap totals must not be summed as global unique coverage where historical records overlap.

A regression test covers an invalid historical polygon that, after diagnostic repair, intersects both a valid FWC feature and an invalid FWC feature repaired in a separate diagnostic copy, plus a source-map footprint. Python CI run #735 (run ID 48122882236) passed **426 tests, 0 failures**. The full GIS audit #185 (run ID 48122882376) is pending; no full-source numerical findings are claimed until its artifact is inspected.

This output is lineage and comparison diagnostics only. It does not alter source geometries, class labels, production habitat, Permit network evidence, species profiles, scoring, predictions, or data exports.


## 2026-12-08: Full-source invalid historical geometry lineage verified

GIS audit #185 ([run 48122882376](https://github.com/markeetox/LUPITA/actions/runs/48122882376), artifact 16197772040) completed successfully and its JSON artifact was inspected. The new `historical_invalid_lineage` diagnostic reports all 22 invalid historical USGS records. All 22 temporary `make_valid` copies are valid, non-empty MultiPolygons; all original validity reasons are Ring Self-intersection; maximum absolute area change is 8.94e-13 km². Every record intersects FWC v2.2 candidate geometry and has near-complete same-class overlap at displayed precision. Invalid FWC candidate repairs contribute substantial per-record overlap sums for Seagrass (Continuous) (~161.839 km²), Unconsolidated Sediment (~77.064 km²), and Seagrass (Discontinuous) (~5.397 km²); these sums are not global unique coverage and are not additive across historical records. See `docs/USGS_FWC_HABITAT_VERSION_COMPARISON_2026-12-08.md` for class-level counts and interpretation limits. Python CI #735 passed 426 tests, 0 failures. Research-only; no source geometry, production habitat, Permit model, scoring, prediction, or NOAA settings changed.


## 2026-12-08: Source dates and mapping-method lineage reviewed

Reviewed the 22 invalid historical records from GIS audit #185 against the FWC v2.2 source-footprint layer and official FWC/NOAA/NPS/NSU source metadata. Non-exclusive footprint intersections: Florida Keys NOAA 21/22 (2006–2011, 1-acre footprint MMU); Biscayne Bay NPS 8/22 (2005–2013, 0.5-acre); Biscayne/Miami-Dade NSU 5/22 (2002–2009, 1-acre); Marquesas FWC 5/22 (2006–2011, 1-acre); Broward-Miami NSU 3/22 (2002–2009, 1-acre); Hawk Channel FWC 1/22 (2012–2015, 1-acre). Source metadata reveals differing imagery dates, MMUs, methods and quality statements; the broad footprint Date_Range/MMU fields are not exact per-feature acquisition metadata. NSU footprints aggregate multiple projects, and the NPS, NOAA, Marquesas and Hawk Channel sources each have distinct mapping methods. Full details and source URLs are in `docs/USGS_FWC_HABITAT_VERSION_COMPARISON_2026-12-08.md`. This reinforces that v2.0/v2.2 differences cannot be read as ecological change without accounting for mapping conventions and integration edits. Research-only; no production changes.


## 2026-12-08: Source/class lineage diagnostic verified (GIS audit #187)

GIS audit #187 ([run 48136512120](https://github.com/markeetox/LUPITA/actions/runs/48136512120), artifact **16206148006**) completed successfully. Its comparison JSON includes all 22 historical invalid-record lineage entries and the new grouping by exact FWC v2.2 source and class. The largest summed per-record overlaps were Keys NOAA / Unconsolidated Sediment 155.969924 km²; Keys NOAA / Seagrass (Continuous) 145.524600 km²; Keys NOAA / Seagrass (Discontinuous) 70.237146 km²; Biscayne East NPS / Seagrass (Continuous) 46.044126 km²; and SE Florida NSU, v2015 / Unconsolidated Sediment 32.977351 km². These are sums of independently measured historical-record overlaps, not global unique coverage; they are non-additive and must not be treated as habitat totals. Repaired-invalid FWC geometry contributes materially to some source/class overlays, especially Keys NOAA continuous seagrass and Biscayne East NPS continuous seagrass. All repairs remain temporary diagnostics.

The same successful artifact confirms the bounded TIFF header inspector still cannot reach the first IFD within its 4 MiB decompression cap. Both 2016 and 2019 BigTIFFs report `header_only_ifd_beyond_prefix`; no TIFF tags, raster samples, complete stream, or whole-member CRC were read. This does not resolve the existing 2016 vertical-reference metadata discrepancy and is not sufficient to extract bathymetry.

GIS audit #186 ([run 48136478740](https://github.com/markeetox/LUPITA/actions/runs/48136478740)) failed on a transient HTTP Range timeout during the TIFF header inspection, after the preceding comparison had completed. Artifact finalization also received repeated HTML/non-JSON responses. Run #187 successfully repeated the workflow and uploaded the artifact. This is an external transport/finalization failure, not a failed habitat comparison.

No production habitat, Permit network, species profile, scoring, prediction, ranking, NOAA acquisition behavior, or source geometry changed.

## 2026-12-08: FWC v2.2 provider-label attribution review

Reviewed the FWC v2.2 Layer 7 schema and dataset metadata against the exact FIRST_Source labels appearing in GIS audit #187. Layer 7 confirms that its fields include FIRST_Source and FIRST_ClassLv2, and that features were aggregated/dissolved by Source, PercentBioCover, ClassLv3 and ClassLv4. These are integrated, edited source-labelled features, not necessarily untouched original provider polygons. FWC also warns that URM is not a survey dataset and that cross-period comparisons can be affected by mapping conventions, collection and processing differences.

Attribution status:
- SE Florida NSU, v2015 has a strong title/year correspondence to the Southeast Florida Benthic Habitat Update 2015 metadata. That composite includes prior mapping, 2013 imagery, 2008 lidar and 2009 NOAA bathymetry; the title year is not a single imagery date.
- Biscayne East NPS is related geographically to two separate NPS source records in the metadata: East Biscayne 2008 and Biscayne National Park 2005–2013. The exact feature-label alias is not defined.
- Biscayne East NSU is related to the listed North Miami-Dade NSU 2009 and Biscayne Bay 2005–2008 records, but the exact alias is not defined.
- Unified Patch Reef Map v1.3 is not automatically equated with the separate metadata title Unified Florida Patch Reef Map_V14 2016 or the overall URM v1.3 release.
- Keys NOAA is retained separately from the footprint label Florida Keys NOAA; source correspondence is supported, but no alias normalization is applied.

The detailed evidence/limits table and official URLs are in docs/USGS_FWC_HABITAT_VERSION_COMPARISON_2026-12-08.md. Next gate: obtain an authoritative source-label crosswalk or source geodatabase/project metadata before assigning exact aliases to unresolved provider labels. No production or source data changed.

## 2026-12-08: Biscayne National Park detailed source layer added to research inventory

Extended the existing FWC research inventory with MapServer Layer 3, the BNP Detailed Reef Map Level 1 component layer. The extractor retains the layer's Source field and FIRST_ClassLv0–FIRST_ClassLv4 values. FWC describes this component as a 2009 PhotoScience inshore map merged with an offshore Avineon map from 2008 refined by the South Florida/Caribbean Network in 2011; the inshore portion had two accuracy evaluations, and the service reports 10 m Douglas-Peucker simplification and dissolve by Source, PercentBioCover, ClassLv3 and ClassLv4.

Layer 3 overlaps the unified Level 1 layer and is a separate component view; its counts/areas must never be added to Level 7 totals. This extraction is intended to inspect exact component Source values and investigate unresolved Biscayne source-label attribution, not to assign aliases by assumption.

Code commit: ae03938641b368986c95f3c5dd90a312cf00792b. Regression test commit: db42f811be9045db094aa18decd0dc21a9850b05. GIS workflow wiring commit: 203adaea59dba836521a357b759cad111304fb5b. Python CI #740 (run ID 48145607925) passed **427 tests, 0 failures, 115 warnings**. GIS audit #188 (run ID 48145656954) is running; source counts and extraction success remain pending artifact verification. No production data or model behavior changed.


## 2026-12-08: GIS audit #188 verified BNP component source values

GIS audit #188 (run ID 48145656954; artifact ID 16210361913) succeeded on code head 203adaea59dba836521a357b759cad111304fb5b. FWC Layer 3 returned 8,506 BNP detailed habitat polygons across nine pages; all passed ring-closure and EPSG:4326 coordinate checks, and all 8,506 preserve raw `Source=Biscayne_NPS`. Class counts are retained in the comparison report.

The raw Layer 3 value `Biscayne_NPS` is not an exact string match for Layer 7 `Biscayne East NPS`; documented BNP component lineage makes the relationship relevant, but an exact alias is still unproven. Keep both labels verbatim and Layer 3 separate from Layer 7 totals because it is an overlapping detailed component layer. It is not Permit occupancy/aggregation evidence. Python CI #740 passed 427 tests, 0 failures, 115 warnings. No production or model behavior changed.


## 2026-12-08 | Production refresh blocker: required MUR SST ERDDAP access denied

The published `data/latest.json` snapshot generated at 2026-12-08 16:34:13 UTC reports `pipeline_health.status=failed` and `prediction_refreshed=false`. The required `jplMURSST41` SST grid request returned HTTP 403 from both configured ERDDAP hosts (`coastwatch.pfeg.noaa.gov` and `upwell.pfeg.noaa.gov`); the response explicitly says the runner IP is on the ERDDAP request blacklist. The existing host failover was exercised, so this is not simply a missing mirror configuration. The pipeline correctly preserved the last published predictions and published diagnostics rather than replacing them with a failed refresh.

The current workflow requests a broad North America grid (15–60°N, 138–50°W) hourly, with 5-cell stride. NOAA's response mentions frequent, identical, concurrent, or invalid requests as possible blacklist causes, but the precise trigger is not established. Do not claim the request cadence is definitively the cause.

Next operational gate: run the existing manual-only `Diagnose SST ERDDAP access` workflow (`.github/workflows/diagnose-sst.yml`) to compare metadata, a small South Florida request, and the exact production-size request against both hosts. Then either request NOAA removal of the GitHub runner IP from the blacklist (the ERDDAP response lists `erd.data@noaa.gov`) or evaluate a scientifically equivalent alternative SST source through a separate research/validation step. Do not substitute Copernicus bottom-temperature data for MUR surface SST, alter source endpoints, change request bounds/cadence, or weaken the required-SST health gate without explicit approval and evidence. The current published predictions are last-known-good, not a fresh successful prediction cycle.

Repository architecture check: GitHub currently lists exactly two branches, `main` and `data`. Keep `main` authoritative for code/config/tests and `data` as generated JSON/API publication only.


## 2026-12-08 | Unified coastal fishing access research started

Started the South Florida coastal shore-fishing source inventory on `main`. Product decision: shore access is not a separate species catalog or map. LUPITA will retain one canonical species system across all environments, with access sites, habitat context, environmental observations, species evidence and restrictions linked as distinct evidence entities. The same species may be relevant to multiple access types and environments; access filters affect reachable opportunities, not the species catalog.

Created:
- `data/spatial/coastal-fishing-access-sources.json`: versioned research source registry and evidence/non-inference rules.
- `docs/coastal-fishing-access-research-plan-2026-12.md`: architecture decision, source inventory, South Florida extraction order and acceptance gates.

Official source discovery:
- FWC Florida Fishing Pier Finder: statewide public fishing piers, jetties, fishing-specific bridges and fishing fingers; filters include county, city, feature type and pier-license provision. The public ArcGIS web map is identified, but its underlying feature service/schema and raw records have not yet been verified.
- Florida DEP Coastal Access Guide: statewide public coastal access and facility context. Public beach access is not proof that fishing is permitted.
- FWC Where to Saltwater Fish: regional named fishing destinations, species and seasonal guidance; not exhaustive and not site-specific catch evidence.
- FWC Boating and Angling Guides: regional maps, fishing piers, ramps and regulations, including Biscayne Bay, Florida Keys, Lake Worth Lagoon and Treasure Coast.

Next: inspect the FWC Pier Finder and DEP map service metadata; extract South Florida records with original source IDs; crosswalk bridges against existing NOAA geometry; verify fishing permission independently; then build a candidate inventory. No coordinates or fish-presence claims have been invented. No species profiles, scoring, predictions, production API, map behavior, NOAA configuration or `data` branch exports were changed.


## 2026-12-08 | Coastal destination candidates and DEP inlet extraction implemented

Added a research-only candidate inventory and a reproducible source-extraction path:
- `data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json` contains 16 named destinations from FWC's South Florida regional fishing guidance: four Miami-Dade, two Broward and ten Palm Beach entries. Names are retained as source labels; coordinates and site-specific fishing permissions are not inferred.
- FWC's Miami-Dade/Broward and Palm Beach habitat, species and seasonal guidance is stored at regional scope, not attached to individual destination records. Offshore and inshore/coastal species guidance remains distinct as FWC presents it.
- `scripts/audit_dep_coastal_inlets.py` queries FDEP's official Coastal Inlet Management MapServer layer 7, retains original OBJECTIDs and attributes, requests EPSG:4326 output, checks point geometry and coordinates, and writes a source metadata report plus GeoJSON.
- `.github/workflows/coastal-inlet-audit.yml` runs focused tests on relevant pushes to `main`; manual dispatch performs the network extraction and uploads a 14-day research artifact.
- `tests/test_dep_coastal_inlets.py` covers source-field expectations, invalid geometry/coordinates, source ID preservation, and regional-vs-site evidence scope.

The FDEP service and layer schema were inspected. Its points describe inlet-management context, not public access, fishing permission, navigational boundaries, species presence or fishing predictions. The manual extraction workflow has not yet been run; feature counts and actual extracted geometries remain pending artifact review.

No production species profiles, model weights, scores, predictions, API outputs, map behavior, NOAA configuration or `data` branch exports changed.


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


## 2026-12-09 | DEP public beach-access source identified and extractor implemented

- Identified the official FDEP Coastal Access Guide layer: `External_Services/ORP_APP/MapServer/1`, item ID `449259d6e7f64156880397939e7552f2`.
- Verified its Point geometry, source spatial reference WKID 102967 (latest WKID 6439), EPSG:4326 output support, pagination and schema for public access names, addresses, access status, fees, parking, ADA access, facilities, boat ramps, fishing-pier amenity and URLs.
- Added `scripts/audit_dep_coastal_beach_access.py` and `tests/test_dep_coastal_beach_access.py`. The extractor preserves source attributes and IDs, validates point geometry and WGS84 coordinates, and emits explicit interpretation limits.
- Extended the manual coastal audit workflow to run both DEP inlet-management and public beach-access extraction and upload one combined research artifact.
- The beach-access extraction is pending workflow execution. No feature count, current access status or fishing permission is claimed.
- `ACCESS_STATUS` and `FISHING_PIER` remain source attributes only. Public beach access and a listed amenity do not establish legal fishing permission or current conditions.
- No species profiles, ecological evidence links, production geometry, scores, model behavior, API outputs, predictions, NOAA settings or `data` branch exports changed.


## 2026-12-09 | DEP coastal access extraction completed

- Manual workflow [#48313031245](https://github.com/markeetox/LUPITA/actions/runs/48313031245) completed successfully on `main`; both DEP extraction steps ran and uploaded artifact `coastal-access-research`.
- DEP Public Beach Access Sites: 644 Point features, 1 page, unique source OBJECTIDs, all geometries and WGS84 coordinates validated. County counts: Broward 180, Collier 53, Lee 55, Martin 18, Miami-Dade 131, Monroe 48, Palm Beach 156, St Lucie 3.
- Core South Florida counties Miami-Dade, Broward, Palm Beach and Monroe contain 515 records. The rectangular query envelope also returns 129 records in Collier, Lee, Martin and St Lucie; this is not a strict county-filtered query.
- `FISHING_PIER` is `Yes` for 23 records across all returned counties, including 20 in the four core counties (Miami-Dade 9, Broward 4, Palm Beach 6, Monroe 1). Most records have blank/unspecified values; blank must not be interpreted as `No`. The attribute is not a comprehensive fishing-pier inventory and does not establish permission.
- Access status values: 355 `Full Access With Parking`, 250 `Full Access`, 39 `Limited Access`. These are source attributes, not independently verified current conditions.
- DEP Coastal Inlet Management: 24 points, unique source IDs, validated geometry; county coverage includes Dade 4, Broward 2, Palm Beach 4, plus Collier 8, Lee 5 and Martin 1. 18 marked managed, 6 unmanaged.
- The beach-access layer has no fish observations, species associations or catch evidence. Its points are access reference locations, not exact casting positions or surveyed shoreline geometry.
- Artifact inspected locally; no raw DEP data was committed to `main` or exported to `data`. No production scoring, predictions, species profiles or NOAA configuration changed.


## 2026-12-09 | FWC Pier Finder service discovery audit added

- Added `scripts/audit_fwc_pier_finder.py` to query the official Web AppBuilder item metadata and data, resolve its linked web map, enumerate operational FeatureServer/MapServer layers, and retrieve their schemas.
- Added `tests/test_fwc_pier_finder.py` for Web AppBuilder map-ID resolution and nested operational-layer discovery.
- Extended `.github/workflows/coastal-inlet-audit.yml` so the manual Coastal access source audit runs the FWC discovery tests and uploads `fwc-pier-finder-service-audit.json` alongside the DEP research artifact.
- Direct ArcGIS item-data inspection was unavailable from the current research interface. The automated runner audit is the next evidence-gathering step; no service URL, layer schema or feature count is claimed yet.
- No fishing feature records or coordinates were downloaded; no production access records, species profiles, model scores, predictions, NOAA settings or `data` exports changed.


## 2026-12-09 | FWC discovery implementation tests passed

- Coastal access source audit push run [#48318543526](https://github.com/markeetox/LUPITA/actions/runs/48318543526) succeeded.
- Focused tests: 15 DEP inlet tests, 14 DEP beach-access tests and 7 FWC Pier Finder discovery tests passed.
- This was a push-triggered test run. Manual extraction/discovery steps were skipped as designed; the FWC service endpoint and layer schema remain pending the manual workflow artifact.


## 2026-12-09 | FWC Pier Finder service resolved

- Manual workflow [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904) succeeded, including the app/web-map/service discovery step.
- App item: `bd38784e43d74550b682e448ef1f7a71`; linked web map: `8460570c0aa04dfb85e31499e2fd0626`.
- One operational point layer was found: `Fishing_Piers_Jetties_and_Bridges_Public/FeatureServer/0`; service item `6158f62bd4fc411f82e5d9dc58ad9238`; max record count 2,000.
- Schema includes county/name/address, source LonDD/LatDD, structure type, water body, managing entity, hours/days, condition, amenities, license provision, fees, feature verification and visit date.
- Added `scripts/extract_fwc_pier_finder_south_florida.py` to discover exact source county values and query only the South Florida target county set. Added focused tests and wired both into the manual workflow.
- Feature records have not yet been downloaded. Source points and operating attributes require current verification; this inventory is not species/catch evidence and is not a production input.


## 2026-12-09 | FWC South Florida extractor prepared

- FWC service discovery artifact from [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904) verified one point FeatureServer layer and its schema.
- Bounded South Florida extraction script, focused tests and manual workflow step are now on `main`.
- Coastal audit push run [#48319680823](https://github.com/markeetox/LUPITA/actions/runs/48319680823) passed its focused tests; manual extraction steps were skipped because it was a push event.
- Full Python CI [#754](https://github.com/markeetox/LUPITA/actions/runs/48319664634) passed 468 tests. Pagination was hardened afterward to handle exact page boundaries; the next manual run will exercise the final version.
- No FWC feature records have yet been downloaded or committed. The next step is manual workflow dispatch and review of the resulting South Florida GeoJSON and summary.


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

Reviewed the corrected FWC artifact from [workflow #48328657124](https://github.com/markeetox/LUPITA/actions/runs/48328657124) against 644 DEP beach-access points and the existing Monroe FWC locator candidates. All 133 FWC features passed GeoJSON Point/WGS84 geometry and unique-FID checks. Spatial proximity screening found 30 FWC records within 500 m of a DEP point (15 within 100 m); this is a candidate crosswalk only, not proof of same-site identity or fishing permission. Comparing the 20 Monroe FWC Map It locators with the 21 Monroe Pier Finder records found 11 within 100 m and 13 within 250 m. Several source pairs remain materially separated and are documented without reconciliation.

Three FWC records retain geometry-vs-`LonDD`/`LatDD` discrepancies (FIDs 709, 714, 715); two exact coordinate pairs remain separate records (FIDs 85/86 and 168/169). Source field completeness and freshness remain limited. Detailed distances, examples, limitations and next verification gates are recorded in [FWC/DEP Coastal Access Crosswalk](FWC_DEP_COASTAL_ACCESS_CROSSWALK_2026-12-09.md). All data remain research-only. No production, model, species-profile, NOAA/source-config or `data`-branch changes were made.


## 2026-12-09 | Coastal access crosswalk made reproducible

Added `scripts/crosswalk_fwc_dep_coastal_access.py` and focused tests in `tests/test_fwc_dep_coastal_access_crosswalk.py`. The manual Coastal access source audit now runs this crosswalk after FWC and DEP extraction and uploads the JSON report with the research artifact. It computes nearest-point distances and threshold counts, compares the 20 Monroe FWC locator candidates with Monroe Pier Finder records, and reports geometry/attribute discrepancies and exact co-located coordinate groups. It does not merge, move, delete or promote records. Push-triggered Coastal access audit [#48331526090](https://github.com/markeetox/LUPITA/actions/runs/48331526090) passed. The new crosswalk test module passed; manual extraction steps were correctly skipped on the push event. Manual workflow #48331788013 completed successfully on 2026-12-09 (artifact 16300550523). The generated crosswalk report reproduced all documented counts and preserved the three coordinate discrepancies and two co-located FID pairs. The automated output is now verified. All inputs remain research-only.


## 2026-12-09 | Automated FWC/DEP crosswalk artifact verified

Manual Coastal access source audit [#48331788013](https://github.com/markeetox/LUPITA/actions/runs/48331788013) completed successfully on `main` and generated artifact `16300550523`. All 15 workflow steps passed, including the FWC/DEP crosswalk script and artifact upload. The generated `fwc-dep-coastal-access-crosswalk.json` reports 133 FWC features and 644 DEP beach-access features; nearest DEP-point counts are 4 under 25 m, 9 under 50 m, 15 under 100 m, 23 under 250 m, 30 under 500 m and 41 under 1,000 m. Monroe comparison: 20 named locators against 21 FWC records, with 11/13/15 locators within 100/250/500 m. It independently records the same three geometry/attribute discrepancies (FIDs 709, 714, 715) and co-located pairs (85/86, 168/169). Detailed generated report and interpretation limits are documented in `docs/FWC_DEP_COASTAL_ACCESS_CROSSWALK_2026-12-09.md`. Research-only; no source records were changed, merged, exported or promoted.


## 2026-12-09 | FWC source-attribute review of flagged records

Reviewed the downloaded FWC source attributes for FIDs 709, 714, 715, 85, 86, 168 and 169. Geometry-vs-LonDD/LatDD separations are 298.4 m, 1,628.4 m and 549.0 m respectively. FIDs 714 and 715 have different names, addresses and water-body values but share one LonDD/LatDD coordinate pair. Co-located FIDs 85/86 are East/West Channel Five fishing bridge records with otherwise near-identical attributes; FIDs 168/169 are two Ft. Pierce Jetty Park names with a source managing-entity conflict (“City of Fort Pierce” vs “City of Fort Worth”). These patterns are documented as possible source-quality issues, not confirmed errors or duplicates. Direct live ArcGIS query access was unavailable in this pass, so no source-owner correction was made. Details and decisions are in `docs/FWC_DEP_COASTAL_ACCESS_CROSSWALK_2026-12-09.md`.


## 2026-12-09 | Independent authority cross-check for flagged FWC access records

Reviewed public official sources for FWC FIDs 709, 714, 715, 85, 86, 168 and 169 and documented the findings in `docs/FWC_DEP_COASTAL_ACCESS_CROSSWALK_2026-12-09.md`.

- Broward County confirms fishing from shorelines and piers at C.B. Smith Park, but does not publish a pier-level point for FID 709. Its 298.4 m geometry/attribute discrepancy remains unresolved.
- Palm Beach County confirms four fishing piers at John Prince Park and identifies Square Lake and Lake Osborne on its park map. The available official map does not establish an unambiguous coordinate-to-record crosswalk for FIDs 714/715. Their 1,628.4 m and 549.0 m discrepancies remain unresolved.
- FWC's official Florida Keys directory and individual detail page document Channel Five West at MM 71, but the directory does not list an East counterpart. No independent official evidence found in this pass proves a separate East structure for FID 85. Preserve both FIDs 85/86 pending FWC confirmation.
- City of Fort Pierce sources confirm the Jetty Park fishing jetty and state that the City leases the area under an agreement where the U.S. Army Corps of Engineers has jurisdiction. FID 169's `City of Fort Worth` manager value conflicts with City sources, but remains uncorrected. The two co-located records remain unresolved as duplicate vs alternate facility labels.

No coordinates or source attributes were changed, no records were merged or deleted, and no access records were promoted. This was public-source corroboration, not a live ArcGIS re-query or FWC source-owner response. Research-only.

## 2026-12-09 | Coastal access verification matrix implemented

- Added scripts/build_coastal_access_verification_matrix.py and tests/test_coastal_access_verification_matrix.py.
- The matrix builder consumes the audited FWC South Florida GeoJSON, DEP public beach-access GeoJSON, existing FWC named-destination candidate inventory and generated FWC/DEP crosswalk.
- Output artifact: coastal-access-verification-matrix.json. It contains separate FWC fishing-structure records, FWC regional named-destination candidates and DEP public-access reference points. Source identifiers and original source geometry/coordinate representations are retained.
- Each FWC structure has independent verification fields for site identity, managing authority, public access, fishing permission, operating status, restrictions/closures and ecological evidence. Unknown values remain unknown; every record defaults to production_eligible=false.
- Nearest DEP points and Monroe FWC locator matches are retained only as proximity candidates. Coordinate discrepancies and co-located source records are flagged, never reconciled or deduplicated.
- DEP access references are explicitly not treated as fishing permission. Regional FWC destination guidance is not treated as site-specific species evidence.
- Integrated the matrix test and manual artifact generation into .github/workflows/coastal-inlet-audit.yml. Push-triggered runs test the builder; manual runs generate the matrix alongside the existing source extracts and crosswalk.
- No production inputs, data branch exports, species profiles, model scoring, predictions, NOAA/source configuration or app/API behavior changed. Manual artifact generation and CI validation are pending the workflow run triggered by these commits.

## 2026-12-09 | First municipal authority review completed

- Downloaded and inspected the verified coastal-access artifact from workflow #48331788013 to identify exact FWC records and DEP nearest-reference IDs for the priority queue.
- FWC FID 119 Deerfield Beach International Pier is 8.32 m from DEP OBJECTID 2101. The current City of Deerfield Beach facility page identifies the fishing pier and publishes daily hours, a $4 daily fishing fee, parking and rental conditions. A temporary December 16, 2026 bait-shop/rod-rental impact is listed; it is not described as a pier closure.
- FWC FID 417 Fisher Family Pier is 36.60 m from DEP OBJECTID 1878. Current City of Pompano Beach pages document fishing access, daily hours, $7 fishing fee, pier rules and the City's statement that a Florida fishing license is not required on this pier. A separate 2026 City release documents the November 9 closure of the beach parking lot north of Atlantic Boulevard and a scheduled free shuttle.
- FWC FID 348 Naples Pier is 2.13 m from DEP OBJECTID 579. Official City sources include a stale 2018 guide closure notice, a FY2020 report stating full reopening on August 1, 2018, and 2021 pier fishing rules. Current 2026 operating/fishing status remains unconfirmed; do not label it open or closed.
- Added docs/COASTAL_ACCESS_AUTHORITY_REVIEW_2026-12-09.md and data/spatial/research/coastal_fishing/coastal_access_authority_review_queue.json. Queue ordering is a research sequence, not a fishing-quality or catch ranking.
- All proximity pairs remain candidate crosswalks, not formal same-site determinations. No source geometry or attributes changed; no records merged/deleted; no production access permissions, species-site links, scores, predictions or data exports created.



## 2026-12-09 | Coastal access verification matrix successfully built (manual run #30)

Manual workflow [#48343301463](https://github.com/markeetox/LUPITA/actions/runs/48343301463) completed successfully on `main` at `51b345d3fd6da100c211a932376276f825124e37`. All 17 substantive workflow steps passed, including source extraction, FWC/DEP crosswalk, matrix tests, matrix generation and artifact upload. Artifact `coastal-access-research` (ID `16305081169`) was downloaded and inspected. Matrix `coastal-access-verification-matrix.json` was generated at 2026-12-09T16:00:23.408744Z with 133 FWC fishing structures, 36 named destination candidates and 644 DEP public beach-access references. The artifact also contains 24 DEP inlet-management reference points and the source GeoJSON/summaries.

Validation confirmed all 133 structures retain public access=unknown, fishing permission=unknown_pending_current_authority_check, operating status=unverified_current_conditions, restrictions=not_reviewed, species presence/catch evidence=not_assessed and production_eligible=false. All 36 named candidates retain public access=unknown, permission/operations=not_verified, restrictions=not_reviewed and production_eligible=false. No record is production-eligible. Proximity remains candidate-only; public access is not fishing permission; source listings are not current operational verification; habitat is not fish presence; missing values remain unknown. No score, probability, prediction, catch-rate or species-profile association was created.

The matrix is accepted as a successful research-only deliverable. Keep it out of production and the `data` branch. Continue site-by-site authority verification. No source records were corrected, merged or deleted, and no production model, scoring, species profiles, API behavior or prediction output changed. Detailed inspection: [COASTAL_ACCESS_VERIFICATION_MATRIX_RUN_2026-12-09.md](COASTAL_ACCESS_VERIFICATION_MATRIX_RUN_2026-12-09.md).


## 2026-12-09 | Annie's Dock authority review added

Reviewed FWC FID 20, Annie's Dock, against DEP OBJECTID 2117, “East Inlet Dr. Public Dock” (8.57 m nearest-point separation). The Town of Palm Beach's adopted Ordinance 003-2025 expressly permits fishing, but not cast-netting, from the Palm Beach North End Municipal Dock also known as Annie's Dock. It prohibits fishing from other Town-owned bridges/docks, restricts fishing from Town-owned property or adjacent Lake Worth right-of-way between sunset and sunrise, and establishes a 50-yard buffer around Town lifeguarded public beaches. A Town planning document lists Annie's Dock as a passive park/open-space area maintained by Public Works for the benefit of Town residents, employees and guests.

A secondary meeting-transcript service reports Ordinance 30-2026 passed first reading 4-1 on December 8, 2026, with revisions expected before a second reading. The proposal concerns swimming, diving, jumping or entering the water from Town docks/seawalls; the final official text and second-reading outcome remain unverified. Do not infer that this proposal prohibits fishing from the dock.

Added Annie's Dock as authority review order 4 in data/spatial/research/coastal_fishing/coastal_access_authority_review_queue.json, added the evidence to docs/COASTAL_ACCESS_AUTHORITY_REVIEW_2026-12-09.md, and registered it in data/spatial/coastal-fishing-access-sources.json. FWC/DEP proximity remains candidate-only; current site conditions and the 2026 ordinance require follow-up. Species presence is not assessed and production_eligible=false.

No source geometry or source attributes were changed. No records were merged/deleted. No production access, ecological links, scores, predictions or data-branch exports were created.


## 2026-12-09 | West Palm Beach source access result

Manual source audit [#48382051181](https://github.com/markeetox/LUPITA/actions/runs/48382051181) passed all focused test steps, then the live West Palm Beach Water Resources diagnostic received ArcGIS REST **499: Token Required**. It stopped before count or sample retrieval. No records or artifact were produced. This is an authenticated-access restriction, not an empty dataset or a code/test failure.

Decision: retain the official metadata as discovery evidence only; mark public query access restricted. Do not build an extractor or attempt to bypass authentication. Reconsider only if the City supplies authorized access and reuse terms. Next source: Palm Beach County Parks and Recreation's official Fishing page, treated as a textual authority list rather than spatial data. No production or data branch changes.


## 2026-12-09 | Palm Beach County fishing named candidates

Reviewed the official Palm Beach County Parks and Recreation Fishing page and persisted 47 category-specific named entries: 15 freshwater shore, 4 freshwater pier, 19 saltwater shore and 9 saltwater pier/jetty. Repeated parks remain separate by source category. The source page's guarded-swimming-area restriction, license notes, Juno Beach Park pier admission/license note, and Caloosa/Okeeheelee Urban Fishing Program context are preserved.

Added `data/spatial/research/coastal_fishing/pbc_parks_fishing_named_candidates.json` and `tests/test_pbc_parks_fishing_named_candidates.py`. The page provides names/localities only; no coordinates or exact access points were created. All 47 records remain research-only and production-ineligible. No production/model/data-branch changes. Next: create the equivalent source-preserving named-candidate list from Broward County Parks' official Fishing guidance.


## 2026-12-09 | Broward County fishing access candidates added

Added 28 source-specific fishing access entries from Broward County Parks' official Fishing guidance to `data/spatial/research/coastal_fishing/broward_county_parks_fishing_named_candidates.json`. Distinct access modes and segments remain separate, including shore/shoreline, pier, dock, boat, bridge, boardwalk/pier, levee, canal, lake-bank and rental-boat descriptions. The source's site-level fishery context and restrictions are retained without turning general park descriptions into dated fish observations.

Added `tests/test_broward_county_parks_fishing_named_candidates.py`. All records remain non-spatial and production-ineligible because the source page supplies no exact fishing-access geometry. No species-site predictions, model behavior, production inputs or data-branch exports changed. Next: find authoritative spatial sources and current site-level authority details for Broward/Palm Beach access candidates.


## 2026-12-09 | Coastal access research layers wired into the map

Added a source-preserving map-layer publisher and tests. The publisher validates DEP public beach-access and FWC fishing-structure GeoJSON against completed source summaries, validates unique source IDs and WGS84 point/source-coordinate agreement, and writes a provenance manifest. Updated the manual coastal audit workflow so its separate publish job (the only job with `contents: write`) exports the two full source GeoJSON layers and manifest to `data/spatial/research/coastal-fishing-access/` on the `data` branch after a successful manual audit. No research source files or code are added to the data branch.

Updated `web/index.html` with independent map toggles and detail panels for 133 FWC-listed fishing structures and 644 DEP public coastal-access references. FWC is enabled by default; DEP access references are opt-in. The map labels both as research-only access evidence and explicitly distinguishes them from fishing permission and fish-presence evidence. The map layers will become visible after the user manually dispatches the coastal audit workflow and its publish job succeeds. Existing prediction data and model behavior are unchanged.

Species evidence remains a separate next layer. Do not place fish markers at access points or use park-level species guidance as exact structure sightings. Next: inventory georeferenced, source-backed fish observation/survey records and implement a distinct species-evidence layer with date, method, effort, source and spatial support.


## 2026-12-09 | FWC inshore fish survey evidence layer prepared

Added a bounded South Florida FWC/FWRI Inshore FIM SRS positive-catch extractor and focused tests. The query envelope is -82.0,-24.4 to -79.7,27.3. It validates source schema, count/pagination completeness, unique source OBJECTIDs, WGS84 Point geometry and agreement with source latitude/longitude attributes, then preserves complete source properties and emits species/gear/date diagnostics.

Added manual workflow `.github/workflows/south-florida-fish-observation-map.yml`. A separate write-scoped publish job exports only the GeoJSON and summary to `spatial/research/fish-observations/` on the `data` branch. The map now has a separate clustered FWC fish-survey layer, filtered by selected species with exact normalized canonical common/scientific-name matches. Unmatched records are excluded from display but counted in diagnostics.

This source is positive-catch-only and has no zero-catch denominator. These are fisheries-independent inshore survey stations, not beach access points, recreational catch reports or current fish-presence guarantees. The live extract and data-branch publication are pending manual workflow dispatch. No production model/profile/API/prediction behavior changed. Next: inspect the first artifact and then pursue directly beach/surf-zone species evidence.


Validation: Python tests workflow [#791](https://github.com/markeetox/LUPITA/actions/runs/48390815408) passed with 519 tests and 115 warnings; map JavaScript syntax check passed. Coastal access source audit [#50](https://github.com/markeetox/LUPITA/actions/runs/48389712203) passed focused tests, including the new map-layer publisher. No live map data has been published by these push-triggered runs; manual dispatch is still required.

Documented the five-species South Florida comparison. Bonefish and Permit remain the initial flats/reef pilot pair; Common Snook, Atlantic Tarpon and Yellowtail Snapper were added for estuary, migratory and reef/nursery contrast. The new report is `docs/SOUTH_FLORIDA_FIVE_SPECIES_EVIDENCE_COMPARISON_2026-12-09.md`. It reviews regional evidence, life-stage distinctions, the existing 15-site geometry fit, current profile factor states and scorer/data compatibility gaps. Notable findings: Bonefish/Permit remain provisional SST-only pilots; Snook/Tarpon active factors include provisional or partly sourced relationships and generic site-kind mappings; Yellowtail's active depth gate is not currently available through the named-site scorer's value-function map. No profile values, factors, weights, gates, scoring, predictions, APIs, source settings or data-branch exports changed. Next: investigate the shared 2016–2021 Everglades Snook/Tarpon telemetry dataset and inspect SEDAR 64/SEFCRI Yellowtail survey data, preserving life-stage and effort/denominator semantics.

## 2026-12-10 | Crosswalk acquisition retry hardening

Manual run [#48446802769](https://github.com/markeetox/LUPITA/actions/runs/48446802769) passed all 17 focused tests and completed the existing Yellowtail audit with prior metrics, but the new NOAA crosswalk step failed on its first official source request with a remote disconnect. Its artifact contains only the original Yellowtail audit files, not crosswalk sources or diagnostics. Added bounded HTTP retries, exponential backoff, a persistent NOAA request session and a regression test. This is transport hardening only. Await push validation, then manually rerun the [South Florida Yellowtail audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). Do not interpret the candidate join or change production eligibility until the next artifact contains source downloads and the crosswalk JSON. The 308/320/339 discrepancy and zero-only SSU interpretation remain unresolved.


## 2026-12-10 | Crosswalk input schema bug fixed

Manual run [#48571458936](https://github.com/markeetox/LUPITA/actions/runs/48571458936) passed 18 focused tests and completed the Yellowtail audit, but the crosswalk failed because its header validation compared uppercase required names with a case-folded lowercase header map. This was an internal script bug, not a NOAA source failure. Fixed the required field names and added a regression test for uppercase status CSV headers. Commits: [1963ae4](https://github.com/markeetox/LUPITA/commit/1963ae401d1628405a1ca910076f9e642f79fd80) and [711e1af](https://github.com/markeetox/LUPITA/commit/711e1afe4f840f73c59b09eb8b06d949480bf9ec). Artifact 16418401373 contains downloaded sources but no completed crosswalk diagnostic. Await push validation, then manually rerun the audit. No scientific interpretation or production behavior changed.


## Yellowtail SEFCRI intermediate/final boatlog comparison (next validation)

The next research-only audit acquisition includes NOAA InPort item 37108's intermediate SEFCRI boatlog alongside the final corrected 100 m boatlog. Both raw files are retained in the workflow artifact and recorded in the source manifest with byte counts and SHA-256 hashes.

The comparison inventories each file's actual headers and row count. Where both files contain fieldid, it compares exact trimmed field IDs, reports IDs present only in either version, and compares common-column values only for unique shared field IDs. It does not derive siteid, station or replicate fields from fieldid, assume the InPort five-character description is correct, or choose either version as authoritative. It also does not accept or alter the provisional PSU/site crosswalk.

**Validation pending:** focused tests and full Python CI must pass, followed by a manual workflow run and inspection of both source files' downloaded hashes and comparison output. No production/model/scoring changes, fish-location geometry, or data branch export.


## 2026-12-10 | NOAA boatlog acquisition decoupled from species CSV

Repeated manual run [#48596980587](https://github.com/markeetox/LUPITA/actions/runs/48596980587) passed all 25 focused Yellowtail/crosswalk tests, then failed when NCEI returned HTTP 502 Proxy Error for the primary `sefcri2014_dat2.csv`. The crosswalk stage was skipped because its candidate join requires the species audit's sample-status output; no artifact was produced.

Changed the manual workflow to acquire the independent NOAA boatlog/crosswalk source set before attempting the species CSV. The new `--boatlog-only` mode writes `boatlog_source_acquisition.json`, records per-source success/failure and hashes, and compares intermediate/final boatlogs when both are available. It does not require the species CSV, perform the candidate PSU/site join, or set production eligibility. The full crosswalk reuses successfully acquired local files and still requires the validated species sample-status output. Downloads now write to a temporary file and replace the destination only after a complete nonempty response, preventing failed transfers from masquerading as complete source files.

**Validation pending:** push-triggered focused/full CI for the decoupled acquisition path. Then manually dispatch the workflow and inspect whether the independent artifact survives a primary CSV outage. No species profiles, numeric ranges, model/scoring behavior, production inputs or `data` exports changed.


**Validation:** focused audit run [#48598620671](https://github.com/markeetox/LUPITA/actions/runs/48598620671) passed all 27 tests on the final fixture correction. Full Python CI [#48598382303](https://github.com/markeetox/LUPITA/actions/runs/48598382303) passed 546 tests with 115 warnings. These were push-triggered validation runs, so the independent live NOAA acquisition was correctly skipped. The next operational check is a manual dispatch.


## 2026-12-10 | Incremental NOAA acquisition checkpoints

Manual run [#48622781296](https://github.com/markeetox/LUPITA/actions/runs/48622781296) passed all 27 focused tests, then the boatlog-only acquisition step was cancelled at the job's 25-minute timeout. Because the acquisition report was only written after all six source attempts, the cancelled run left no report or artifact. The species CSV and full crosswalk steps were skipped.

Updated acquisition to write an atomic JSON checkpoint before downloads and after each source attempt. Each source now has an explicit `pending`, `downloaded`, `reused_existing_file`, or `failed` status; progress and successful-source counts are recorded. Corrected the completion check to recognize `downloaded` rather than the old `downloading` label. Standalone acquisition uses bounded retries and shorter connect/read timeouts, while the established default retry policy remains unchanged for the full crosswalk. Workflow timeout increased from 25 to 40 minutes so partial acquisition has a better chance to finish; incremental checkpoints protect progress if it still does not.

**Validation pending:** push CI for the latest changes, followed by a manual dispatch. No fish interpretation, candidate identifier matching, production eligibility, species profiles, scoring or `data` export changed.


**Validation update:** the first push run for this checkpoint change caught a JSON newline-escaping defect in the new checkpoint writer (run [#48671140125](https://github.com/markeetox/LUPITA/actions/runs/48671140125)); it was corrected so each checkpoint is valid JSON. Focused audit CI [#48671246798](https://github.com/markeetox/LUPITA/actions/runs/48671246798) then passed. Full Python CI [#48671246723](https://github.com/markeetox/LUPITA/actions/runs/48671246723) is still running at this update.

**Final validation:** full Python CI [#48671246723](https://github.com/markeetox/LUPITA/actions/runs/48671246723) completed successfully: **548 passed, 0 failed, 115 warnings**. The focused audit job [#48671246798](https://github.com/markeetox/LUPITA/actions/runs/48671246798) also passed **29/29 tests**. The warnings are existing image-size and Node.js deprecation notices; they did not fail CI. Next operational step: manually dispatch the South Florida Yellowtail SEFCRI audit and inspect the partial acquisition artifact, source hashes, and boatlog comparison. No production eligibility or data export is authorized by this validation.

**NOAA outage and cached-source recovery (2026-12-11):** Manual audit [#48683535016](https://github.com/markeetox/LUPITA/actions/runs/48683535016) passed 29 focused tests but all six fresh NOAA crosswalk-source requests failed (five read timeouts, one HTTP 503); the primary analysis-ready CSV returned HTTP 502. Its checkpoint artifact records 0/6 fresh downloads. This is an upstream availability failure, not an ecological result. Recovered the previous successful artifact from run #48575334204, which contains the 28.4 MB analysis-ready CSV, species dictionary, final boatlog, sampling-point inventory, journal, and dictionaries with SHA-256 hashes; it lacks the intermediate boatlog. Added a manual-dispatch input to seed the workflow from that artifact, made the species audit reuse existing files, and made the intermediate-version comparison optional when that source is unavailable. No raw sources were committed to the repo. Focused validation [#48686557623](https://github.com/markeetox/LUPITA/actions/runs/48686557623) passed **30 tests**. Next manual dispatch should use the default source artifact run ID `48575334204`; full Python CI confirmation remains pending. No production eligibility or data export is authorized.

## 2026-12-11 | Yellowtail SEFCRI identifier reconciliation

Manual workflow [#48687723902](https://github.com/markeetox/LUPITA/actions/runs/48687723902) completed successfully using the recovered source artifact cache; artifact [16476815390](https://github.com/markeetox/LUPITA/actions/runs/48687723902/artifacts/16476815390) is the latest reproducible snapshot. Focused audit tests passed 30/30, and full Python CI [#48671246723](https://github.com/markeetox/LUPITA/actions/runs/48671246723) passed 548 tests with 0 failures (115 warnings). This workflow reused previously verified NOAA source hashes; it did not establish fresh NOAA data/version currency. The intermediate boatlog remained unavailable.

NOAA metadata confirms `PRIMARY_SAMPLE_UNIT` is the PSU, `STATION_NR` is the SSU/stage within it, and the final boatlog's `REPLICATE_CD` is the diver code for one of two divers in a buddy pair. The final boatlog contains 1,213 six-character `fieldid` values, each exactly equal to four-character `siteid` + station + replicate, despite NOAA's five-character fieldid description. The 2014 analysis-ready metadata calls `PRIMARY_SAMPLE_UNIT` Numeric even though the observed values contain H/U suffixes; a later 2018 SEFCRI metadata record describes that field as Character, but still does not define H/U.

The 308 distinct boatlog site IDs match the 308 sites/PSUs reported as sampled in 2014 by the SEFCRI five-year report. Three boatlog site IDs (3291, 3313, 3900; nine station/date keys) have no corresponding numeric stem in the analysis-ready file, which contains 305 stems. Boatlog habitat/comments are recorded, but no cause for their omission is established. The InPort hierarchy does not list individual SEFCRI raw fish sample/species/substrate tables as child records, but the accession's journal explicitly describes the DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/ directory inside the full version 3.3 archive. The raw tables may therefore be present in the 115.736 MB archive despite not being separately cataloged. A new manual-only inventory workflow has been added to inspect that directory and hash the extracted sources.

See [Yellowtail SEFCRI 2014 reconciliation](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md), section 13, for field definitions, exact counts, source links and guardrails. Next: seek an authoritative provider crosswalk/definition for H/U, the three omitted site IDs, and the fieldid length discrepancy. Keep all outputs research-only; no production eligibility or `data` export.

## 2026-12-11 | 2014 SEFCRI raw archive lead and inventory workflow

The 2014 accession journal included in the recovered audit artifact explicitly documents DataArchivePackage/DataArchivePackage/RAW_Data/SEFCRI/ as the raw SEFCRI data directory. The individual raw fish sample/species/substrate files are not listed as InPort child records, but their absence from the child list does not establish that they are absent from the full archive. This corrects the earlier status note that raw-row reconciliation was not possible from the accession.

Added scripts/audit_sefcri_2014_raw_archive.py, focused tests, and manual workflow [NOAA SEFCRI 2014 raw archive inventory](https://github.com/markeetox/LUPITA/actions/workflows/noaa-sefcri-2014-raw-archive.yml). It downloads the published 0156445 version 3.3 archive, inventories archive members, selectively extracts SEFCRI raw data and fish dictionaries/original sources, and records SHA-256 hashes. It does not change analysis-ready data or production outputs. Focused archive workflow push run [#48695897598](https://github.com/markeetox/LUPITA/actions/runs/48695897598) passed 4 tests; its download step was skipped as expected on a push event. Full Python CI [#48695890950](https://github.com/markeetox/LUPITA/actions/runs/48695890950) passed 553 tests, 0 failures, 115 warnings. The archive workflow has not been manually dispatched.

A separate 2016 fish accession (0169400) lists raw SEFCRI sample/species/substrate tables and three verify_4_psu files. Its metadata says raw/verification datasets feed the analysis-ready products and recommends contacting the submitter before using raw data. This is a research lead only, not evidence that 2016 identifiers define the 2014 H/U suffixes. The 2014 accession identifies Jeremiah Blondeau as data steward and point of contact.

Next: inspect the 2014 v3.3 archive artifact, then determine whether raw sample/species/substrate/verification records resolve H/U and the three unmatched site IDs. All findings remain research-only; no production or data export.


## 2026-12-13 | NOAA archive route identified

Manual archive run [#49027803548](https://github.com/markeetox/LUPITA/actions/runs/49027803548) passed all 6 focused tests but again received HTTP 200 HTML from the accession-management endpoint. The uploaded diagnostic artifact (ID 16640096006) contains the actual OAS page links. Its page title is `prd OAS: Download accessions`, and it explicitly links to the versioned archive `/archive/archive-management-system/OAS/bin/prd/jquery/download/156445.3.3.tar.gz` and individual-file directory `/data/oceans/archive/arc0101/0156445/`. These URLs were extracted from the returned NOAA HTML; the direct TAR response has not yet been validated.

Updated the archive audit's default URL to the exact versioned TAR link published on that page and added a regression test for the default route. Next: validate focused tests and full Python CI, then manually dispatch the archive workflow. If the TAR is valid, inventory/extract only the bounded SEFCRI raw and dictionary files. If it is not, retain response diagnostics and inspect the individual-file directory route. No archive data, production data, scoring, or `data` export has been changed.


## 2026-12-13 | NOAA SEFCRI 2014 archive acquired and inventoried

Manual run [#49126022719](https://github.com/markeetox/LUPITA/actions/runs/49126022719) successfully downloaded NOAA accession 0156445 version 3.3 using the verified versioned TAR route. All seven focused tests passed; the archive was inventoried and the selective-extraction artifact uploaded ([artifact 16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612)). The prior attempt [#49027803548](https://github.com/markeetox/LUPITA/actions/runs/49027803548) still received HTTP 200 HTML from the old endpoint.

The complete package has 63 members. The SEFCRI raw directory contains two boatlog workbooks and two corrected boatlog CSVs; the analysis-ready `sefcri2014_dat2.csv` and dictionaries are also present. **No separate SEFCRI raw sample/species/substrate workbook or CSV appears anywhere in the complete version 3.3 member inventory.** Raw sample/species/substrate files exist for other survey areas (DRTO/Florida Keys), but those are not substitutes for SEFCRI records.

The corrected 100 m boatlog workbook and corrected CSV each contain 1,213 records, share the same 19-column schema, and match on every unique `fieldid`. All field IDs are six characters. This corroborates the boatlog structure but does not define H/U in `PRIMARY_SAMPLE_UNIT` or explain the three unmatched site IDs.

Detailed inventory, source hashes, limitations and next steps: [SEFCRI 2014 raw archive inventory review](SEFCRI_2014_RAW_ARCHIVE_INVENTORY_2026-12-13.md).

**Next:** request the missing 2014 SEFCRI raw sample/species/substrate and verification/crosswalk records, plus authoritative explanations for H/U and site IDs 3291, 3313 and 3900, from the NOAA data steward. Keep the 605/605 candidate join exploratory; no identifier normalization, absence labels, production eligibility, model changes or `data` export.
