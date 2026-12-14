## 2026-12-14 | Confidence-first species detail and fixed map toolbar

Updated the species detail hero to present the model's reported confidence rating as the primary signal. Environmental input coverage is shown secondarily as the percentage of active inputs available at that area; when coverage is absent it is explicitly labeled not reported. The habitat-suitability caveat remains visible: this is not catch probability.

Moved **What's in here?** into the persistent upper-left map toolbar beside the location/species controls and panel toggle. The area-results panel now sits at the bottom of the viewport, includes a close button, and automatically reruns against the current visible bounds after a pan/zoom settles while the results panel is open. The area-search button preserves its icon and uses an accessible busy state during scans.

Moved warnings into a full-width strip immediately below the fixed toolbar. When the top control panel opens, the alert strip transitions down below the panel instead of overlapping it. The panel toggle now shares the fixed toolbar and retains its open/closed arrow state.

Updated the live frontend smoke test to check toolbar membership/position, bottom alignment and close control for area results. Commits: application [12e65a4](https://github.com/markeetox/LUPITA/commit/12e65a40595f486144734557acd1b6acd130b27d), toolbar alignment [04b2cd3](https://github.com/markeetox/LUPITA/commit/04b2cd3f8f0f96225e3d2b86c7dd4f74516b3f80), smoke test [765f2bb](https://github.com/markeetox/LUPITA/commit/765f2bb746588d6ddb1f3e0b8c1ac32929d5b81b).

No ecological model, scoring, thresholds, species profiles, source data, or `data`-branch exports changed. Browser validation is pending the user's manual dispatch of the Frontend live smoke test.

## 2026-12-13 | Current map-area species finder

Implemented in [commit c5bf40e](https://github.com/markeetox/LUPITA/commit/c5bf40e75e90da1218aebb58f685c033e67df54e), with a follow-up selection-state fix in [commit 3a8b907](https://github.com/markeetox/LUPITA/commit/3a8b9072767a93d03a2180b0626d43da28093192). Added the **What is in here?** button to the top sliding panel. At zoom 7+, the action searches current viewport bounds across all published species with modeled areas. API v1 details are requested in batches of eight and cached. Results list modeled area counts by species and allow the user to select a species to load its modeled areas. When available, FWC/FWRI positive-catch records inside the viewport are reported in a separate historical-evidence section. The search tests area-center points, not polygon/viewport intersection; survey records are historical positive catches, not current predictions. Partial detail-fetch failures are disclosed. No model/scoring/source/export behavior changed. Browser validation pending.

## 2026-12-13 | Orange UI highlight

Committed [12ff7fb](https://github.com/markeetox/LUPITA/commit/12ff7fb63634d1fd809f504a325b2cd4cad68792). Updated the main UI accent and related glow, scrollbar, legend, fish-preview, and panel borders to orange. No map species colors, data, prediction logic, or exports changed.

## 2026-12-13 | Three-level habitat match overlay

Committed [7c93d71](https://github.com/markeetox/LUPITA/commit/7c93d71a6b7ecb1444a60938d146a622377a576b). Reintroduced visible color fill on modeled habitat polygons with three opacity tiers: 0.12, 0.23, and 0.38. The tier is assigned by relative rank among distinct existing habitat-match scores within each selected species, not across species. Equal scores share a tier; a single distinct score uses the middle tier; missing/non-numeric scores get no fill. The strongest relative score tier is darkest. No scoring, weights, thresholds, species data, source data, or exports changed. This is a visual expression of model habitat match, not catch probability. Manual desktop/mobile browser validation is pending.

## 2026-12-13 | Responsive frontend drawer and map controls

Committed presentation-only changes in [7205238](https://github.com/markeetox/LUPITA/commit/7205238d659e53190f8d37d7e90e7b8c5b7d883a). The fish-detail drawer now occupies about half the desktop viewport width (maximum 720 px), with 7vh vertical margins so it does not cover the entire map height. Mobile uses an inset 88vw side drawer with 8vh vertical margins. The top controls now span the full viewport width. Added themed teal/navy scrollbars, disabled horizontal overflow across the page and scrollable panels, and removed the dashed line pattern from modeled habitat-zone outlines. No model, scoring, species-profile, source-data, or export changes. Browser validation is pending; the user should manually run the frontend live smoke workflow and review fresh desktop/mobile screenshots.

## 2026-12-13 | Manual denominator audit run #49152683608

Reviewed successful workflow [#49152683608](https://github.com/markeetox/LUPITA/actions/runs/49152683608) and downloaded artifact [16693736998](https://github.com/markeetox/LUPITA/actions/runs/49152683608/artifacts/16693736998). All 40 focused tests passed. The denominator JSON/CSV were generated. The audit reports 339 literal PSU strings, 305 numeric stems, 605 analysis-ready station/date keys, 308 boatlog site IDs and 614 boatlog keys. All 605 analysis-ready keys have provisional candidate matches; nine boatlog keys have no analysis-ready counterpart. The three entirely absent site stems are 3291, 3313 and 3900. The five one-station analysis-ready stems are 3057, 3102, 3149, 3256 and 3348. Exact nine unmatched keys and replicate counts are in the artifact JSON and detailed report.

Acquisition was not complete: the intermediate boatlog request timed out and the archive fallback returned HTTP 502. Manifest: 5/6 sources succeeded, acquisition_complete=false. The audit used previously verified cached analysis-ready and final corrected boatlog snapshots; this successful run proves the denominator step and output generation, not fresh acquisition of all sources. No production/model/scoring/species-profile changes or Data export.

## 2026-12-13 | 2014 SEFCRI site and SSU denominator accounting

A research-only replay compared the full 2014 SEFCRI analysis-ready CSV with the final corrected 100 m boatlog. The 2012–2016 partner-agency baseline report records 308 PSUs sampled in 2014, and its agency table sums to 308 (NSUOC 202, FWC Tequesta 50, FDEP-CRCP 23, Miami-Dade 24, Broward 9; NOAA-SEFSC and FDEP-West Palm 0). NOAA NCEI accession 0156445 separately describes 320 SEFCRI sites. The 12-site difference between those published counts remains unexplained.

The boatlog contains 308 distinct site IDs and 614 site/station/date keys. The analysis-ready CSV contains 339 literal PSU strings, 305 four-digit numeric stems, and 605 station/date keys. All 605 analysis-ready keys have provisional boatlog matches; nine boatlog keys have no analysis-ready counterpart. Three boatlog site IDs (3291, 3313, 3900) have no analysis-ready stem. Five represented stems have one analysis-ready station: 3057, 3102, 3149, 3256, 3348. The first three have a second station in the boatlog but not in the analysis-ready CSV; 3256 and 3348 have only one station in the boatlog itself. The other 300 represented stems have two stations.

This reconciles the arithmetic between the two files but does not explain missing site/station records or the published 308-versus-320 difference. Added the denominator audit script, focused tests, and a manual workflow artifact step. Detailed methods and exact key accounting: docs/SEFCRI_2014_DENOMINATOR_RECONCILIATION_2026-12-13.md. No H/U semantics, authoritative crosswalk, absence validation, production eligibility, model/scoring changes, or data export.

Validation: the manual-only research workflow's push check [#49149685954](https://github.com/markeetox/LUPITA/actions/runs/49149685954) passed all **40 focused tests**. Full Python CI [#49149666058](https://github.com/markeetox/LUPITA/actions/runs/49149666058) passed **573 tests, 0 failures, 115 warnings**. The push check intentionally skipped NOAA acquisition and denominator artifact generation; manually dispatch the workflow to produce the live denominator JSON/CSV using verified source artifact run ID 49140610865.

## 2026-12-13 | Public-source comparison of the 308 and 320 site counts

Found an August 2015 SEFCRI 2012–2014 baseline report that already records 308 sites, 35 divers, and 1,213 individual dives for 2014. Its agency table totals 308. The January 2018 SEFCRI 2012–2016 baseline report repeats 308. A separate University of Miami CIMAS Fifth Annual Report for July 2014–June 2015 states 320 sites were completed between Miami-Dade and Martin County; NOAA NCEI accession 0156445 also reports 320 SEFCRI sites. The two report families describe related monitoring activity, but none of the reviewed sources identifies the 12-site difference or supplies a site-level crosswalk. Treat this as an unresolved source-scope discrepancy, not an explained exclusion or error.

## 2026-12-13 | Live NOAA archive fallback verified

Manual workflow [#49140610865](https://github.com/markeetox/LUPITA/actions/runs/49140610865) completed successfully and, importantly, this time the acquisition manifest reported `acquisition_complete=true`. The direct NOAA intermediate-boatlog CSV request returned HTTP 503 Service Unavailable; the self-contained archive fallback then recovered the exact expected member from accession 0156445 v3.3. Manifest status: `recovered_from_archive`; extracted CSV size: 94,684 bytes; SHA-256: `ecb295fab37e74a2bf1eb05977782a3fce212873d32614963638bc9714ba9dce`, matching the previously inspected intermediate corrected CSV. The archive download was 19,174,705 bytes. The final corrected boatlog was reused from the previously verified source snapshot (104,188 bytes; SHA-256 `6f00c878b6ff606830a776fd8ff89a81faabdb224933cd73bf8df8ed19c63563`).

The research audit then completed: 287,786 source rows; 1,062 Yellowtail rows (509 positive, 553 explicit-zero); 605 SSUs; 339 literal PSUs; 34 paired H/U numeric stems. All 605 candidate SSU keys matched the provisional site/station/date join, with 604 exact coordinate matches and a maximum coordinate difference of 0.000003 degrees. H/U suffix meanings remain unestablished; no PSU normalization, absence validation, production eligibility, or Data-branch export was performed. The paired station-attribute audit again found 29 H=2/U=1 pairs and five H=1/U=2 pairs, with 68 candidate boatlog matches. Artifact: [16686909052](https://github.com/markeetox/LUPITA/actions/runs/49140610865/artifacts/16686909052).

This run verifies the live archive fallback path. It is a Yellowtail research audit, not the frontend browser smoke test; frontend desktop/mobile validation remains pending.

## 2026-12-13 | Map-first frontend refresh

The LUPITA map client now defaults to the lighter OpenFreeMap Positron basemap, with a calmer teal/navy interface palette. Replaced the glowing prediction circles and raster heat overlay with layered, contour-inspired habitat markers and species labels. The map no longer fetches or displays the legacy heat raster; its underlying published data and prediction scores remain unchanged. Selecting a habitat marker now shows a compact fish-image/name preview; tapping that preview opens the existing detailed habitat sheet. The compact map-attribution control remains visible as an information icon, with a smaller, bounded popup. Existing buoy, closure, Gulf Stream, public-access, and FWC evidence layers are retained. This is presentation-only: no prediction logic, species profiles, scoring, source data, or exports changed. Browser validation is pending via the manual [frontend live smoke workflow](../.github/workflows/frontend-live-smoke.yml).

## 2026-12-13 | Fixed archive fallback import failure

Manual audit run [#49137940479](https://github.com/markeetox/LUPITA/actions/runs/49137940479) completed its workflow successfully, but its acquisition manifest correctly showed `acquisition_complete=false`: the intermediate CSV request timed out, then the archive fallback failed because importing `scripts.audit_sefcri_2014_raw_archive` is not reliable when the crosswalk file is executed directly as a script (`ModuleNotFoundError: No module named 'scripts'`). The audit therefore used cached sources and its candidate diagnostics were not a fresh source acquisition.

Fixed the fallback by making archive retrieval self-contained in the crosswalk script: it uses the existing NOAA retry session, bounded 200 MiB archive download, 300-second read timeout, exact expected archive-member selection, 10 MiB extracted-member limit, byte-count validation, SHA-256 for archive and extracted CSV, and cleanup of temporary files. Added a direct extraction regression test using a synthetic TAR archive, in addition to the timeout-to-fallback acquisition test.

Push validation on current source commit [66f1714](https://github.com/markeetox/LUPITA/commit/66f171422b9db9704511279873c4d217212ec083): focused audit tests **38 passed** in [workflow #49140093305](https://github.com/markeetox/LUPITA/actions/runs/49140093305). Full Python CI [#49140093293](https://github.com/markeetox/LUPITA/actions/runs/49140093293) passed **571 tests, 0 failures, 115 warnings**. The push-triggered audit workflow skipped live acquisition by design. A fresh manual workflow_dispatch run is still required to verify live archive fallback. No production/model/scoring/species-profile changes or `data` export.

## 2026-12-13 | Added intermediate boatlog archive fallback

The intermediate corrected boatlog was recovered from the previously acquired 0156445 v3.3 archive artifact and compared with the final corrected 100 m file. To prevent repeat timeouts, the crosswalk acquisition script now attempts the individual intermediate CSV first, then falls back to the versioned archive if that request fails. The fallback uses the existing bounded archive downloader, selects exactly one expected SEFCRI member, enforces a 10 MiB limit, verifies the extracted size, records archive/member SHA-256 values, and removes the temporary archive. The manifest explicitly records `recovered_from_archive` as a successful acquisition status.

Added a regression test for timeout-to-archive recovery. The first push failed only because the new test fixture wrote literal backslash-n text and accidentally created an invalid final-boatlog fixture; the fixture was corrected. Focused research audit workflow [#49137619954](https://github.com/markeetox/LUPITA/actions/runs/49137619954) passed **37/37 tests**. Full Python CI [#49137619953](https://github.com/markeetox/LUPITA/actions/runs/49137619953) passed **570 tests, 0 failures, 115 warnings**. Push-triggered validation did not run live NOAA acquisition. No production/model/scoring/species-profile changes or `data` export.

## 2026-12-13 | Recovered and compared intermediate 2014 boatlog

The intermediate corrected boatlog timed out in manual workflow [#49133861399](https://github.com/markeetox/LUPITA/actions/runs/49133861399), so I recovered it from the already acquired NOAA 0156445 v3.3 archive artifact [16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612). No fresh NOAA request was needed.

The intermediate and final corrected 100 m CSVs each contain 1,213 unique `fieldid` values; all 1,213 IDs and dates match. Diver numbers are numerically identical after accounting for zero-padding. The intermediate file has 12 columns and diver names; the final file has 19 columns, explicit site/station/replicate fields, and mapped station attributes. Numeric coordinates differ on 26 replicate rows across 13 site/station keys (22 latitude rows, four longitude rows), including large latitude corrections. Four comment rows are truncated in the final file. The source files do not explain the reasons for these changes.

Decision: keep both files separate by processing stage; continue using the final corrected 100 m boatlog for the exploratory candidate crosswalk. Do not overwrite coordinates, infer correction causes, normalize H/U, or treat the candidate join as authoritative. Full details and hashes: [2014 intermediate vs final boatlog comparison](SEFCRI_2014_INTERMEDIATE_BOATLOG_COMPARISON_2026-12-13.md).

No production/model/scoring/species-profile changes or `data` branch export. The immediate timeout recovery is complete; the next improvement is to make the workflow seed the intermediate source from the verified archive artifact or acquire it with a separately bounded longer timeout, without rerunning unrelated analysis.

## 2026-12-13 | 2014 paired H/U station-attribute comparison implemented

Reopened the uploaded 2016 process archive and the previously retained 2014 crosswalk/species audit sources. Compared all 34 numeric stems represented by both literal H and U PSUs. The analysis-ready table repeats station-level fields across species rows, so the new script collapses them only when every station-level field agrees; conflicts are retained as diagnostics. The corrected boatlog is joined provisionally by numeric site stem + station + date, with A/B replicate rows and comments retained.

Results: 34 paired stems / 68 station rows; 29 H=station 2/U=station 1 and five reverse; all 68 station keys match boatlog candidates; every pair has A/B replicate rows at both stations. Habitat codes match in 29 pairs, stratum in 4, rugosity in 6. H is deeper in 19 pairs, shallower in 12, equal in 3. Visibility is higher for H in 6, lower in 12, equal in 16. The attributes vary and do not establish why H/U was assigned. The five reverse cases remain 3048, 3052, 3115, 3266, and 3277.

Added scripts/audit_sefcri_2014_hu_station_attributes.py, five focused regression tests, and a manual-only workflow step that writes a paired-site CSV and JSON summary into the research artifact. Local tests: 4 passed. Push-triggered workflow [#49133327406](https://github.com/markeetox/LUPITA/actions/runs/49133327406) passed 36/36 focused tests, including a missing-value regression test. Full Python CI [#857](https://github.com/markeetox/LUPITA/actions/runs/49133327360) passed **569 tests, 0 failures, 115 warnings**. Workflow dispatch remains manual and was not triggered by us. No production data, model, scoring, species profiles, or data export changed. See [the detailed audit](SEFCRI_2014_HU_STATION_ATTRIBUTE_AUDIT_2026-12-13.md).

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
## 2026-12-13 | Manual paired H/U audit rerun and artifact inspection

Reviewed successful manual workflow [#49133861399](https://github.com/markeetox/LUPITA/actions/runs/49133861399) and downloaded artifact [16684669509](https://github.com/markeetox/LUPITA/actions/runs/49133861399/artifacts/16684669509). All 12 workflow steps completed. Focused tests passed 36/36. The generated H/U diagnostic independently reproduced 34 paired numeric stems / 68 station rows; H=station 2/U=station 1 at 29 sites and the reverse at five; 68/68 provisional boatlog candidate-key matches; and A+B replicate availability at both stations for every pair. No inconsistent or ambiguous station records were reported. Attribute counts matched the prior local source replay: habitat equal 29, stratum equal 4, rugosity equal 6; H deeper 19/equal 3/shallower 12; H visibility higher 6/equal 16/lower 12. These findings remain descriptive and do not define H/U.

Important acquisition caveat: the intermediate boatlog source request timed out after 90 seconds. The workflow used the previously verified source snapshot for the final corrected boatlog and other cached sources; therefore, the actual audit ran successfully but the acquisition manifest reports 5/6 source requests successful and acquisition_complete=false. The intermediate boatlog was not refreshed. Do not call this a complete fresh source acquisition. No production/model/scoring/species-profile changes or data-branch export.



## 2026-12-13 | Frontend live smoke test: application checks passed; stale assertion corrected

Manual Playwright live smoke workflow [#49157600464](https://github.com/markeetox/LUPITA/actions/runs/49157600464) reached the deployed site at `https://lupita.fuglymon.com` on desktop and mobile. Both viewports successfully opened the species selector, selected Spanish mackerel, rendered nine modeled opportunity cards, verified prediction-time measured context and model-confidence/disclaimer text, panned the map and observed refreshed opportunity metadata, and opened the species detail sheet. No uncaught browser errors or failed `/api/v1/` responses were recorded before the final assertion.

The run failed at its final species-status check because the smoke script incorrectly classified Gopher rockfish as a no-favorable-areas species. The live UI reports **1 area today** for Gopher rockfish. This is a test expectation defect, not evidence of a frontend or model failure. Screenshots and `results.json` are retained in artifact [16694312854](https://github.com/markeetox/LUPITA/actions/runs/49157600464/artifacts/16694312854). Both desktop and mobile reached the same incorrect assertion; the failure screenshots show the live one-area result.

Corrected `scripts/frontend_live_smoke.mjs` to assert the observed one-area result instead of expecting “no favorable areas.” Commit: [5aefbc52f4e4ddbd5aae2bf7d570e087ea9ab557](https://github.com/markeetox/LUPITA/commit/5aefbc52f4e4ddbd5aae2bf7d570e087ea9ab557). The corrected workflow has not yet been rerun. This correction changes only the browser smoke test; no frontend application, ecological model, scoring, source data, or `data` export was changed. Next: manually rerun the [Frontend live smoke test](https://github.com/markeetox/LUPITA/actions/workflows/frontend-live-smoke.yml) and inspect the complete desktop/mobile results.


## 2026-12-13 | Requested map-first frontend layout implemented; visual verification pending

After the user reported that the live site still showed a black map and the requested compact area/detail experience was absent, source inspection confirmed the detail sheet remained full-width and habitat polygon fill opacity was only 0.01. Updated `web/index.html` in commits [550df16](https://github.com/markeetox/LUPITA/commit/550df16bdfda811e408317a7af14de933d8ccb31) and [1884eca](https://github.com/markeetox/LUPITA/commit/1884eca0ead228ef2ceede662630a8df24b5261c). The changes add a light map canvas and a 12-second Positron-to-OSM fallback, constrain and compact the top controls, use a right-side desktop detail drawer and smaller mobile bottom drawer, make habitat polygons visible with translucent fill and dashed species-colored outlines, and label the selected place as an area in the fish preview. No model/scoring/species/source/export behavior changed. **The new visual implementation is not yet verified on the live deployment**: prior smoke run #49158059161 predates these commits. The user must manually trigger the live smoke test after deployment; inspect screenshots for visual acceptance. See [frontend implementation report](FRONTEND_MAP_FIRST_LAYOUT_IMPLEMENTATION_2026-12-13.md).


## 2026-12-13 | Expanded Playwright coverage for responsive drawers and map-area search

Updated `scripts/frontend_live_smoke.mjs` to verify:
- Desktop habitat detail drawer is approximately half the viewport width.
- Mobile detail drawer is inset, approximately 88% viewport width, and preserves top/bottom map margins.
- The top control panel spans the viewport and neither the document nor panel creates horizontal overflow.
- **What is in here?** rejects zoom levels below 7, then completes a zoom-8 South Florida viewport search and renders the map-area results heading. A legitimate zero-match result remains acceptable.
- Desktop and mobile save dedicated `*-area-search.png` screenshots.

Commit: [1b8e45c](https://github.com/markeetox/LUPITA/commit/1b8e45cef7552a760fe492c70b30433e9fb4e7e0). Documentation commits: README [44bf7de](https://github.com/markeetox/LUPITA/commit/44bf7de2a67ff4195e40387584d404103d7782c4); project status [74c44b9](https://github.com/markeetox/LUPITA/commit/74c44b998e3ef9dc1c703f8a01d31ae28977880d). No frontend application, model, scoring, source data, or export behavior changed. Live browser validation is pending; user must manually dispatch the workflow after deployment.


## 2026-12-14 | Searchable icon pickers, compact header, and floating local alerts

Updated `web/index.html`:
- Replaced the visible region select and species button text with icon-only location and fish controls.
- Added a searchable location dropdown while preserving the existing region filter and map-fit behavior.
- Added species search to the existing checklist, preserving the five-species selection cap and Nola Mode.
- Reorganized the header into a compact summary/status strip; detailed conditions, opportunities, and map-layer controls remain available under a collapsed disclosure.
- Kept the current-area species finder in the top row.
- Moved pipeline-health, unavailable-closure-layer, and Nola Mode warnings into dismissible floating alerts outside the header. Dismissal is session-only and presentation-only.

Application commit: [da4ec9d](https://github.com/markeetox/LUPITA/commit/da4ec9d94d38f2d6e6d61d54a25675d447b71fca). Browser smoke test update: [72a9c62](https://github.com/markeetox/LUPITA/commit/72a9c62ff2e259fdfd20f62ced212b8a0959f462). Smoke checks now exercise region search, species search, and compact-header/floating-alert structure. Live browser validation is pending; no model/scoring/source/export changes were made.


Responsive polish follow-up: [8d53304](https://github.com/markeetox/LUPITA/commit/8d533040ab61f79e41fa0d080cd6d12fa3411a21) anchors the location menu to the viewport on small screens, right-aligns the fish menu, reserves space for the panel toggle, constrains long selected labels, and adds the initial collapsed accessibility state to the fish picker.


Smoke-test alignment: [7dac6b8](https://github.com/markeetox/LUPITA/commit/7dac6b826f4e0b660d2f27f677ad983e81adda26) updates the mobile overflow assertion for the compact header, which intentionally allows visible overflow for anchored dropdowns rather than requiring the former tall, vertically scrolling panel.

Fish picker interaction fix (2026-12-14): removed a duplicate click listener that immediately re-closed the species dropdown after the primary handler opened it. The picker now uses one handler and its `aria-expanded` state tracks visibility. Raised the compact header stacking context above floating alerts so its dropdowns remain interactive when alerts are present. The live frontend smoke test now explicitly verifies the fish dropdown opens, reports `aria-expanded=true`, and exposes at least 100 catalogue entries before searching. No prediction, model, scoring, species-profile, source, or export behavior changed. Browser validation is pending the user's manually dispatched smoke workflow.

## 2026-12-14 | Mobile panel scrolling, outside-tap dismissal, and direct map details

Updated `web/index.html` so expanded mobile controls are constrained to a scrollable panel (with touch momentum and contained vertical overscroll); searchable location/species menus and their result lists retain independent scrolling. The floating up/down panel toggle is fixed above the rest of the interface (`z-index: 10000`). On mobile, tapping outside the top controls closes the panel; tapping the toggle itself still opens/closes it. Tapping a modeled fish marker or habitat polygon now opens the full fish-detail side drawer immediately instead of showing only the intermediate preview.

Updated `scripts/frontend_live_smoke.mjs` to check mobile top-panel scrolling, toggle stacking/visibility, outside-tap dismissal and reopening, and direct map-marker-to-detail behavior. Application commit: [b163051](https://github.com/markeetox/LUPITA/commit/b1630514f612d40bd8c30b451f7094e52e4de396). Smoke-test commit: [9c480d4](https://github.com/markeetox/LUPITA/commit/9c480d4e0d17e121b8cafc31d714c504a6463e76). Live browser validation is pending the user's manual dispatch of the Frontend live smoke test. No model, scoring, species, source data, or `data`-branch export behavior changed.

## 2026-12-14 | Persistent map filters and full-height dropdowns

Moved the location and fish-species icon controls out of the sliding top panel into a dedicated fixed floating control group at the upper-left of the map. The buttons remain visible when the top panel is closed and while the map is panned. Both dropdowns are fixed overlays with their lower edge anchored near the viewport bottom; on mobile they use the full available height between the top controls and safe-area bottom. The region list and species checklist scroll independently inside those overlays. The top-panel toggle remains a separate high-z-index control.

Updated `scripts/frontend_live_smoke.mjs` to verify fixed positioning of the filters on mobile and that both dropdowns extend to the viewport bottom. Application commit: [a41fc5f](https://github.com/markeetox/LUPITA/commit/a41fc5f9a1a661c04f7885942180d9ea708e2d88). Smoke-test commit: [dc0795e](https://github.com/markeetox/LUPITA/commit/dc0795e51a6e02e6c68a604e1d559b07e65e065b). Live browser validation is pending the user's manual dispatch of the Frontend live smoke test. No model, scoring, species, source data, or `data`-branch export behavior changed.


## 2026-12-14 | Fixed toolbar order and icon-only area finder

Reordered the persistent upper-left map toolbar to panel toggle, location/area selector, fish selector, then the current-area finder. All four controls now share a single flex row with matching 40 px square hit targets and consistent 8 px spacing. The area finder is magnifier-only with an accessible label and title; its old text label and independent fixed-position offset were removed. The panel chevron keeps its animated rotation, pointing up while the panel is open and down while closed. Updated the frontend live smoke test to assert exact DOM order, shared row alignment, equal control dimensions, icon-only finder, and open/closed arrow rotation. No model, scoring, species, source data, or data-branch export behavior changed. Browser validation remains pending the user's manual workflow dispatch.
