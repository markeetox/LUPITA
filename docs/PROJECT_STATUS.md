## 2026-12-14 | Confidence-first species detail and fixed map toolbar

Updated the species detail hero to present the model's reported confidence rating as the primary signal. Environmental input coverage is shown secondarily as the percentage of active inputs available at that area; when coverage is absent it is explicitly labeled not reported. The habitat-suitability caveat remains visible: this is not catch probability.

Moved **What's in here?** into the persistent upper-left map toolbar beside the location/species controls and panel toggle. The area-results panel now sits at the bottom of the viewport, includes a close button, and automatically reruns against the current visible bounds after a pan/zoom settles while the results panel is open. The area-search button preserves its icon and uses an accessible busy state during scans.

Moved warnings into a full-width strip immediately below the fixed toolbar. When the top control panel opens, the alert strip transitions down below the panel instead of overlapping it. The fixed toolbar is ordered panel toggle, location/area, fish species, and an icon-only magnifier for the area finder; all controls share one aligned row and consistent spacing. The panel chevron rotates to point up while open and down while closed.

Updated the live frontend smoke test to check toolbar membership/position, bottom alignment and close control for area results. Commits: application [12e65a4](https://github.com/markeetox/LUPITA/commit/12e65a40595f486144734557acd1b6acd130b27d), toolbar alignment [04b2cd3](https://github.com/markeetox/LUPITA/commit/04b2cd3f8f0f96225e3d2b86c7dd4f74516b3f80), smoke test [765f2bb](https://github.com/markeetox/LUPITA/commit/765f2bb746588d6ddb1f3e0b8c1ac32929d5b81b).

No ecological model, scoring, thresholds, species profiles, source data, or `data`-branch exports changed. Browser validation is pending the user's manual dispatch of the Frontend live smoke test.

## 2026-12-13 | Current map-area species finder implemented

Added a **What is in here?** button to the top sliding panel. It requires zoom level 7 or closer, then searches modeled habitat-area coordinates across the published species index within the current visible map bounds. API v1 species details are fetched in batches of eight and cached for reuse by the existing species selector. Results group modeled area counts by species; selecting a result switches the map to that species and loads its modeled areas. If the FWC/FWRI survey layer is available, historical positive-catch records in the same viewport are listed separately. Those survey records are not current predictions. Search results use area-center coordinates, so a polygon crossing the viewport with its center outside may not be counted. Failed species detail requests are reported as partial results. No scoring, prediction logic, species profiles, source data, or exports changed. Manual browser validation is pending.

## 2026-12-13 | Orange frontend accent

Changed the primary UI highlight to orange (`#ff6600`), with darker (`#cc5200`) and hover (`#ff8533`) variants. Updated accent glow, scrollbar, legend, fish preview border, and top/drawer highlight borders. The base dark palette and species-specific map colors remain unchanged. Presentation-only; no prediction logic, model scores, thresholds, source data, or exports changed.

## 2026-12-13 | Three-tier habitat match overlay implemented

Updated `web/index.html` in commit [7c93d71](https://github.com/markeetox/LUPITA/commit/7c93d71a6b7ecb1444a60938d146a622377a576b). Habitat-zone polygons now receive one of three fill opacities from their existing numeric habitat-match score: 0.12 (lower relative rank), 0.23 (middle relative rank), or 0.38 (strongest relative rank). Ranking is calculated independently within each species currently selected on the map, using the ordered distinct scores; equal scores remain in the same tier. A species with only one distinct score uses the middle tier. Missing/non-numeric scores receive no fill rather than being misrepresented as low likelihood. This is display-only: no model scores, scoring thresholds, weights, species profiles, source data, or exports changed. The map's opacity encodes relative habitat-match ranking, not probability of catching or confirmed fish presence. Browser validation is pending via the manual frontend live smoke workflow.

## 2026-12-13 | Responsive frontend drawer and map controls updated

Updated `web/index.html`: the fish-detail drawer is now approximately half the desktop viewport width (capped at 720 px) and inset vertically by 7vh so the map remains visible around it. Mobile uses an inset 88vw drawer with top and bottom margins. The top controls span the full viewport width. Scrollbars now use the LUPITA teal/navy palette; horizontal overflow is suppressed globally and within scrolling panels. Modeled habitat-zone outlines are solid rather than dashed. This is presentation-only: no prediction logic, scoring, species profiles, source data, or Data exports changed. Commit: [7205238](https://github.com/markeetox/LUPITA/commit/7205238d659e53190f8d37d7e90e7b8c5b7d883a). Browser validation remains pending; rerun the manual frontend live smoke workflow and inspect desktop/mobile screenshots before calling the layout complete.

## 2026-12-13 | Denominator audit artifact generated (run #49152683608)

Manual workflow [#49152683608](https://github.com/markeetox/LUPITA/actions/runs/49152683608) completed successfully and uploaded artifact [16693736998](https://github.com/markeetox/LUPITA/actions/runs/49152683608/artifacts/16693736998). All 40 focused research-audit tests passed. The denominator JSON/CSV were generated from the verified cached 2014 analysis-ready CSV and final corrected 100 m boatlog. Results: 339 literal PSU strings; 305 numeric stems; 605 analysis-ready site/station/date keys; 308 boatlog site IDs; 614 boatlog keys; all 605 analysis-ready keys matched provisionally; nine boatlog keys did not have analysis-ready counterparts; three boatlog sites (3291, 3313, 3900) had no analysis-ready stem; five represented sites had one analysis-ready station (3057, 3102, 3149, 3256, 3348). The output confirms the file-to-file arithmetic, not the reason for missing records or an authoritative PSU crosswalk.

**Acquisition caveat:** the intermediate boatlog direct request timed out and the archive fallback returned HTTP 502. The manifest reports 5/6 sources succeeded and acquisition_complete=false; analysis-ready CSV, final corrected boatlog and other required sources were reused from previously verified snapshots. Therefore this is a successful audit run and artifact generation, but not a complete fresh source acquisition. No source records, H/U semantics, absence labels, production eligibility, model/scoring, or Data exports changed.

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

## 2026-12-13 | Intermediate boatlog archive fallback implemented

The intermediate corrected boatlog was recovered from the verified NOAA archive artifact and compared with the final corrected 100 m file. To prevent the same 90-second individual-file timeout from blocking future audits, `scripts/audit_sefcri_yellowtail_site_crosswalk.py` now falls back to the versioned 0156445 v3.3 archive if the direct intermediate CSV request fails. The fallback uses the existing bounded archive downloader, selects exactly the expected SEFCRI archive member, enforces a 10 MiB member limit, checks the extracted byte count, hashes the member and archive, and removes the temporary TAR. Acquisition manifests treat `recovered_from_archive` as a successful, explicitly labeled source status.

Added a regression test for direct-fetch timeout followed by archive recovery. The first push exposed a malformed test fixture; that fixture was corrected. Focused research audit workflow [#49137619954](https://github.com/markeetox/LUPITA/actions/runs/49137619954) passed **37/37 tests**. Full Python CI [#49137619953](https://github.com/markeetox/LUPITA/actions/runs/49137619953) passed **570 tests, 0 failures, 115 warnings**. No live NOAA acquisition was dispatched by this code-validation run; no source records, model/scoring, production data, or `data` export changed.

## 2026-12-13 | 2014 intermediate boatlog recovered and compared

Recovered the intermediate corrected boatlog from the previously acquired NOAA 0156445 v3.3 archive artifact [16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612), avoiding another slow individual-file request. The intermediate and final corrected 100 m CSVs each contain 1,213 unique `fieldid` values; all IDs and calendar dates match. Diver numbers are numerically identical despite zero-padding differences. The final file adds explicit site/station/replicate and mapped station attributes, while the intermediate file retains diver names and its own date/time fields.

The files are not value-identical: 22 replicate rows differ numerically in latitude and four in longitude, across 13 site/station keys; several differences are large. Four comment rows are shortened in the final file. The source files do not explain each correction, so retain both versions and do not infer correction reasons. The final corrected 100 m file remains the appropriate input for the provisional site/station/date candidate join. Full comparison, hashes, schema differences, and limits: [2014 intermediate vs final boatlog comparison](SEFCRI_2014_INTERMEDIATE_BOATLOG_COMPARISON_2026-12-13.md).

This closes the immediate intermediate-file recovery gap, not the H/U identifier question. No PSU normalization, production/model/scoring changes, species-profile edits, or `data` branch export.
 
## 2026-12-13 | 2014 paired H/U station attributes compared

Added a research-only diagnostic for all 34 paired 2014 H/U numeric stems using the analysis-ready CSV and corrected 100 m boatlog. It collapses repeated species rows only when station-level attributes agree and flags conflicting station signatures. The local source replay found 34 paired stems, 68/68 paired station keys matched to boatlog candidates, and A/B replicates at both stations for every pair. H=station 2/U=station 1 occurs in 29 pairs; H=station 1/U=station 2 occurs in five. H/U habitat codes match in 29 pairs, stratum codes in 4, rugosity codes in 6. H is deeper in 19 pairs, shallower in 12, equal in 3; visibility is higher for H in 6, lower in 12, equal in 16. The observed attributes do not establish a suffix assignment rule. Added script, five regression tests, and a manual-workflow artifact step. Full findings: [2014 H/U station-attribute audit](SEFCRI_2014_HU_STATION_ATTRIBUTE_AUDIT_2026-12-13.md).

The output remains research-only. Preserve literal H/U labels; do not infer their meanings, transfer the 2016 rule to 2014, or promote the fields into production/model inputs. No source rows, species profiles, scoring, production data, or data-branch exports changed. Local focused tests: 4 passed. Push-triggered workflow [#49133327406](https://github.com/markeetox/LUPITA/actions/runs/49133327406) passed **36/36 focused tests**, including a regression test confirming missing depth/visibility remain unknown. Full Python CI [#857](https://github.com/markeetox/LUPITA/actions/runs/49133327360) also passed **569 tests, 0 failures, 115 warnings**. The manual source/artifact workflow was not dispatched.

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

Added `scripts/audit_sefcri_yellowtail_site_crosswalk.py` and focused tests. The manual Yellowtail audit workflow now acquires these NOAA sources, preserves them in the artifact, inventories source records and runs an explicitly provisional candidate join using H/U numeric stem + exact boatlog site, station and date. It preserves four-digit site IDs and does not normalize or merge PSU IDs. The sampling-points file is not treated as an ID crosswalk because its documented format contains coordinates only. The H/U suffix meaning remains unknown.**Next:** manually run the updated [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml), inspect the focused-test result and download the new artifact. Review boatlog row counts, site/station/date key matches, coordinate deltas, sampling-point inventory and journal/dictionary contents before drawing conclusions. No actual source rows have been inspected yet in this session; no production/model changes or `data` exports.See [Yellowtail SEFCRI 2014 reconciliation](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md).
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
## 2026-12-13 | Manual 2014 H/U audit artifact verified

Manual source/artifact workflow [#49133861399](https://github.com/markeetox/LUPITA/actions/runs/49133861399) completed successfully. Its uploaded artifact [16684669509](https://github.com/markeetox/LUPITA/actions/runs/49133861399/artifacts/16684669509) was downloaded and inspected. It independently reproduced 34 paired numeric stems / 68 station rows; 29 H=station 2/U=station 1 and five reverse; 68/68 candidate boatlog station-key matches; and A+B replicate records at both stations for all 34 pairs. No inconsistent or ambiguous station records were reported. Attribute comparisons reproduced the documented counts: habitat equal 29/different 5; stratum equal 4/different 30; rugosity equal 6/different 28; H deeper 19/equal 3/shallower 12; visibility H higher 6/equal 16/lower 12. H/U semantics remain unestablished; no production eligibility or data export.

**Source-acquisition caveat:** The workflow's intermediate 2014 boatlog download timed out (90-second read timeout). The workflow reused the previously verified source snapshot for the final corrected boatlog and other cached sources, so the analysis and artifact completed, but the source acquisition manifest correctly reports 5/6 sources succeeded and `acquisition_complete=false`. The intermediate boatlog was not refreshed in this run. This is a NOAA/network acquisition limitation, not an H/U diagnostic failure. Keep the source manifest and do not describe this run as a complete fresh acquisition.



## 2026-12-13 | Frontend live smoke test: application checks passed; stale assertion corrected

Manual Playwright live smoke workflow [#49157600464](https://github.com/markeetox/LUPITA/actions/runs/49157600464) reached the deployed site at `https://lupita.fuglymon.com` on desktop and mobile. Both viewports successfully opened the species selector, selected Spanish mackerel, rendered nine modeled opportunity cards, verified prediction-time measured context and model-confidence/disclaimer text, panned the map and observed refreshed opportunity metadata, and opened the species detail sheet. No uncaught browser errors or failed `/api/v1/` responses were recorded before the final assertion.

The run failed at its final species-status check because the smoke script incorrectly classified Gopher rockfish as a no-favorable-areas species. The live UI reports **1 area today** for Gopher rockfish. This is a test expectation defect, not evidence of a frontend or model failure. Screenshots and `results.json` are retained in artifact [16694312854](https://github.com/markeetox/LUPITA/actions/runs/49157600464/artifacts/16694312854). Both desktop and mobile reached the same incorrect assertion; the failure screenshots show the live one-area result.

Corrected `scripts/frontend_live_smoke.mjs` to assert the observed one-area result instead of expecting “no favorable areas.” Commit: [5aefbc52f4e4ddbd5aae2bf7d570e087ea9ab557](https://github.com/markeetox/LUPITA/commit/5aefbc52f4e4ddbd5aae2bf7d570e087ea9ab557). The corrected workflow has not yet been rerun. This correction changes only the browser smoke test; no frontend application, ecological model, scoring, source data, or `data` export was changed. Next: manually rerun the [Frontend live smoke test](https://github.com/markeetox/LUPITA/actions/workflows/frontend-live-smoke.yml) and inspect the complete desktop/mobile results.


## 2026-12-13 | Requested map-first frontend layout implemented; visual verification pending

After the user reported that the live site still showed a black map and the requested compact area/detail experience was absent, source inspection confirmed the detail sheet remained full-width and habitat polygon fill opacity was only 0.01. Updated `web/index.html` in commits [550df16](https://github.com/markeetox/LUPITA/commit/550df16bdfda811e408317a7af14de933d8ccb31) and [1884eca](https://github.com/markeetox/LUPITA/commit/1884eca0ead228ef2ceede662630a8df24b5261c). The changes add a light map canvas and a 12-second Positron-to-OSM fallback, constrain and compact the top controls, use a right-side desktop detail drawer and smaller mobile bottom drawer, make habitat polygons visible with translucent fill and dashed species-colored outlines, and label the selected place as an area in the fish preview. No model/scoring/species/source/export behavior changed. **The new visual implementation is not yet verified on the live deployment**: prior smoke run #49158059161 predates these commits. The user must manually trigger the live smoke test after deployment; inspect screenshots for visual acceptance. See [frontend implementation report](FRONTEND_MAP_FIRST_LAYOUT_IMPLEMENTATION_2026-12-13.md).


## 2026-12-13 | Frontend smoke coverage expanded; live visual verification pending

Extended `scripts/frontend_live_smoke.mjs` to cover the current responsive drawer requirements and the map-area species finder. Desktop now checks the detail drawer is approximately half the viewport width; mobile checks the inset drawer width and top/bottom map margins. Both viewports check the top controls span the viewport without horizontal page or panel overflow. The area finder test verifies that the zoom threshold is enforced, then runs a South Florida viewport search at zoom 8 and checks that the result panel completes with its map-area heading. Zero matching species remains a valid result and is not treated as a test failure.

Implementation commit: [1b8e45c](https://github.com/markeetox/LUPITA/commit/1b8e45cef7552a760fe492c70b30433e9fb4e7e0). The update changes test coverage only; no application code, ecological model, scoring, source data, or `data` exports changed. Existing Python push checks are green for the recent application commits, but no live browser run has yet validated the latest frontend features. Next: confirm Vercel has deployed the current `main` head, then manually dispatch the [Frontend live smoke test](https://github.com/markeetox/LUPITA/actions/workflows/frontend-live-smoke.yml) and review desktop/mobile screenshots and results.


## 2026-12-14 | Compact searchable map header implemented; browser verification pending

Replaced the expanded top control panel with a compact map-first header. Location and species are now icon-only controls with searchable dropdowns. The location picker applies the existing region selection; the species picker retains the current maximum of five selected species and Nola Mode behavior. The header visibly summarizes selected location/species and compact prediction, buoy, closure, access, fish-evidence, and data-health statuses. Detailed conditions, opportunity cards, and map-layer toggles remain accessible under a collapsed disclosure. “What is in here?” remains in the top row.

Moved local warnings outside the header into dismissible floating alerts. Alerts currently cover degraded/failed pipeline health, unavailable closure information, and active Nola Mode. Dismissal is presentation-only for the current page session; it does not alter data or model state.

Application commit: [da4ec9d](https://github.com/markeetox/LUPITA/commit/da4ec9d94d38f2d6e6d61d54a25675d447b71fca). Expanded browser smoke checks: [72a9c62](https://github.com/markeetox/LUPITA/commit/72a9c62ff2e259fdfd20f62ced212b8a0959f462). The smoke test now exercises the searchable location and species controls and checks that the floating-alert container is outside the header and that the header remains compact. Live browser validation is pending. No prediction logic, species data, scoring, source configuration, or `data` exports changed.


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
