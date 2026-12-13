## 2026-12-13 | 2014 paired H/U station attributes compared

Added a research-only diagnostic for all 34 paired 2014 H/U numeric stems using the analysis-ready CSV and corrected 100 m boatlog. It collapses repeated species rows only when station-level attributes agree and flags conflicting station signatures. The local source replay found 34 paired stems, 68/68 paired station keys matched to boatlog candidates, and A/B replicates at both stations for every pair. H=station 2/U=station 1 occurs in 29 pairs; H=station 1/U=station 2 occurs in five. H/U habitat codes match in 29 pairs, stratum codes in 4, rugosity codes in 6. H is deeper in 19 pairs, shallower in 12, equal in 3; visibility is higher for H in 6, lower in 12, equal in 16. The observed attributes do not establish a suffix assignment rule. Added script, four regression tests, and a manual-workflow artifact step. Full findings: [2014 H/U station-attribute audit](SEFCRI_2014_HU_STATION_ATTRIBUTE_AUDIT_2026-12-13.md).

The output remains research-only. Preserve literal H/U labels; do not infer their meanings, transfer the 2016 rule to 2014, or promote the fields into production/model inputs. No source rows, species profiles, scoring, production data, or data-branch exports changed. Local focused tests: 4 passed. Push-triggered validation is pending; no workflow was manually dispatched.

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
