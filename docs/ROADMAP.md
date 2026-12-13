## Published 2014 site-count discrepancy | 2026-12-13

Two SEFCRI baseline reports (2015 and 2018) give 308 sampled sites in 2014. The final corrected boatlog also has 308 site IDs. Separate 2015 CIMAS/NCRMP mission reporting and NOAA NCEI metadata state 320 SEFCRI sites. No public source inspected so far lists the 12-site difference or explicitly reconciles the two scopes. Continue only if another public source provides a site-level explanation; otherwise preserve the discrepancy as unresolved. Do not infer exclusions or promote the numeric-stem crosswalk.

## 2026-12-13 | Denominator audit implementation validated

Validation: the manual-only research workflow's push check [#49149685954](https://github.com/markeetox/LUPITA/actions/runs/49149685954) passed all **40 focused tests**. Full Python CI [#49149666058](https://github.com/markeetox/LUPITA/actions/runs/49149666058) passed **573 tests, 0 failures, 115 warnings**. The push check intentionally skipped NOAA acquisition and denominator artifact generation; manually dispatch the workflow to produce the live denominator JSON/CSV using verified source artifact run ID 49140610865.

## 2014 SEFCRI denominator accounting | 2026-12-13

The 308 boatlog site IDs match the 308 PSUs/sites in the SEFCRI partner-agency baseline report. The analysis-ready table has 305 numeric stems and 605 station/date keys; all 605 match provisional boatlog keys. Three boatlog sites have no analysis-ready stem, and five represented sites have only one analysis-ready station. The exact nine unmatched boatlog station keys are now enumerated by site. The separate NOAA accession abstract says 320 SEFCRI sites; the 12-site difference from the report/boatlog count remains unresolved.

A research-only script, tests, report and manual workflow output now preserve this accounting. Next: inspect public source/version history or other public NOAA/FDEP documentation for the 320-versus-308 difference and the disposition of the three fully absent sites and three partial second-station records. Do not infer exclusions from comments/habitat, interpret H/U, validate zero-only SSUs as absences, or change production/model/scoring/data exports.

## NOAA SEFCRI raw archive acquisition | 2026-12-12
## NOAA OAS directory-view diagnostic | 2026-12-12

Run [#48986447851](https://github.com/markeetox/LUPITA/actions/runs/48986447851) showed the bulk endpoint returning the OAS download-accessions HTML page with HTTP 200, not a TAR. Add bounded HTML title/link extraction to the failure diagnostics and test it. After CI passes, manually dispatch once and inspect the actual directory-view href before implementing individual-file downloads. Do not guess URL patterns or automatically follow unverified links. All acquisition remains research-only; preserve source paths and hashes. No identifier interpretation, production change or `data` export.


The latest manual attempt [#48984451295](https://github.com/markeetox/LUPITA/actions/runs/48984451295) passed 5 focused tests but the NCEI endpoint returned a non-TAR response. Failure artifact [16621106552](https://github.com/markeetox/LUPITA/actions/runs/48984451295/artifacts/16621106552) confirms no archive/scientific output. The response type remains unknown because the prior downloader did not preserve headers or body preview. NCEI currently reports cloud-migration-related access delays and unavailable folders, but that notice does not prove the cause of this particular response.

**Next:** validate the new bounded non-TAR response diagnostics in push CI. If the next manual attempt returns HTML or a maintenance message, use the verified OAS individual-file directory route or wait for NCEI recovery; do not retry blindly. Keep archive contents research-only and preserve source hashes/provenance. No H/U interpretation, PSU merging, zero-to-absence promotion, production changes or `data` export.

## NOAA SEFCRI raw archive acquisition reliability | 2026-12-11

The manual accession 0156445 archive workflow encountered HTTP 502 at the NCEI bulk-download endpoint after passing its focused tests. Before another full download attempt, validate the new failure-manifest path in push CI. Once green, retry only when the upstream endpoint is responsive or after a verified alternative NCEI directory/file route is identified. A failed attempt must still upload `raw_archive_acquisition_failure.json`. Do not change the scientific crosswalk, interpret H/U suffixes, merge PSU identifiers, or promote zero-only SSUs while raw evidence remains unavailable.

## Current research gate: Yellowtail PSU/site reconciliation

**Implemented:** the manual Yellowtail workflow now includes a research-only NOAA source-acquisition and candidate crosswalk diagnostic. It fetches the corrected SEFCRI 100 m boat log, accession sampling-point inventory, accession journal, STRAT dictionary and raw fish-sample dictionary. It tests a provisional candidate key (H/U numeric stem + four-digit siteid + station + date) without changing PSU identifiers. NOAA metadata defines siteid/station/fieldid, but does not yet define H/U suffixes.

**Next:** manually run the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). Inspect tests, source hashes, boatlog/sample key matches, coordinate deltas, point inventory and journal/dictionary contents. Do not accept the candidate key as authoritative until source-level cross-checks support it. Keep the 308/320/339 discrepancy and zero-only SSU interpretation open. No model/profile changes or `data` export.

Detailed record: [Yellowtail SEFCRI 2014 reconciliation](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md).

## 2026-12-10 | Yellowtail SSU/PSU metric clarification validated

The research audit now reports primary sampling units (PSUs) and secondary sampling units (SSUs) separately, labels zero-filled analysis-ready values explicitly, and counts SSUs that contain both positive and zero rows. Added a regression test for mixed positive/zero rows within one SSU. Commits: [audit script](https://github.com/markeetox/LUPITA/commit/3e01d941e44976c7656231e160290c39ab341e88), [initial metric tests](https://github.com/markeetox/LUPITA/commit/b56389a668b3d720ad24b8f1c57802286a4e323a), [mixed-row regression test](https://github.com/markeetox/LUPITA/commit/b3018cb04aaac89e3964dd1ae31d2ee3d7e16b4d). Focused workflow [#25](https://github.com/markeetox/LUPITA/actions/runs/48440841235) passed **11/11** tests; full Python CI [#811](https://github.com/markeetox/LUPITA/actions/runs/48440841218) passed **530 tests, 0 failures, 115 warnings**. Push-triggered runs skipped NOAA acquisition. The earlier intermediate full-suite run #809 failed because the script's metric rename landed before the paired test update; the subsequent test commit and final validation are green.

Next: manually rerun the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) once to regenerate the artifact with the clarified PSU/SSU and zero-fill fields. Then continue reconciling the 339 CSV PSU identifiers against the published 308/320 site counts. No production/model changes or `data` exports.

## Latest checkpoint: NOAA Yellowtail 2014 extraction completed; source interpretation under review

Manual workflow [#48439788370](https://github.com/markeetox/LUPITA/actions/runs/48439788370) passed all 10 focused tests and processed all 287,786 rows from NOAA NCEI accession 0156445. The artifact and detailed counts are recorded in [Project Status](PROJECT_STATUS.md), [Progress Log](PROGRESS_LOG.md), and the [species data-access audit](SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md).

The extraction contains 605 distinct SSU keys and 339 distinct PSU identifiers. Yellowtail appears in all 605 SSUs: 156 have at least one positive NUM record, and 449 are zero-only. There are 553 NUM=0 rows, but 92 positive SSUs also contain zero rows. NOAA parent RVC metadata says analysis-ready files average replicate samples at SSU and add zeros for calculations. These zeros are source-generated analysis-ready values; the zero-only SSUs remain candidate, not validated, non-detections. The sum of NUM values is not a raw fish total.

**Unresolved source discrepancy:** the 2014 SEFCRI report states 308 sampled PSUs, while the extracted CSV has 339 distinct PSU identifiers. Do not use the 605 SSUs as an approved detection/non-detection denominator until this discrepancy and sample completion are reconciled.

**Next research sequence:**
1. Reconcile the 339 distinct PSU identifiers against the 308 sampled PSUs in the 2012–2016 report and the 320-site figure in the NCEI accession summary. Determine whether the difference reflects source version, inclusion rules, site identifiers, or another documented distinction; do not guess.
2. Inspect the RVC parent lineage and the source's zero-fill construction at SSU and species/length level. Verify whether zero-only SSUs represent completed survey units for this specific extract and whether any exclusions or failed surveys are encoded elsewhere.
3. Validate the analysis-ready NUM aggregation against the report's SSU replicate averaging. Keep positive observations, zero-filled rows, unknowns, and missing records separate. Do not turn row counts into sample counts.
4. Prepare a research-only Yellowtail evidence note with the 2014 reef/hardbottom scope, dates, depth, habitat, method, size/length context, source provenance, and limitations. Do not spatially compare to inshore site buffers or treat this as recreational catch/current fish presence.
5. Continue the Common Snook/Atlantic Tarpon EDI telemetry metadata/entity inspection as a separate evidence stream.

No species profiles, factor values, weights, gates, scoring, predictions, APIs, production source configuration, or `data` exports changed.

---

## Latest checkpoint: South Florida five-species data-access audit

**Completed:** metadata/source-access review recorded in [South Florida Species Data-Access Audit](SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md). The five-species cohort remains Bonefish, Permit, Common Snook, Atlantic Tarpon, and Yellowtail Snapper. NOAA RVC metadata identifies public raw/analysis-ready access and a 2014 SEFCRI CSV with sample coordinates, depth, visibility, habitat, species, length, and count fields. Parent metadata says analysis-ready rows include zeros after SSU replicate averaging, but this encoding must be verified against the actual file. The 2014 archive is not the complete 2012–2016 series. The 2025 Everglades Snook/Tarpon telemetry study identifies a public EDI DOI for 92 fish and 326 seasonal movements, but the package metadata/entities and row-level data are not yet inspected.

**Next implementation milestone:**
1. Add a research-only downloader/validator for NOAA NCEI accession 0156445's `sefcri2014_dat2.csv` and required code dictionaries.
2. Validate source headers, source version, row count, sample-unit identifiers, coordinate bounds, duplicate keys, species code, `NUM`/`LEN` semantics, and zero-row representation.
3. Separate positive Yellowtail observations, valid surveyed non-detections, unknown fields, fields not taken, and missing/unobserved samples. Do not create zero rows from absent records.
4. Inspect the EDI Snook/Tarpon package metadata and entity list, including license, data dictionary, spatial precision, fish identifiers, receiver effort and non-detection semantics.
5. Search for and inventory the complete 2012–2016 SEFCRI/RVC annual raw archive sequence.
6. Keep all observations research-only. Do not alter profiles, factors, weights, gates, scoring, predictions, APIs, or `data` exports.

No raw records or model behavior changed in the data-access audit.

## Latest checkpoint: species-profile audit baseline

**Completed:** manual workflow [#48388057651](https://github.com/markeetox/LUPITA/actions/runs/48388057651) passed JavaScript syntax validation and **509 Python tests, 0 failures, 115 warnings**. Artifact `lupita-species-audit` (ID `16326949329`) inspected: 130 profiles parsed and structurally valid, 0 compatibility issues, but all 130 need biological research or model rebuilding (127 rebuild, 3 research). There are 23 temperature-only site pilots and 68 elevated active-evidence profiles. Evidence quality is low for 124 profiles, moderate for 5 and source-documented for 1. Structural validity is not scientific validity; six biological dimensions are only a review proxy.

**Next research milestone: Bonefish and Permit evidence audit**
1. Treat the generated audit as the baseline; do not modify weights, scoring gates or prediction behavior to address warnings.
2. Review the Bonefish and Permit profiles and build a claim-level evidence inventory for temperature, depth/bathymetry, habitat/structure, seasonality, tides/currents, light/time-of-day and feeding timing where relevant.
3. For each claim, record primary source, publication/update date, geographic scope, life stage, method, evidence type and limitations. Distinguish measured observations, experimental findings, agency guidance, synthesis and angler lore.
4. Compare the evidence against the existing 15 Bonefish + 15 Permit South Florida site audit plan. Keep site-level habitat mapping separate from fish-use/occupancy evidence.
5. Identify missing or conflicting evidence and create a research queue before proposing any factor/model rebuild. Do not infer presence from habitat alone or absence from missing records.
6. After evidence review, propose narrowly scoped profile corrections and tests for approval. Keep all model behavior unchanged until that review is complete.

Artifact SHA-256: `0e31080a28f58ba0045089ee50bceede4ff4837a16801ddb4b9f25c88a15c796`. No profile, scoring, prediction, production-input or `data` branch changes were made by this audit.

---

## Immediate execution checkpoint: Miami-Dade ParkFinder zero-match diagnosis

**The live audit ran successfully, but the fishing filter returned zero features.** Manual Coastal access source audit [#48371315428](https://github.com/markeetox/LUPITA/actions/runs/48371315428) passed all 21 substantive steps and generated artifact `coastal-access-research` (ID `16316682754`). FWC returned 133 South Florida structures; DEP returned 644 public beach-access references and 24 inlet-management references. The research-only verification matrix and bulk inventory rebuilt.

ParkFinder's `FISHING='Yes'` query returned zero features in both native and WGS84 outputs. The service schema documents a Yes/No coded field, but the full value distribution was not queried. Do not interpret zero matches as absence of fishing parks.

1. **Completed:** unfiltered ParkFinder diagnostic returned 762 records, all `FISHING=No`, with complete pagination and unique IDs. This layer yields no fishing-positive candidates; it does not prove no fishable parks exist. Workflow [#48376020066](https://github.com/markeetox/LUPITA/actions/runs/48376020066).
2. If the field is populated with Yes records, inspect their names/IDs and decide whether a separate candidate extraction is warranted.
3. If no Yes values exist, retain the source as a documented zero-yield candidate and move to the West Palm Beach public-query-access test.
4. No production input, source configuration, scoring, prediction, API or `data` branch change.

---

## Next research gate: county and municipal coastal access sources

**Source discovery documented; no new features extracted yet.** See [South Florida Coastal Source Discovery 2026-12-09](SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md). Four authoritative sources are registered in `data/spatial/coastal-fishing-access-sources.json`: Miami-Dade ParkFinder Parks, West Palm Beach Water Resources, Palm Beach County Parks Fishing, and Broward County Parks Fishing. Broward's QAlert merged parks layer is recorded as context-only.

Acceptance sequence:
1. Run a bounded Miami-Dade ParkFinder query for `FISHING='Yes'`; preserve complete source features, source IDs, metadata and original coordinate representation; validate projected and WGS84 geometry without overwriting either.
2. Test West Palm Beach Water Resources FeatureServer query access from GitHub Actions. Metadata says the layer is not on an update workflow; proceed only if public access, source terms and stable IDs are confirmed.
3. Structure PBC and Broward official fishing pages as named research candidates with environment (freshwater/saltwater), access mode (shore/pier/jetty/dock/boat) and source text kept distinct. Do not invent coordinates or treat a park centroid as a fishing position.
4. Search Broward municipal GIS and Miami-Dade municipal GIS for fishing-specific pier, shoreline and park layers.
5. Crosswalk only as candidate relationships; no automatic merging. Extend fail-closed tests so unverified access, permission, restrictions, current status and ecological evidence cannot create production opportunities.
6. Preserve all outputs as research-only. No production source config, scoring, predictions, API changes or `data` branch exports without separate approval.

---

## Completed milestone: source-preserving coastal bulk ingestion v1

**Validated by manual workflow #32.** [Run #48358322238](https://github.com/markeetox/LUPITA/actions/runs/48358322238) generated and uploaded the research-only artifact. Validation confirmed 801 records (133 FWC structures, 644 DEP access references, 24 DEP inlet-management references), unique source IDs, exact preservation of every original GeoJSON feature, source hashes, role separation, and two co-location groups flagged without merging. The verification matrix contains 133 structures, 36 named candidates and 644 DEP references. All records remain production-ineligible.

Detailed results: [Coastal Structure Bulk Ingestion Run 2026-12-09](COASTAL_STRUCTURE_BULK_INGESTION_RUN_2026-12-09.md).

## Next milestone: expand authoritative coastal structure source coverage

1. Identify additional authoritative federal, state, county and municipal datasets for piers, bridges, jetties, shoreline access and coastal facilities.
2. Evaluate each source independently: publisher, coverage, geometry meaning, update cadence, stable source ID, license/terms, and attribute semantics.
3. Implement one source adapter and schema tests at a time; preserve complete original features and hashes, and keep source roles distinct.
4. Run cross-source candidate matching without automatic merges; keep coordinate co-location and proximity as review evidence only.
5. Extend verification matrix and tests so missing access/permission/conditions/species evidence can never promote a record to production.
6. Only after inventory expansion, return to species-profile enrichment and evidence-based species/habitat relationships. Do not infer species-site presence from structure proximity.
7. Keep production source configuration, scoring, predictions and `data` exports unchanged until separately reviewed and approved.

---

## Active milestone: source-preserving coastal bulk ingestion v1

**Implementation and push validation completed.** Coastal audit run [#31](https://github.com/markeetox/LUPITA/actions/runs/48357640804) passed all focused tests. Full Python CI [#766](https://github.com/markeetox/LUPITA/actions/runs/48357612534) passed 484 tests, 0 failures, 115 warnings. Manual artifact generation remains pending because push events skip extraction/build/upload steps. The new builder consumes the audited FWC structure, DEP public-access and DEP inlet-management GeoJSON artifacts, preserving complete source features, namespaced source IDs, input hashes and source metadata. Source roles remain distinct, co-located points are flagged without merging, and every record is explicitly production-ineligible.

Acceptance sequence:
1. **Completed:** push workflow [#31](https://github.com/markeetox/LUPITA/actions/runs/48357640804) passed the new focused tests; full Python CI [#766](https://github.com/markeetox/LUPITA/actions/runs/48357612534) passed 484 tests.
2. Manually dispatch the Coastal access source audit on `main` to regenerate the source artifacts and bulk inventory together.
3. Inspect the inventory artifact for source counts, unique IDs, raw attribute preservation, SHA-256 manifest entries, role separation and co-location handling.
4. Expand with additional authoritative structure sources only after source-specific adapters, schema tests and provenance requirements are defined.
5. Keep the output research-only; no `data` export, production access promotion, species-site links or predictions until separately reviewed and approved.

Design and schema notes: [Coastal Structure Bulk Ingestion v1](COASTAL_STRUCTURE_BULK_INGESTION_2026-12-09.md).

# LUPITA engineering roadmap

**Last updated:** 2026-12-09 | **Code:** `main` | **Generated-data export:** `data` only

This is the handoff record for future sessions. Read it with [Project Status](PROJECT_STATUS.md) and [Progress Log](PROGRESS_LOG.md). Do not restart completed work or repeat expensive research workflows without a specific reason.

## Project contract
- Run app, tests, pipeline and source configuration from `main`; publish generated JSON/API/PNG assets to `data`.
- Keep unapproved GIS interpretations and candidate geometry out of production inputs.
- Preserve source timestamps, provenance, missing coverage and quality limitations.
- Do not change species biology, prediction weights or scoring gates without evidence and regression tests.
- Make production changes directly on `main` in coherent batches. Update README, Project Status, Progress Log and this roadmap.
- Run focused tests first, full tests for integration milestones, and no unrelated NOAA/FWC extraction workflows.

## Next research gate: USGS ZIP member inventory

**Implemented with four focused tests, awaiting CI execution:** the existing manual `Biscayne Bay GIS geometry audit` now runs `scripts/inventory_usgs_frt_zip_members.py` against the 22.8 MB HabitatClips archive and the two multi-GB lidar/TIN archives. It reads ZIP central directories only via bounded HTTP Range requests (64 MiB per request; 128 MiB cumulative per archive by default), records member metadata, and never downloads or extracts member contents. Per-archive failures are diagnostic and non-blocking.

1. Dispatch the existing Biscayne Bay GIS audit workflow and inspect `artifacts/usgs-frt-zip-inventory/zip-member-inventory.json`.
2. Identify likely South Florida/Biscayne/Keys tile members from filenames and directory metadata; do not assume filenames alone establish coverage.
3. Inspect selected raster/TIN headers for CRS, horizontal/vertical datum, pixel size, nodata, acquisition epoch, tile bounds, and vertical uncertainty.
4. Compare verified tile footprints with FWC source footprints and Level 1 habitat polygons.
5. Build a research-only sampling frame only after spatial metadata is validated. Do not create Permit occupancy/aggregation nodes or movement edges without independent receiver/study evidence.
6. Keep all outputs out of production scoring and prediction inputs until reviewed and approved.

Commits: inventory script `86bdfd52a9693c6c1e6b8bc2cfec73bccf9a861f`; focused tests `c5a55504d85210713d4a3a07387af0d1005e821a`; workflow integration `0d0b3862fe347f228fccd3aa34ebbc38c00de93d`; workflow test wiring `0292c5da94f08daf0c70188efad194a55cac1e43`.

## Active milestone: front-end results and explainability

**Status:** the diagnostics/nearby-conditions batch is deployed, and the species-conditioned opportunity shortlist plus API-v1 compatibility path are implemented on `main`. The page now falls back to the published `api/v1/index.json` when the legacy root `fish.json` is empty/unavailable, then loads only the detail JSON for selected species. This restores access to the published prediction areas without downloading all 130 species detail files on first load. The shortlist shows up to three highest habitat-match areas per selected species in the current region, breaks equal scores by distance from map center, and opens the existing area detail sheet. It keeps habitat-match score, model confidence, declared profile evidence and measured buoy inputs distinct, and explicitly states that habitat match is not catch probability and that prediction-time measurements differ from current nearby buoy readings. Latest web change: `77b92b3603a11f1d3eb741655f17aa0321c7e70f` (Vercel deployment successful); API adapter: `805535ae01f7e5d5bd2b967aa65624cbdc101d83`; adapter tests: `f06a44db267bb95eaec68f2899e86381fe65fa6e`. Vercel reports success for the final web commit. Python CI run [45037594236](https://github.com/markeetox/LUPITA/actions/runs/45037594236) passed: both JavaScript syntax checks passed, **329 Python tests passed, 0 failed, 115 warnings**, and the species audit artifact was generated (130 structurally valid profiles, 0 compatibility issues, 130 still requiring research/model rebuilding).

Acceptance / next work:
1. **Added:** manual Playwright live-browser workflow `.github/workflows/frontend-live-smoke.yml` with desktop (1440×1000) and mobile (390×844) coverage. It checks catalog load, Spanish mackerel opportunity cards, measured buoy context, detail-sheet navigation, Gopher rockfish no-favorable-area handling, mobile panel scroll constraints, uncaught browser errors and failed API-v1 requests. It verifies opportunity distances refresh after map panning, saves separate opportunity/detail/final-state screenshots, and uploads screenshots plus JSON results for 14 days. Dispatch this workflow against `https://lupita.fuglymon.com`; browser execution has not yet been run.
2. **Completed:** Python tests workflow [45037594236](https://github.com/markeetox/LUPITA/actions/runs/45037594236): inline and standalone JavaScript syntax checks passed; 329 Python tests passed, 0 failed; species audit generated. The live smoke script is now also syntax-checked by Python CI. Run [45037948643](https://github.com/markeetox/LUPITA/actions/runs/45037948643) passed: **329 Python tests, 0 failures**, plus all three JavaScript syntax checks. The live-browser workflow itself has not yet been dispatched. CI also runs whenever the browser smoke script changes.
3. Select one species, then multiple species; confirm lazy API detail loading, top-three ranking per species, region filtering and card-to-map navigation.
4. Confirm a species with no favorable areas is reported as such rather than presented with fabricated spots.
5. Confirm measured buoy context shows the station and observation time at prediction, while model score and model confidence remain separate.
6. Confirm opportunity distances refresh after panning and the top sheet remains scrollable on mobile.
7. **Completed:** added South Florida & Florida Keys as the first-visit default while retaining saved preferences and all wider region choices.
8. **Completed:** added map-centered nearby conditions with buoy station distance, water temperature, wind/gust, waves and observation ages. Missing readings are not inferred.
9. Do not change species profiles, factor ranges, scoring weights, gates, or production sources as part of this front-end work.
10. Keep Copernicus bottom-temperature work research-only until independent paired validation is complete.

Published snapshot inspected 2026-11-22 11:06:59 UTC: 130 catalog species, 125 species with modeled areas, 5 with no favorable areas, and 960 mapped areas. Refresh health was degraded: SST 50.1 h delayed, chlorophyll 167.1 h stale, and HF Radar 8.1 h fresh but only 1.5% local query-grid coverage. These are input/model diagnostics, not catch-performance validation.

## Verified baseline
- Freshness diagnostics: `536984e0af96ddf0cc0c7a8edd344a2b4050568c`; chlorophyll fallback correction: `9c7ed75a739652e54f1989b0a224d1a0d3419cb8`.
- Last pre-upgrade production refresh: [workflow #202](https://github.com/markeetox/LUPITA/actions/runs/43469532292), success with predictions refreshed, but currents about 1,121 hours old and health degraded.
- Last pre-upgrade Python tests: [run #404](https://github.com/markeetox/LUPITA/actions/runs/43467354619).
- First HF Radar integration suite after fixture corrections: [run #407](https://github.com/markeetox/LUPITA/actions/runs/43475604949), **254 passed, 0 failed, 115 warnings**.
- Run #408 added per-feed freshness assertions; 254 passed and 1 health-test assertion failed because the minimal fixture omitted a separate primary freshness object. The fallback comparison was corrected.
- Final suite: [run #409](https://github.com/markeetox/LUPITA/actions/runs/43476053350), **255 passed, 0 failed, 115 warnings**.
- HF Radar source/loader commit: `a4e7bcf633a84238723dd250df9f5a1e3f87e159`.

## Environmental sources
| Layer | Primary | Fallback / support | Freshness |
|---|---|---|---|
| SST | NOAA CoastWatch `jplMURSST41` | ERDDAP host fallback | warning 36h, stale 72h |
| Chlorophyll | NOAA-20 VIIRS `nesdisVHNnoaa20chlaDaily` | gap-filled product disabled | warning 72h, stale 120h |
| Coastal currents | NOAA/NESDIS HF Radar `ucsdHfrE2`, hourly 2 km | `nesdisSSH1day` only when timestamp-qualified (max age 72h); NOAA RTOFS model ingestion is next | warning 12h, stale 24h (provisional) |
| Gulf Stream edge | NOAA CoastWatch `nesdisSSH1day`, daily 25 km | no alternate model | warning 36h, stale 72h |
| Bathymetry | NOAA NCEI ETOPO 2022 15s, stride 15 | none | static |

HF Radar request window: 24.0-28.5°N, 83.5-78.0°W. It represents near-surface coastal flow, not full-depth or complete offshore circulation. `hdop`, contributing-site and radial-count metrics are reported but not hard quality gates. Satellite altimetry supplies approximate Gulf Stream-edge context. It may fill current-vector gaps only when its timestamp is known, non-future, and no older than 72 hours; otherwise it is excluded from current vectors. HF Radar remains the observation overlay. NOAA S-111 RTOFS East is the preferred broad-area model candidate: public HDF5 tiles, 6-hourly forecast values over a 72-hour horizon, approximately 8.5 km resolution, and currents at 4.5 m depth or half the water column where shallower. The S-111 service is described as preliminary; South Florida tile coverage, catalog freshness, file size, and HDF5 decoding must be validated before use. Raw RTOFS HTTPS/GRIB remains a fallback implementation route. Each source's timestamp, forecast lead, eligibility and coverage must remain distinct.

## Active milestone: validate regional currents and replace stale broad-area fallback
**Status:** HFR live retrieval confirmed, but its spatial contribution is sparse. Production #203 loaded HFR at 7.85 hours old; only 2.006% of requested HFR source cells contained valid vectors. The 0.0123% aligned fraction is calculated against the entire North America grid and is not a useful local percentage. Satellite altimetry supplied most of the 53.4818% combined current coverage but was 1,121.85 hours old. A new fail-closed age guard excludes altimetry older than 72 hours from current vectors while retaining its Gulf Stream-edge role. NOAA RTOFS is the preferred broad-area model candidate; direct NOMADS OPeNDAP was retired in February 2026, so production ingestion must use supported HTTPS model files or GRIB filtering.

Acceptance criteria:
1. Report HFR, fallback and combined valid fractions inside the South Florida HFR request window, alongside whole-grid fractions.
2. Compare HFR 1 km, 2 km and 6 km products on the same South Florida window, including timestamps, valid-cell coverage and quality metrics.
3. Identify a machine-readable broad-area current source with current observation/model initialization time, forecast lead, spatial coverage and units.
4. Evaluate NOAA Global RTOFS NetCDF fields and USF EFCOM coastal FVCOM output. EFCOM is geographically relevant but its public interface currently exposes visual products and labels results research-grade; machine-readable access is not yet verified.
5. Keep satellite altimetry as Gulf Stream-edge context and permit current-vector fallback only when timestamp-qualified (<=72h); never silently present stale data as current.
6. Implement NOAA RTOFS using its supported HTTPS model-file or GRIB-filter route; record model initialization time and forecast lead separately from observation age.
7. Keep HF Radar as a high-value observation overlay where valid, not a full-coverage regional model.
8. Keep Gulf Stream-edge provenance separate from the selected nearshore current source.
9. Do not change scoring weights or biology during source evaluation.

## Next sequence
1. Inspect the next production refresh for query-region coverage metrics.
2. Test candidate data access and subset sizes for NOAA RTOFS and EFCOM before adding production dependencies.
3. Compare model fields against HF Radar and local NOAA buoy/current observations where available.
4. Choose a broad-area fallback only after live timestamp and coverage validation.
5. Calibrate freshness thresholds after multiple production observations.
6. Add source-quality/coverage context to species explanations without implying catch probability.
7. Audit species evidence before any scoring changes.
8. Continue Biscayne shoreline/inlet work from persisted evidence; do not infer connectivity or mix MHW/MHHW/MLLW geometry.

## Verification
```bash
python -m pytest -q
python -m pipeline.check_sources
python -m pipeline.run
```
A metadata check is not a substitute for inspecting the actual production CSV pull and coverage.


## Active milestone: upstream outage resilience and truthful publication
1. Use NOAA CoastWatch `jplMURSST41` first and the documented `upwell` ERDDAP mirror second.
2. Report dependent layers as `not_attempted` when SST prevents their requests from starting.
3. Separate current refresh health from last-known-good prediction data with `latest.json` and `api/v1/refresh.json`.
4. Restore prior `data` branch prediction files/API when a refresh fails.
5. Validate with focused/full tests and a manual production pull. Do not change scoring weights or species biology.


**Milestone status:** SST host fallback, truthful `not_attempted` diagnostics, and separate refresh/prediction publication are implemented. Full Python suite passes (**262 passed, 0 failed**) on [run #43493987730](https://github.com/markeetox/LUPITA/actions/runs/43493987730). Remaining acceptance test is one live Pull Ocean Data run to verify mirror response and published snapshot behavior.


**Latest validation:** **262 passed, 0 failed, 115 warnings** on [run #43494256052](https://github.com/markeetox/LUPITA/actions/runs/43494256052). SST diagnostics now expose the selected ERDDAP endpoint. Only the live production pull remains before closing this resilience milestone.


## Active milestone: South Florida species profile accuracy
**Status:** batch 1 committed on 2026-11-14. Updated black grouper, great barracuda, gray/mangrove snapper and yellowtail snapper profiles and regional regulation summaries using FWC, NOAA Fisheries, NPS and regional fisheries references.

Next:
1. Continue species-by-species review, prioritizing generic or weakly sourced records.
2. Keep Atlantic/Gulf, state/federal, Monroe County and Biscayne National Park rules distinct.
3. Preserve unknowns and mark unsupported numeric biology as provisional rather than inventing precision.
4. Run `python scripts/validate_species.py` and focused/full tests at the next authorized validation checkpoint; no NOAA ingestion workflow is required for this work.
5. Do not change prediction weights or active scoring factors without separate evidence and explicit review.


## Species profile accuracy milestone | progress update 2026-11-14
**Completed:** 10 South Florida species records across two batches: black grouper, great barracuda, mangrove snapper, yellowtail snapper, common snook, Atlantic tarpon, Permit, bonefish, hogfish and mutton snapper. Biology, habitat, life history and regional harvest guidance were reviewed against FWC, NOAA/Florida Museum and relevant research sources. Unsupported numeric habitat preferences are labelled provisional; scoring configuration remains unchanged.

**Next:** continue with unreviewed South Florida species, prioritizing generic/placeholder regulations and weak biological evidence. Maintain a reviewed-species list in `docs/PROGRESS_LOG.md` and do not repeat completed records. Run the species audit and relevant tests at a dedicated validation checkpoint. This work remains independent of the paused NOAA ingestion troubleshooting.


## Species catalog audit | 2026-11-14

**Status:** static audit of all 130 species profiles completed. See [full audit report](SPECIES_CATALOG_AUDIT_2026-11-14.md).

Key findings:
- 130 profiles parsed; 105 grid models and 25 site models.
- No unsupported active parameter/kind combinations, unknown registry parameters, duplicate factor parameters within profiles, or active weight overflow found in the static cross-check.
- Twelve profiles have 33 active provisional/estimated/unsourced factors; eight active factors lack source references.
- 23 of 25 site models are temperature-only, with one active SST factor.
- Confidence calculation does not incorporate active biological evidence status.
- Grid and site scorers have different missing `required` / `gate` semantics.
- The existing validator needs additional checks for coverage bounds, category maps, evidence diagnostics, and flag behavior.

### Next acceptance criteria
1. Extend the species validator and tests without changing prediction scoring semantics.
2. Validate `min_coverage` bounds, category map values/keys, and required/gate combinations against both engines.
3. Add an evidence-aware confidence diagnostic and agree on the policy before changing user-facing confidence.
4. Explicitly label the 23 one-factor site models as temperature-only pilots; expand only with evidence-backed site inputs.
5. Run the species validator and focused tests from a local checkout or authorized non-NOAA test path.
6. Keep NOAA ingestion/source troubleshooting paused until explicit clearance.

**Audit boundary:** no NOAA endpoint, data workflow, prediction weight, threshold, or scoring behavior was changed or tested.


## Species validator follow-up | 2026-11-14

**Implementation committed and validated on 2026-11-14.** Full Python suite: **272 passed, 0 failed, 115 warnings**. Species validator: **130 profiles parsed, 130 structurally valid, 0 active compatibility issues, 0 validator errors**. See [run #43622006765](https://github.com/markeetox/LUPITA/actions/runs/43622006765) and the [full audit](SPECIES_CATALOG_AUDIT_2026-11-14.md).**

- Validate coverage thresholds, category maps, and factor flags.
- Explicitly report model-specific `required` / `gate` behavior.
- Report active evidence risk separately from environmental coverage.
- Label one-factor SST-only site models as temperature-only pilots in audit output.
- Run the full test suite and species validator on main whenever species profiles or the parameter registry change; publish audit reports as workflow artifacts.
- Review [proposed confidence policy](SPECIES_MODEL_CONFIDENCE_POLICY.md) before changing user-facing confidence. No prediction scoring or confidence output is changed yet.
- NOAA ingestion/source troubleshooting remains paused pending explicit clearance.


## Active factor evidence review | 2026-11-14

Eight active factors across six profiles previously lacked factor-level source references. They now have sources and explicit caveats. All remain `provisional`; no numeric values, weights, activation flags, or scoring behavior changed. See [Active Factor Evidence Review](ACTIVE_FACTOR_EVIDENCE_REVIEW_2026-11-14.md).

**Validated:** final full suite passed (272 passed, 0 failed, 115 warnings) and the species audit completed successfully on [run #43622573953](https://github.com/markeetox/LUPITA/actions/runs/43622573953). All eight reviewed active factors have source references but remain provisional. **Next:** review and approve the proposed evidence-aware confidence policy before making user-facing confidence changes. NOAA ingestion remains paused.


## Category-map scorer contract | 2026-11-14

**Status:** code and regression tests committed; CI pending.

- Align grid category scoring with the validator's accepted map-only configuration and the site scorer.
- Preserve preferred-list-only scoring.
- Keep missing grid values as NaN and unmapped categories at score 0 when an explicit map exists.
- Validate with the automatic Python suite before considering the fix complete.
- No NOAA work or biological profile changes are part of this item.


## Named-site model quality | 2026-11-15

**Status:** static triage completed; validator improvements and tests committed; CI pending.

1. Inspect updated full catalog audit for generic homepage-only source references and active placeholder factors.
2. Review the 20 homepage-only SST factors species by species; only retain `sourced` when a specific reference supports the configured biological claim.
3. Keep bonefish, great barracuda, and Permit SST bands provisional pending direct species-specific evidence.
4. Review snook/tarpon structure-kind scoring across inlet, cut, channel-bridge, and flat sites; the validator now reports unreachable preferred categories and allowed kinds that receive the fallback zero score.
5. The validator now blocks active `distance_to_inlet` use until a real input is implemented and tested.
6. Assess tide-station distance/local-regime suitability without changing NOAA ingestion during the current pause.

Full findings: [Named-site model triage](SITE_MODEL_TRIAGE_2026-11-15.md). NOAA remains paused.


## Production refresh recovery | 2026-11-15

**Latest inspected run:** [Pull Ocean Data #211](https://github.com/markeetox/LUPITA/actions/runs/43664658831). The scheduled run on `main` completed the full test step, catalog, pipeline, and publication to `data`. Predictions refreshed from the current run with no recorded errors or critical issues.

**Health is degraded, not fully healthy:** SST was delayed at 40.8h (warning threshold 36h, stale threshold 72h); chlorophyll was 61.8h old with 15.8% valid source coverage; HF Radar was 5.8h old but covered only 0.93% of its South Florida query window (94/10,101 cells). Stale altimetry (1,153.8h) was correctly excluded from current vectors. Other inspected layers, including buoy observations, ETOPO, reef structure, benthic habitat and closures, loaded.

### Next acceptance checks
1. Compare SST freshness across subsequent scheduled runs before calibrating its provisional thresholds.
2. Investigate HF Radar's very low regional valid-cell coverage; do not interpret successful retrieval as adequate coverage.
3. Continue tracking chlorophyll valid fraction and scene age; retain cloud/missing cells as unknown.
4. Keep stale altimetry excluded from current vectors until a timestamp-qualified observation is available.
5. Do not change prediction weights, species biology, or scoring gates based on this one run.

The NOAA ingestion pause is cleared for normal scheduled operation and explicitly authorized checks. No additional run was triggered during this inspection.


## HF Radar spatial coverage investigation | 2026-11-15

**Status:** first-pass diagnosis complete; source comparison remains open. No source/configuration change or ingestion run was performed.

- Production #211: `ucsdHfrE2` was fresh (5.79h) but yielded 94 valid aligned vectors from 10,101 target cells in the South Florida request window (0.9306%). Raw source-grid valid fraction was 0.9059%, so the initial evidence points to limited upstream valid spatial footprint rather than substantial loss during alignment.
- The 2 km HFR product is derived from coastal radar radial measurements; its rectangular geographic bounds do not imply continuous coverage throughout the box. Treat HFR as a coastal observation layer, not a broad-area ocean-current field.
- NOAA's 6 km hourly product `ucsdHfrE6` is available and should be compared with the 2 km product. NOAA's THREDDS catalog also lists 1 km, 2 km, and 6 km East/Gulf Coast hourly products. Compare exact same time/window and retain valid-vector coverage, observation timestamp, and quality fields.
- Do not promote a coarser product simply because its grid is coarser; it must demonstrate better useful coverage and acceptable quality in the intended South Florida fishing areas.
- Stale satellite altimetry remains excluded from current-vector filling. Keep Gulf Stream-edge context separate from nearshore observed-current coverage.

**Next:** read-only comparison of 1 km/2 km/6 km product availability and a controlled same-window data-quality comparison when explicitly authorized. Evaluate a timestamped broad-area model-current product separately. No prediction weights, biology, or scoring gates change during this work.

Validation: Python CI [run #462](https://github.com/markeetox/LUPITA/actions/runs/43669158015), **279 passed, 0 failed, 115 warnings**.


### HFR resolution comparison | metadata reconnaissance 2026-11-15

NOAA metadata lists East/Gulf Coast hourly products at 1 km (`ucsdHfrE1`), 2 km (`ucsdHfrE2`) and 6 km (`ucsdHfrE6`). Latest catalog observation times in the inspected snapshots were 2026-11-13 10:00Z, 2026-11-13 04:00Z and 2026-11-14 05:00Z respectively. These unequal timestamps cannot support a coverage ranking. The products also represent nominal depths of approximately 0.5 m, 1.0 m and 2.4 m, so resolution changes also change the measured surface layer.

**Still required:** retrieve exact common-time bounded u/v and quality subsets over 24.0-28.5°N, 83.5-78.0°W; compute paired-vector valid coverage and inspect spatial distribution. The current research environment exposed metadata but could not retrieve those griddap subsets, so no resolution is recommended yet. Production source configuration remains unchanged.

See [Progress Log](PROGRESS_LOG.md) for detailed caveats and NOAA links.


## HF Radar product comparison | first result and next validation | 2026-11-15

The read-only comparison utility and manual workflow are implemented. First same-time comparison [run #43727859776](https://github.com/markeetox/LUPITA/actions/runs/43727859776) succeeded; its [artifact](https://github.com/markeetox/LUPITA/actions/runs/43727859776/artifacts/14166714348) was retrieved.

**First result at 2026-11-13T04:00:00Z:** 1 km returned 0 valid paired vectors; 2 km returned 1,640/71,535 (2.293%); 6 km returned 753/7,980 (9.436%). Approximate subregion coverage for 2 km vs 6 km was Keys 0% vs 0.337%, Biscayne Bay 10.732% vs 24.554%, and offshore 5.701% vs 10.811%. Median HDOP was 0.56 for 2 km and 0.30 for 6 km; median radial counts were 35 and 100 respectively. These are descriptive results, not an accuracy verdict.

**Important limitations:** native-grid fractions include all cells in each rectangular bounding grid, including areas with no radar coverage. They are not ocean-area coverage estimates. Products represent different depths (about 0.5/1.0/2.4 m), so they are not interchangeable. The 1 km zero result needs another common timestamp before it can be treated as a persistent limitation.

**Diagnostic correction:** the first report's half-degree occupied-tile denominator varied with product coordinate edges. Commit 0ad8726 corrected this to a fixed shared set of bins across the requested region; commit 57fe6d7 added a regression test. The existing artifact predates this correction, so rerun the manual workflow before using tile occupancy as a cross-product comparison.

**Next acceptance checks:**
1. Verify the new shared-bin calculation in the next artifact.
2. Run a second exact common timestamp supported by all three products to test whether 1 km remains empty and whether the 2 km/6 km pattern persists.
3. Evaluate a shared ocean-only mask/coastline denominator before making cross-product area-coverage claims.
4. Review spatial distribution and HDOP/site/radial diagnostics together; do not create hard quality thresholds from one snapshot.
5. Keep production source selection unchanged until results across more than one timestamp are reviewed and a separate decision is made.

The manual workflow remains read-only and separate from Pull Ocean Data. No ingestion, source configuration, production data, biology, scoring, or prediction weights changed.


## HF Radar comparison | corrected run completed | 2026-11-15

The corrected shared-bin comparison completed successfully: [workflow #43731442828](https://github.com/markeetox/LUPITA/actions/runs/43731442828), [artifact 14168636243](https://github.com/markeetox/LUPITA/actions/runs/43731442828/artifacts/14168636243). All three products returned the exact requested time `2026-11-13T04:00:00Z`.

| Product | Valid paired vectors | Native-grid fraction | Shared half-degree bins |
|---|---:|---:|---:|
| 1 km | 0 / 285,069 | 0.000% | 0 / 99 |
| 2 km | 1,640 / 71,535 | 2.293% | 6 / 99 |
| 6 km | 753 / 7,980 | 9.436% | 19 / 99 |

The 6 km product leads on apparent availability in this snapshot. It also has higher reported median radial count (100 vs 35) and lower median HDOP (0.30 vs 0.56) than 2 km. Approximate Keys coverage remains negligible for all products. Native-grid percentages are not ocean-area coverage; each product has a different grid and representative depth.

**Remaining acceptance checks:**
1. Run a second exact common timestamp to test whether the 1 km zero result and 2 km/6 km pattern persist.
2. Compare a shared ocean-only mask or coastline-aware denominator before interpreting coverage as area.
3. Review the intended fishing-area footprint, spatial clustering, and quality diagnostics together.
4. Keep production source selection and all prediction/scoring behavior unchanged until multi-time evidence is reviewed and separately approved.

The comparison workflow is read-only and does not touch Pull Ocean Data or the `data` branch.


## Production source health update | 2026-11-16

Scheduled [Pull Ocean Data #43840037456](https://github.com/markeetox/LUPITA/actions/runs/43840037456) completed tests, catalog, prediction generation and publication. Prediction snapshot refreshed, but health is degraded:

- SST is delayed at 48.5h (provisional warning 36h).
- Chlorophyll is 69.5h old and technically within its 72h warning limit, but only 7.94% of the source grid is valid; gap-filled input remains disabled.
- HF Radar `ucsdHfrE2` failed on the Upwell fallback with HTTP 404 / unknown dataset ID. No current vectors were available.
- Altimetry is about 1,185.5h old and remains correctly excluded from current-vector use.

**Next source-health checks:** verify the CoastWatch and Upwell dataset catalogs/endpoints read-only; establish whether the 404 is host-specific, catalog availability, or a dataset identifier issue. Do not change endpoints, production source configuration, stale-data rules, or scoring until the cause is established and explicitly reviewed.

**HF Radar comparison remains open:** corrected common-time snapshot at `2026-11-13T04:00:00Z` favors 6 km availability in that one sample. Run a second exact common timestamp before any source-selection recommendation. The manual workflow has not yet been rerun for the second timestamp.


## HF Radar comparison update | 2026-11-16

Second timestamp `2026-11-12T04:00:00Z` produced a partial report in [workflow #43893775875](https://github.com/markeetox/LUPITA/actions/runs/43893775875): 1 km 0/285,069 vectors (0.000%, 0/99 shared tiles); 2 km 1,201/71,535 (1.679%, 8/99 tiles; median HDOP 0.46, sites 2, radials 40); 6 km unavailable due HTTP 404. The workflow correctly remained failed because a three-product comparison was incomplete, while still uploading its partial artifact.

The 1 km zero-vector result has repeated across two timestamps. The 2 km fraction is lower at the second timestamp than the first. The 6 km product has no second-time measurement, so the first timestamp's apparent advantage cannot be treated as a robust ranking.

**Next acceptance checks:**
1. Verify current `ucsdHfrE6` dataset metadata and endpoint behavior read-only, including redirect destinations and whether the dataset is currently served.
2. Keep 1 km, 2 km and 6 km production selection unchanged until retrieval is stable and comparable multi-time evidence exists.
3. Consider a common ocean-only mask only after the retrieval problem is understood.

The report-formatting SyntaxWarnings were fixed in commits `cd3fbf0` and `dd38768`; no retrieval or production behavior changed.


### 2026-11-16 | 6 km timestamp-range clarification

The 6 km dataset ID is still present on Upwell. Its live metadata time range ends at 2026-11-10 08:00Z, so the failed November 12 04:00Z request was outside the available time axis. This is not evidence that the dataset was removed. See [Upwell 6 km metadata](https://upwell.pfeg.noaa.gov/erddap/griddap/ucsdHfrE6.html).

Next comparison candidate is `2026-11-10T04:00:00Z`; run only after confirming the exact time is returned by all three products. A candidate timestamp is not itself a successful comparison. Production source configuration remains unchanged.


### HF Radar retrieval and test-fixture update | 2026-11-16

The retry [#43894680887](https://github.com/markeetox/LUPITA/actions/runs/43894680887) at `2026-11-10T04:00:00Z` returned 1 km 0/285,069, 2 km 1,614/71,535 (2.256%, 10/99 shared tiles), and 6 km HTTP 404. A newer live Upwell metadata page reports 6 km observations through 2026-11-16 13:00Z, so the requested Nov 10 time was within the currently published range. The previous Nov 10 endpoint snapshot was stale. The 404 root cause remains unresolved.

The comparison utility now captures redirect chains and response excerpts for the next diagnostic attempt. Production source selection is unchanged.

Two CI failures were caused by hard-coded Nov 13 altimetry test data aging past the existing 72-hour eligibility threshold. Tests now use a recent relative timestamp for eligible fallback cases and a deliberately stale timestamp for stale cases; production logic is unchanged.

**Next:** confirm Python CI passes, then rerun one read-only HFR comparison to capture the 6 km redirect chain and response body. Do not change production endpoints or source selection until the failure is explained.


The relative-time test fixture was corrected once more in commit `afb59bc` so the stale-only case converts the generated `ALT_TIME` rather than the former fixed date. Full CI [#43897319861](https://github.com/markeetox/LUPITA/actions/runs/43897319861) is pending; confirm before considering the test cleanup complete.


Validation complete: Python CI [#43897319861](https://github.com/markeetox/LUPITA/actions/runs/43897319861) passed **286 tests, 0 failures, 115 warnings** on commit `afb59bc7ae6e23f48b05f3a6c700ff86dbdd5ded`; species profile audit and artifact upload succeeded. Next step remains a read-only comparison rerun to capture the 6 km endpoint redirect chain and response body.


## HF Radar comparison paused | NOAA ERDDAP request blacklist | 2026-11-16

The latest comparison [run #43935416361](https://github.com/markeetox/LUPITA/actions/runs/43935416361), at the previously successful exact timestamp `2026-11-13T04:00:00Z`, returned HTTP 403 for all three HFR products on both CoastWatch and Upwell. The response body explicitly reports that the requesting IP address is on NOAA ERDDAP's request blacklist. [Artifact 14258784849](https://github.com/markeetox/LUPITA/actions/runs/43935416361/artifacts/14258784849) confirms this across 1 km, 2 km, and 6 km.

**Decision:** pause further manual comparison runs from the same GitHub-hosted runner. Do not interpret this as a dataset-specific failure or a coverage result. Do not change production HFR source selection, endpoints, or ingestion behavior. Resume only when NOAA access is restored or an approved low-rate retrieval path is available.

## Species model-to-data audit | 2026-11-16

Completed static audit: [MODEL_TO_DATA_AUDIT_2026-11-16.md](MODEL_TO_DATA_AUDIT_2026-11-16.md). The immediate engineering priority is to make existing contracts executable as tests: grid/site missing, `required`, `gate`, coverage, normalization, and factor-to-layer dispatch. Keep environmental coverage, source freshness, and biological evidence quality separate in prediction explanations. Do not activate the site `distance_to_inlet` placeholder or expand models with unsupported factors. No scoring or biology changes were made. HF Radar product comparison remains paused while the GitHub runner is blocked by NOAA ERDDAP.

## Runtime model/data contract tests | 2026-11-16

Completed regression coverage for grid/site missing-data semantics and active profile factor dispatch/input contracts. See [MODEL_TO_DATA_AUDIT_2026-11-16.md](MODEL_TO_DATA_AUDIT_2026-11-16.md). Final test commit `909fad3` passed CI and species-profile audit. Next milestone: build prediction-level diagnostics that report factor availability, environmental coverage, source freshness, and evidence quality separately. Keep scoring semantics unchanged until a separately reviewed design is approved.


## Prediction-level environmental source lineage | 2026-11-16

**Completed:** prediction diagnostics now carry factor-level environmental source lineage for all active species factors. Grid and named-site factors identify source type, availability at the prediction, source/layer status, dataset and observation metadata, and freshness when operational thresholds exist. Actual species-profile source references are preserved and exposed through API v1.

**Validation:** [Python CI #43944587159](https://github.com/markeetox/LUPITA/actions/runs/43944587159) passed **304 tests, 0 failures, 115 warnings**. The species profile audit and artifact upload succeeded. Regression coverage includes source map completeness across all active factors, composite-current limitations, satellite-altimetry attribution for Gulf Stream edge, primary/gap-filled chlorophyll, NDBC water-temperature observation timestamps, tide station/prediction metadata, and unknown/unconfigured freshness.

**Boundaries preserved:** no scores, confidence labels, biological assumptions, weights, source selection, missing-data semantics, ingestion, or data publication changed. NOAA ERDDAP HFR comparison remains paused due to the runner IP blacklist.

**Next milestone: evidence-quality summary.** Build a transparent per-factor classification from the actual profile evidence metadata and references. It must distinguish specific, relevant support from generic/homepage citations, provisional assumptions, and unsupported factors. It must not infer scientific support from URL count, and it must remain separate from source freshness and environmental coverage. Keep score/confidence behavior unchanged.


## Per-prediction biological evidence diagnostics | 2026-11-16

**Completed:** predictions now expose per-factor `evidence_diagnostics` and per-spot `evidence_summary`. Declared status and reference quality are separate. Specific citations with a `sourced` declaration are still labeled unverified; homepage-only references do not masquerade as species-specific evidence. Factor notes and per-reference classifications are retained through API v1.

The summary aggregates configured active-factor weight by evidence status and reference quality. It is diagnostic only, not a probability or calibrated scientific-quality score. The proposed confidence policy remains inactive.

**Validation:** [Python CI #43945487955](https://github.com/markeetox/LUPITA/actions/runs/43945487955) passed **307 tests, 0 failures, 115 warnings**. Species audit and artifact upload succeeded.

**Boundaries preserved:** no score, confidence, species status, numeric band, weight, active flag, gate, minimum coverage, source selection, ingestion, or publication behavior changed.

**Next milestone: source-by-source biological evidence review.** Prioritize the 20 homepage-only named-site SST references and the 12 profiles with elevated active evidence risk. Verify whether each citation actually supports the configured claim for the relevant species, population, life stage, region, and numeric range. Only then decide whether to replace a reference, keep a factor provisional/partly sourced, mark it weak, or leave it as needs-source.


## Source-by-source review of 20 named-site SST factors | 2026-11-16

**Completed:** reviewed all 20 homepage-only named-site SST factors against species-specific fisheries, research, and regional sources. Full findings: `docs/NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md`.

**Result:** Spanish mackerel is the only profile in this batch whose cited evidence closely supports both its configured outer range and ideal interval. Eleven profiles have partial support but important limitations. Eight do not yet have evidence supporting their configured numeric band. The report separates observed occurrence, migration cues, spawning/juvenile temperatures, model-derived associations, and adult thermal preference rather than treating them as interchangeable.

**Next:** owner review of recommended evidence statuses, then update approved references and value notes. Do not change numeric ranges, ideal bands, weights, gates, required flags, or scoring in this step.


### Apply reviewed named-site SST evidence metadata | completed 2026-11-16

Completed the owner-approved metadata-only update across all 20 named-site SST profiles. Specific source references and conservative evidence statuses are now recorded, with factor notes explaining limitations. Classification: 1 sourced, 11 partly sourced, 5 provisional, 3 needs-source. Next work should prioritize a separate evidence search for the three needs-source profiles and regional/life-stage validation for provisional profiles. Do not adjust numeric bands, weights, gates, or scoring without a separate evidence review and approval. Details: [named-site SST evidence review](NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md).


### Named-site SST evidence follow-up | completed 2026-11-16

Reviewed the final three needs-source profiles. All now have specific references and `partly_sourced` status, with notes distinguishing occurrence, migration, bottom temperature, and model-derived estimates from validated SST preference. Next priority: resolve geographic/species-identity caveats for spot and weakfish, then assess the five remaining provisional profiles. Do not adjust numeric bands or model behavior without a separate review and approval. See [evidence review](NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md).


## Active milestone: all-species biological evidence review | 2026-11-17

**Inventory complete; source-by-source review queued.** The current catalog has 130 profiles: 105 grid and 25 site models; 23 temperature-only site pilots, 27 other single-factor models, and 80 multi-factor models. CI species audit #43952010312 parsed and validated all 130 profiles with zero compatibility issues. It identified 64 elevated-risk, 14 partial-risk, and 52 documented-by-current-metadata profiles. The combined active uncertain weight is 37.4 and is not a probability. There are 96 generic-homepage findings across 48 profiles, 3 missing factor-source findings across sailfish and tarpon, and 27 grid `required`-flag warnings.

Sequence:
1. Review bonefish, great barracuda, and Permit, the three remaining temperature-only site pilots.
2. Review all 27 other single-factor models; these are currently all elevated active-evidence risk.
3. Review the 80 multi-factor models by factor family; prioritize the 29 elevated-risk profiles.
4. Audit timing and profile-level biological narratives separately from environmental factor evidence.
5. Apply only approved source/status/note updates and validate after each coherent batch.

Use [SPECIES_EVIDENCE_AUDIT_2026-11-17.md](SPECIES_EVIDENCE_AUDIT_2026-11-17.md) as the master scope and interpretation record. Do not change numeric biology, weights, active flags, gates, required flags, scoring, confidence, source selection, ingestion, or publication during evidence discovery. A specific URL or `sourced` declaration is not proof of claim fit.


### Batch A research complete | 2026-11-17

Reviewed bonefish, great barracuda, and Permit, the three remaining temperature-only site pilots. Recommended great barracuda moves to `partly_sourced` with N=2 telemetry caveats; bonefish and Permit remain `provisional` because available evidence does not validate their numeric SST bands. Research findings and sources are recorded in the master evidence audit. No species JSON or numeric/model setting changed. Apply metadata only after review.

Next: Batch B, the 27 other single-factor profiles, prioritized by gate/required semantics and traceability of their active factor sources.


### Batch B research complete | 2026-11-17

Reviewed the 27 other single-factor grid SST profiles. Research recommendations: 20 partly_sourced, 3 provisional, and 4 needs_source for the active SST claim. The most important finding is that several deep demersal species have bottom-temperature evidence while the model gates on satellite SST. This is a model-to-data design issue to assess separately; no SST values or scoring were changed. Full review is in the master evidence audit.

Next: review metadata recommendations for Batches A and B, then continue with the 80 multi-factor profiles grouped by parameter family and elevated active-evidence risk. Start with factors whose source references are generic or absent and whose weights/gates materially affect eligibility.


## 2026-11-17 | Multi-factor evidence review underway

Batch C has started. Four elevated-risk profiles (African pompano, Almaco jack, black grouper, black sea bass) have been reviewed and their active factor source/status/note metadata updated. Next priority is the remaining elevated-risk multi-factor profiles, grouped by ecological factor family. Preserve all numeric ranges, category maps, weights, gates, required flags, scoring, and confidence behavior until separately supported and approved. See SPECIES_EVIDENCE_AUDIT_2026-11-17.md.


## 2026-11-17 | Multi-factor evidence review update

Eight elevated-risk multi-factor profiles are now reviewed and metadata-updated: African pompano, Almaco jack, black grouper, black sea bass, cubera snapper, gag grouper, red grouper, and red snapper. Continue with the remaining elevated-risk profiles, grouped by habitat/factor family. Preserve all numerical model settings and runtime behavior during evidence review. See SPECIES_EVIDENCE_AUDIT_2026-11-17.md.


## 2026-11-17 | Multi-factor evidence review update

Twelve of the 29 elevated-risk multi-factor profiles have now been reviewed across 36 active factors. Seventeen elevated-risk multi-factor profiles remain, plus 51 other multi-factor profiles. Continue with the remaining high-risk models by ecological factor family, with special attention to SST-vs-bottom-temperature mismatches and proxies that do not match the runtime variable. See SPECIES_EVIDENCE_AUDIT_2026-11-17.md.


## 2026-11-17 | Multi-factor evidence review update

Twelve of the 29 elevated-risk multi-factor profiles have now been reviewed across 36 active factors. Seventeen elevated-risk multi-factor profiles remain, plus 51 other multi-factor profiles. Continue with the remaining high-risk models by ecological factor family, with special attention to SST-vs-bottom-temperature mismatches and proxies that do not match the runtime variable. See SPECIES_EVIDENCE_AUDIT_2026-11-17.md.


## 2026-11-17 | Current all-species evidence review status

Twelve of 29 elevated-risk multi-factor profiles have been reviewed and updated across 36 active factors. Latest validator run #44123016856 passed for all 130 profiles. Current evidence-risk distribution is 55 elevated, 23 partial, 52 documented; combined uncertain active factor weight is 26.4. Remaining work: implement reviewed metadata for Batches A/B, complete the remaining 17 elevated-risk multi-factor profiles and nine partial-risk multi-factor profiles, then review the 51 documented multi-factor profiles and timing/profile narratives. Preserve numeric model settings and runtime behavior.


## 2026-11-17 | Pelagic species evidence review

Reviewed Atlantic blue marlin, Atlantic bluefin tuna, sailfish, and tarpon. Sixteen of the 29 elevated-risk multi-factor profiles have now received source-by-source review; continue with the remaining 13 elevated-risk models, then nine partial-risk and 51 documented multi-factor profiles. Maintain explicit separation between vertical fish dive depth and bathymetric seafloor depth. See SPECIES_EVIDENCE_AUDIT_2026-11-17.md.


## 2026-11-17 | Multi-factor evidence review progress

Twenty of the 29 originally elevated-risk multi-factor profiles have now been reviewed across 77 active factors. Nine elevated-risk multi-factor profiles remain, plus nine partial-risk and 51 documented multi-factor profiles. Continue with the remaining elevated-risk profiles, then review partial/documented profiles and timing/profile-level narratives. Preserve numerical settings and runtime behavior.


## 2026-11-17 | Batch A/B metadata updates applied

Completed metadata implementation for the three remaining temperature-only site pilots and all 27 other single-factor grid profiles. Batch B status distribution is 20 partly_sourced, 3 provisional, and 4 needs_source. All numeric settings and runtime behavior remain unchanged. CI validation: #44124511157. Continue Batch C high-risk multi-factor models after the validator refresh.



## 2026-11-17 | Batch C fourth multi-factor review

Reviewed Hogfish, Jack crevalle, King mackerel, and Red drum across 13 active factors. Continue with the remaining elevated-risk multi-factor profiles, then partial/documented models and timing/profile narratives. The exact remaining profile list will be reconciled against the refreshed validator artifact before the next batch. Preserve numeric settings and runtime behavior. See SPECIES_EVIDENCE_AUDIT_2026-11-17.md.


## 2026-11-17 | Batch C elevated-risk review complete

Completed source-by-source review of all 29 originally elevated-risk multi-factor profiles. The final five were Mahi-mahi, Mutton snapper, Sheepshead, Southern flounder, and Wahoo (26 active factors). Source/status/value-note metadata only; all numerical and runtime behavior remains unchanged.

Next: run/inspect the refreshed species-profile validator, then review remaining partial-risk and documented multi-factor profiles. Resolve the southern flounder South Florida distribution caveat separately before any model-scope or activation decision. See [SPECIES_EVIDENCE_AUDIT_2026-11-17.md](SPECIES_EVIDENCE_AUDIT_2026-11-17.md).


## 2026-11-17 | Validator checkpoint and next evidence queue

Batch C is complete and validated by CI #44127699186 (307 passed, 0 failed). The species audit reports 130 structurally valid profiles and zero compatibility issues. Current evidence risk: 30 elevated, 48 partial, 52 documented; multi-factor subset: 16 elevated, 13 partial, 51 documented. The previously elevated/partial multi-factor profiles have already received source-by-source review. Next focus is the 51 documented multi-factor profiles, verifying actual claim fit rather than treating the validator's documented category as scientific validation. No numerical or runtime changes.


## 2026-11-17 | Documented multi-factor review underway

The first five of 51 documented multi-factor profiles have been reviewed: Black rockfish, Blue rockfish, Bocaccio rockfish, Canary rockfish, and Copper rockfish (11 active factors). Source-reference presence was not treated as scientific validation; SST, bottom-temperature, life-stage and depth-proxy mismatches were recorded. Continue the remaining documented profiles by ecological/factor family. No numeric or runtime changes. See SPECIES_EVIDENCE_AUDIT_2026-11-17.md.


## 2026-11-17 | Documented Pacific nearshore review, batch 2

Reviewed Gopher rockfish, Kelp rockfish, Olive rockfish, Treefish, and Halfmoon (10 active factors). Species-specific habitat and depth sources support broad occurrence, but no reviewed source validated their numeric SST suitability bands. Those factors are now marked needs_source; depth remains partly_sourced with regional/life-stage caveats. Progress: 10/51 profiles, 21 active factors. No numeric or runtime changes.


## 2026-11-17 | Documented California coastal review, batch 3

Reviewed Kelp bass, California yellowtail, Giant sea bass, Opaleye, and Spotted sand bass (10 active factors). Added species-specific sources and conservative claim-fit notes. Numeric tolerance, model-derived preferred-temperature estimates, spawning temperature and SST preference are kept distinct. California yellowtail bathymetry is a weak proxy; Giant sea bass SST remains needs_source. Progress: 15/51 profiles, 31 active factors. No numeric or runtime changes.


## 2026-11-17 | Documented demersal review, batch 4

Reviewed California halibut, Pacific halibut, Petrale sole, Starry flounder, and Pacific cod (10 active factors). Added species-specific agency and research sources. Bottom-temperature records were not used to validate satellite SST; life-stage and seasonal depth differences were documented. Progress: 20/51 profiles, 41 active factors. No numeric or runtime changes.


## 2026-11-17 | Documented salmon thermal-habitat review

Reviewed Chinook, Coho, Chum, Pink and Sockeye (10 active factors). Species-specific North Pacific SST models indicate the configured bands are generally too warm; pink salmon has even/odd-year differences. Bathymetry is only a weak proxy for pelagic salmon and is not equivalent to fish vertical depth. Progress: 25/51 profiles, 51 active factors. No numeric or runtime changes.


## 2026-11-17 | Documented Pacific rocky-reef review, batch 5

Reviewed Lingcod, Cabezon, Kelp greenling, Ocean whitefish and Yelloweye rockfish (11 active factors). Added species-specific habitat/depth sources; SST bands lack numeric preference evidence. Depth and bottom-curvature support is partial, not a validated scoring curve. Progress: 30/51 profiles, 62 active factors. No numeric or runtime changes.


## 2026-11-17 | Documented elasmobranch/tuna review, batch 6

Reviewed Bat ray, Common thresher shark, Leopard shark, Soupfin shark, and Pacific bluefin tuna (10 active factors). Added species-specific sources and recorded vertical-depth versus bathymetry mismatches. Bat ray/soupfin SST remain needs_source; other thermal evidence is partial with region/size caveats. Progress: 35/51 profiles, 72 active factors. No numeric or runtime changes.


## 2026-11-17 | Documented pelagic review, batch 7

Reviewed Opah, Pacific barracuda, Pacific bonito, Pacific hake and Striped marlin (10 active factors). Added species-specific tagging and habitat sources. Flagged unresolved Pacific opah taxonomy; separated pelagic vertical depth from bathymetry. No numeric or runtime changes. Progress: 40/51 profiles, 82 active factors.


## 2026-11-17 | Documented California coastal review, batch 8

Reviewed Barred sand bass, Barred surfperch, Redtail surfperch, Rock greenling and White seabass (10 active factors). Added species-specific sources and conservative temperature/depth notes. Distinguished physiology, ambient fish-depth temperature and bottom-water temperature from preferred satellite SST. Progress: 45/51 profiles, 92 active factors. No numeric or runtime changes.


## 2026-11-17 | All documented multi-factor profiles reviewed

Completed all 51 documented multi-factor profiles across 105 active factors. Final batch included Dungeness crab, Sablefish, Steelhead, Vermilion rockfish, White sturgeon and Yellowtail snapper. Source metadata and evidence notes only; no numerical model or runtime behavior changed. Run a fresh validator and reconcile all remaining elevated/partial evidence and taxonomy/region open items before any model rebuild.


## 2026-11-17 | Transition from evidence review to model-rebuild planning

All 130 profiles have been source-reviewed. Final validator reports 68 elevated, 61 partial, 1 documented; 130 structurally valid, 0 compatibility issues, 0 validator errors. The 51 initially documented multi-factor profiles were reviewed across 105 active factors. Many were reclassified because source presence did not substantiate numeric preference curves or runtime proxy relationships.

Next work is to resolve scope/taxonomy first (Southern flounder, Pacific Opah, Dungeness crab, White sturgeon), then design a source/measurement plan for bottom temperature versus SST and bathymetry versus fish vertical depth. Only after those decisions should model rebuild candidates, numerical bands, factor weights or gates be considered. No such model changes were made.


## 2026-11-17 | Model-rebuild plan, Phase 0 underway

Started scope/identity before factor recalibration. Found 25 grid profiles without latitude bounds; missing `lat_range` means no latitude eligibility filter in the grid scorer. Corrected opah and Dungeness crab accepted taxonomic metadata. Flagged Southern flounder's discontinuous Florida distribution and White sturgeon's freshwater/estuarine scope. The next work is a source-backed geographic register, followed by measurement alignment (SST vs bottom temperature; seafloor depth vs fish vertical depth). No score, numeric band, weight, gate, active flag, or runtime change.

## 2026-11-17 | Phase 0 geographic source pass

Located traceable distribution sources for all 25 grid profiles missing latitude bounds. Do not translate textual endpoints into guessed coordinates; review stock splits, seasonal migration, island absences and disjoint distributions before choosing rectangular bounds or masks. See the geographic register in `docs/MODEL_REBUILD_PLAN_2026-11-17.md`. No model or runtime changes.


## 2026-11-17 | Phase 1 measurement alignment

Documented surface SST versus bottom temperature and ETOPO seafloor bathymetry versus fish vertical depth. Five demersal SST factors are not supported by the cited bottom-water evidence. Pelagic depth factors require scrutiny, especially where they are gates. Next: evaluate candidate bottom-temperature sources and a separate fish-vertical-depth variable. No model or source changes.


Priority correction: all five reviewed pelagic `depth_m` factors are active gates, including mahi-mahi, opah and steelhead. Review gate semantics before any model rebuild; no gates changed.


## 2026-11-17 | Bottom-temperature source evaluation

Copernicus Marine global physics forecast is the leading candidate for a bottom-temperature layer: 0.083° grid, 50 levels, daily sea-floor temperature `tob`, 10-day forecast. Keep research-only until coastal coverage, latency, and independent bottom observations are validated. Do not replace MUR SST or change species factors yet.


## 2026-11-17 | Copernicus bottom-temperature validation protocol

Confirmed daily `tob` sea-bottom potential temperature in the official Copernicus dataset documentation. Identified independent observation candidates across South Florida, Gulf, Atlantic, and Pacific regions, with important sensor-depth and geographic-coverage caveats. Added a read-only protocol covering data pairing, coastal coverage, freshness, and error metrics. No dataset sample has been downloaded yet and no accuracy result is claimed. Next: run a compact recent/historical subset pilot, inspect returned metadata and coastal wet-cell behavior, then match qualifying in-situ profiles. Do not add production ingestion or alter SST/species factors.

### Browser smoke workflow runner pin (2026-11-22)
Pin `.github/workflows/frontend-live-smoke.yml` to `ubuntu-24.04` for Playwright 1.55.0 compatibility. The failed run #45045780761 did not execute browser assertions; rerun and review screenshots/results before marking desktop/mobile QA complete.


## 2026-12-04 | Named-site data plumbing: non-scoring layer coverage inventory

Implemented a research-only site-by-layer coverage diagnostic for the 15 South Florida inlet/cut/flat pilot sites. It samples SST, SST gradient, chlorophyll, chlorophyll gradient, ETOPO depth, bottom slope/curvature, current speed, and current convergence inside each configured site radius. Chlorophyll uses its native primary grid when available; all outputs retain source identity, timestamps, configured stride, aligned-grid spacing, and missing-data semantics. The grid sampler now crops to the local site buffer before computing distances.

The diagnostic is attached only to `latest.json` under `research_diagnostics.named_site_layer_coverage`. It is not consumed by scoring and does not alter `fish.json`, API v1, confidence, eligibility, weights, gates, thresholds, or publication ranking. No NOAA endpoint or acquisition setting changed.

**Next acceptance criteria**
1. Verify focused tests and full Python CI.
2. Inspect the next existing Pull Ocean Data output for all 15 sites and nine candidate layers.
3. Separate source coverage from usable site-scale resolution; an aligned grid cell is not evidence of native resolution.
4. Compare Bonefish and Permit candidate dimensions against their source evidence and life-stage scopes.
5. Build the first multi-factor shadow profiles only from supported, measurable factors. Do not activate unvalidated scoring or promote outputs.


## 2026-12-04 | NOAA RVC source-lineage work deferred by owner decision

The all-years migrated NOAA RVC API probe (run #20) downloaded seven of eleven years. Every successful year had complete target-species SSU row coverage, but the 2021 migrated API/legacy ERDDAP NUM discrepancy remains unresolved, four years returned HTTP 404 from the queried route, and legacy ERDDAP/parent archive retrieval remain unreliable. Full annual counts, discrepancy details, and safe-use rules are recorded in [WHITE_GRUNT_NOAA_RVC_API_RUN_20_2026-12-04.md](WHITE_GRUNT_NOAA_RVC_API_RUN_20_2026-12-04.md).

Per owner decision, defer this source-lineage investigation and continue model-development work. Do not use disputed 2021 zero-only records as confirmed absences, infer absence from missing rows, or claim complete annual coverage. This deferral permits descriptive analysis and shadow-model construction only; it does not authorize production scoring changes.

The new site-by-layer diagnostics passed Python CI #682 (382 passed, 0 failed). Next: inspect the next existing Pull Ocean Data output for South Florida site-level layer coverage, then use those measured coverage/resolution results and the Bonefish/Permit evidence matrices to design the first shadow models.


## 2026-12-04 | All-site FWC habitat context added to shadow diagnostic

Joined the already-ingested FWC Unified Reef Map v2.2 site summaries to the 15-site South Florida research diagnostic. Every pilot site can now be reviewed independently of the production SST ranking, with mapped coverage, Level 0 category coverage/composition, map version/release, class field, and 250 m sampling resolution metadata. The same habitat sample mapping is reused by the production prediction builder to avoid duplicate polygon sampling.

This remains descriptive and shadow-only. Missing FWC input is unknown; a successfully loaded map with no polygon intersection is unmapped, not confirmed habitat absence. No model factors or production behavior changed.

 
## 2026-12-04 | First South Florida shadow-model specification

Added [SOUTH_FLORIDA_SHADOW_MODEL_SPEC_2026-12-04.md](SOUTH_FLORIDA_SHADOW_MODEL_SPEC_2026-12-04.md). Bonefish is first, with shallow-flat foraging, channel/refuge, spawning movement, and thermal context kept separate. Permit is second, with shallow-flat foraging separated from deeper reef-tract occupancy/spawning; the current site set is explicitly insufficient for the reef dimension. White Grunt follows as separate adult reef and juvenile inshore habitat contexts.

The first shadow phase is raw, unweighted, evidence-tagged observations. It does not produce suitability scores or change production. The next acceptance gate is to inspect the first Pull Ocean Data publication generated after the all-site FWC + nine-layer diagnostics commit, then build the measured dimension matrix. Permit reef-tract sample sites must be added before that model dimension can be evaluated.

 
## 2026-12-04 | Permit habitat-network evidence update (Robichaud et al. 2026)

Added a new peer-reviewed telemetry study to the Permit shadow-model design. It links FRT aggregation sites and flats across the Lower, Middle, and Upper Keys; reports seasonal network contraction during spawning, 66 direct reef-to-flat transitions (65 in May), and 22 unique site-flat pairs under a 14-day association method. Named Upper Keys nodes include Biscayne Reef and Biscayne Flats. See the updated [South Florida shadow-model specification](SOUTH_FLORIDA_SHADOW_MODEL_SPEC_2026-12-04.md).

This changes the Permit research architecture: represent seasonal, regionally structured habitat connectivity rather than independent point scores. Do not convert study-specific movement statistics into suitability weights or probabilities. Do not add named nodes until exact coordinates/geometries are grounded in receiver metadata, supplementary data, or authoritative spatial sources.


## 2026-12-04 | Active milestone: Bonefish shadow observations

**Status:** First research-only implementation added on `main`. `pipeline/bonefish_shadow.py` builds per-site raw observations and `pipeline/run.py` publishes them under `latest.json → research_diagnostics.bonefish_shadow_observations`. SST, primary chlorophyll and surface-current speed use nearest finite cells as regional context, never as local site measurements. Distance, grid spacing, cell diagonal, provenance/freshness and 0.5x/1.0x/1.5x diagonal sensitivity are exposed. FWC Level 0 seagrass/soft-bottom coverage is the measurable local shallow-flat context. Channel/refuge remains unestablished; spawning remains a seasonal life-history note. No scores, weights, probabilities, ranks or production consumption.

Acceptance sequence:
1. Confirm CI #685 and focused Bonefish tests.
2. Inspect the next existing Pull Ocean Data publication for all 15 site rows and regional-context provenance.
3. Review distance/window sensitivity per layer; do not select a scientific radius merely from convenience.
4. Validate Bonefish observations against independent effort-aware data or telemetry before discussing calibration.
5. Then begin Permit's seasonal habitat-network sample design; use only authoritative spatial geometries, never figure-estimated coordinates.

No new workflow or branch was created. No production scoring, species profiles, NOAA endpoints or source acquisition settings changed.


**CI follow-up:** Initial runs #685 and #686 each had 388 passed / 1 failed because the synthetic test site lacked latitude/longitude. Corrected the fixture and added a coordinate regression test. The corrected commit still needs a confirmed green Python CI run. Do not close this milestone until that run and a published `latest.json` inspection are complete.


**Verification update:** Bonefish shadow implementation has green Python CI: #687 (389 passed) and #688 (390 passed; 115 warnings), including species profile audit. Source-grid wiring was checked: SST/current use SST-aligned coordinates, while primary chlorophyll uses its retained raw source grid and coordinates. The data branch still contains the pre-integration 19:54 UTC snapshot, so the final acceptance gate is the next hourly Pull Ocean Data publication. Inspect the published Bonefish object for all 15 sites, expected source provenance, distances, freshness and unknowns. Only then mark the milestone complete and move to Permit network geometry.

## 2026-12-07 | Bonefish publication acceptance complete; Permit geometry audit

**Bonefish status:** implementation and live publication acceptance are complete. Pull Ocean Data #274 published research_diagnostics.bonefish_shadow_observations for all 15 sites. FWC, SST and chlorophyll observations are present as described context; chlorophyll is stale and far-field at some sites; HF Radar remains unavailable and is represented as unknown. Pipeline health is degraded but predictions refreshed. This is a publication/integration check, not validation of predictive performance.

**Active research milestone: Permit seasonal habitat-network geometry.** Source audit is recorded in [PERMIT_NETWORK_GEOMETRY_SOURCE_AUDIT_2026-12-07.md](PERMIT_NETWORK_GEOMETRY_SOURCE_AUDIT_2026-12-07.md). Do not add aggregation nodes yet: the 2026 telemetry study data are available on request; NOAA InPort's superficially relevant coordinate table is snapper/grouper-complex data, not Permit. FWC URM v2.2 may define habitat sampling polygons but does not establish Permit aggregation use. USGS/NOAA topobathy lidar may support depth characterization after actual tile and datum review.

Next acceptance sequence:
1. Request permitted receiver/site metadata from Robichaud et al. (2026) authors.
2. Inspect detailed FWC URM habitat classes and source-map lineage for reef-tract habitat sampling units.
3. Inspect actual USGS/NOAA lidar tiles, acquisition dates, CRS/vertical datum, coverage, and resolution.
4. Admit only source-grounded geometries, keeping aggregation nodes, habitat polygons, and flats as distinct types.
5. Build a raw, unweighted seasonal network inventory only after geometry review. No scores, ranks, probabilities, or production integration.

**FWC schema finding:** The live URM v2.2 polygon layer exposes provider lineage and detailed ClassLv1–ClassLv4 attributes, including multiple reef-form classes. Next FWC task is a bounded spatial feature query for the South Florida / Keys reef-tract envelope, retaining original source/class fields and checking geometry validity/coverage. This creates habitat sampling units only; it does not identify Permit aggregation nodes. No geometry has yet been extracted or admitted.

### Permit geometry work update: extraction tooling added

Two research-only audits are now wired into the existing manual Biscayne Bay GIS geometry audit workflow:
- FWC URM v2.2: source footprints, reef zones, unified Level 1 detailed habitat polygons, and a separately reported overlapping reef-detail view over the published USGS FRT lidar extent.
- USGS FRT lidar: metadata and archive-header inventory without downloading large raster archives.

Next acceptance sequence:
1. Run the existing Biscayne Bay GIS geometry audit workflow manually and inspect the FWC artifact for pagination completeness, feature counts, source-map distribution, Level 1 class distributions, and geometry validation.
2. Inspect USGS archive headers and then list archive members before selecting any raster tile. Confirm CRS, vertical datum, pixel size, nodata, acquisition epoch, tile bounds, and vertical uncertainty from actual raster metadata.
3. Review FWC source-map footprints and detailed polygons against lidar coverage; retain provider identity and do not count overlapping reef-detail features twice.
4. Build a reef-tract habitat sampling frame only from validated polygons. Keep this separate from Permit aggregation nodes, which still require study/receiver evidence.
5. No Permit network edges until movement evidence supports them; proximity alone is not a confirmed transition.

**Tooling CI:** Python CI #693 passed with 400 tests, 115 warnings. The first metadata-parser test exposed and corrected a datum-token regex issue. Live extraction is still pending: manually run the existing GIS audit workflow and inspect its review artifact before using any FWC polygon or lidar data.


## Permit habitat geometry and lidar archive follow-up (2026-12-08)

**Completed:** manual GIS audit run [47946717081](https://github.com/markeetox/LUPITA/actions/runs/47946717081) succeeded and uploaded artifact [16117126408](https://github.com/markeetox/LUPITA/actions/runs/47946717081/artifacts/16117126408). FWC URM v2.2 returned 37,673 Level 1 polygons (38 pages), 16 reef zones, and 10 source-map footprints within the USGS lidar release envelope. Polygon rings and EPSG:4326 coordinate bounds passed. The overlapping reef-detail view duplicates the Level 1 feature count and is non-additive. The workflow persisted 219 FWC tidal-flat source polygons and the Biscayne habitat audit to `main` in commit `014bdd7cf854c30bada3c5bace05e2738b627698`.

**USGS source status:** metadata and HTTP headers verified. Historical survey windows are 2016/2017 and 2018/2019; 939.4 km2 reported coverage; 1 m binning; horizontal source NAD83 / UTM Zone 17N transformed to NAD83 NSRS2011; vertical NAVD88/GEOID12B. Range requests are supported. Lidar ZIP is 3.45 GB, processed TIN ZIP 5.29 GB, habitat clips ZIP 22.8 MB. No archive member listing or raster metadata inspection has yet occurred; no depth values are eligible for use.

**Next acceptance sequence:**
1. Build a read-only ZIP member inventory using bounded HTTP range requests. Inspect the 22.8 MB HabitatClips archive first; list members of the two multi-GB archives without downloading them wholesale.
2. Identify relevant tiles by filename and geographic coverage, then inspect actual raster headers/metadata for CRS, vertical datum, pixel size, nodata, acquisition epoch, tile bounds, and vertical uncertainty.
3. Compare verified raster tile footprints with the FWC source footprints and Level 1 polygons. Preserve source provider and class lineage; do not double-count overlapping detail views.
4. Build only a research habitat sampling frame from validated polygons/rasters. Do not convert reef habitat into Permit occupancy, aggregation nodes, or movement edges.
5. Obtain independent Permit study/receiver evidence before adding aggregation sites or network transitions. Proximity is not movement evidence.

No production scoring, weights, gates, predictions, or source endpoints changed in this milestone.


## USGS FRT archive follow-up (2026-12-08)

The bounded central-directory inventory now succeeds for the 5.29 GB ProcessedTIN archive: 67 members across five block folders. It also confirms 43 HabitatClips members. The 3.45 GB LidarFiles archive remains unresolved because the final 22-byte HTTP range request timed out; this is a transport issue, not evidence of corruption. See [USGS ZIP inventory follow-up](USGS_FRT_ZIP_INVENTORY_FOLLOWUP_2026-12-08.md).

**Current next steps:**
1. Verify Python CI #700 and GIS audit #148.
2. Inspect the ten bounded ProcessedTIN sidecars (`metadata.xml` and `prj.adf`) for block provenance, coordinate reference information, acquisition lineage, and any useful TIN metadata. Preserve exact source text.
3. If sidecars identify useful block extents or metadata, compare those with FWC source footprints and reef habitat polygons. Do not infer coverage from filenames alone.
4. Resolve LidarFiles archive listing with a bounded retry/backoff or alternate central-directory access only if needed; do not download the 3.45 GB archive wholesale.
5. Actual elevation/TIN data inspection remains a separate gate. Verify coordinate reference, vertical datum, spatial coverage, data structure, nodata/void representation, acquisition epoch, and uncertainty before extracting any elevation values.
6. Keep historical measurements and spatial coverage limits explicit. No Permit aggregation nodes or network edges without independent study/receiver evidence.

No production scoring, weights, gates, thresholds, prediction behavior, or NOAA acquisition settings change during this research.


**Verification:** Python CI [#48000975479](https://github.com/markeetox/LUPITA/actions/runs/48000975479) passed **408 tests**, 115 warnings. The species audit found 130 structurally valid profiles, zero model compatibility issues, and 130 still needing research/model rebuilding. Await GIS audit #148 artifact before accepting any extracted sidecar metadata.


**Archive inventory update (2026-12-08):** all three USGS archive central directories are now successfully inventoried in GIS audit [#47999628547](https://github.com/markeetox/LUPITA/actions/runs/47999628547): HabitatClips 43 members, LidarFiles 60, ProcessedTIN 67. The prior LidarFiles timeout was transient. LidarFiles contains 2016/2019 GeoTIFF elevation members of approximately 2.87 GB and 2.82 GB uncompressed, plus small sidecars. No member contents have yet been extracted. Next inspect only bounded metadata/georeferencing sidecars before deciding whether any elevation data merits further handling. See [the detailed inventory report](USGS_FRT_ZIP_INVENTORY_FOLLOWUP_2026-12-08.md).


**Next bounded metadata inspection:** a second extractor now targets only the six small LidarFiles GeoTIFF sidecars (two world files, two auxiliary XML files, two metadata XML files), with a strict 1 MiB total transfer budget. The processed-TIN extractor remains limited to ten small per-block metadata/projection files. Both are wired into the GIS audit; Python CI #702 and GIS audit #149 are pending. Inspect actual sidecar contents before deciding whether to handle any TIN/elevation payloads.


**Workflow integrity correction (2026-12-08):** GIS audit #149 showed an overall success while both new sidecar extraction steps failed because direct script imports could not resolve the `scripts` package. Those steps had `continue-on-error`, masking the failure. Fixed both imports and made ZIP inventory + sidecar extraction blocking. Corrective GIS audit [#152](https://github.com/markeetox/LUPITA/actions/runs/48003436517) is pending. Do not proceed to raster-header inspection or interpret TIN/lidar metadata until its artifact contains verified sidecar outputs.


**Latest verified gate (GIS audit #157):** all six Deflate64 lidar sidecars extracted and CRC-verified with only 13,855 transferred bytes. Metadata indicates 1 m cells, NAD83(2011)/UTM 17N, single-band 32-bit float TIFFs, and shared coverage extent. The 2016 XML's unknown vertical datum conflicts with the dataset-level USGS processing record and remains unresolved; 2019 XML specifies NAVD88. Do not use the raster in model inputs yet. No TIFF/overview payload was downloaded. The next gate is to find a safe bounded way to inspect the actual TIFF header or a separately hosted authoritative equivalent without downloading/decompressing gigabytes. See the detailed USGS archive report.


## 2026-12-08 | USGS GeoTIFF inspection checkpoint

GIS audit #163 passed and verified the bounded TIFF header-inspection step. Both source files are little-endian BigTIFF, but their first IFDs sit at approximately 99% of the uncompressed member and are inaccessible within the 4 MiB prefix limit. This is header-only evidence, not raster/IFD validation. The run also verified the five ProcessedTIN metadata/projection sidecars; projection is NAD83(2011) / UTM Zone 17N, with March 2021 CreateTin lineage. Vertical reference and usable elevation content remain unverified for the TIN structures; the 2016 TIFF vertical-CRS conflict remains unresolved.

Next: inspect the small HabitatClips archive and evaluate whether ProcessedTIN structure metadata can be validated without bulk extraction. Do not expand TIFF decompression toward multi-gigabyte IFD offsets. No production inputs or model behavior changed.


## Next research gate: USGS HabitatClips archive

**Implemented; full GIS audit #169 running.** The existing GIS audit now extracts a fixed allowlist of 43 HabitatClips members under a 32 MiB compressed-range budget, 20 MiB per-member limit and 64 MiB aggregate uncompressed limit. It verifies ZIP CRCs and reports each of five block shapefile headers/extents, DBF schema and projection WKT, while retaining the USGS metadata and habitat-type dictionary. Python CI #718 passed (420 tests, 0 failures, 115 warnings). Do not treat contents as verified until the run artifact is inspected.

Important lineage: official USGS metadata says the HabitatClips map is FWC Unified Reef Map v2.0 clipped to the 2016/2019 DEM intersection footprint, with added unclassified polygons where the DEM extends beyond the map. This is historical analysis context, not a current habitat survey. The ProcessedTIN sidecars reference `Diff_m Mass_Points`; assume no absolute-depth use until TIN semantics are verified.

After artifact inspection, compare the historical v2.0 clip with the separately inventoried FWC v2.2 map while preserving source version, block, class, and unclassified/unknown distinctions. Keep all outputs research-only.


## Completed: HabitatClips bounded extraction and artifact inspection

**Verified in GIS audit #169.** The 43-member allowlist extraction completed with CRC verification. Five block shapefiles use NAD83(2011) / UTM zone 17N and contain 73 `ClassLv2` records. These are multipart dissolved class aggregates, not individual habitat patches (31,871 parts; 2,663,207 vertices). Metadata establishes FWC-FWRI Unified Reef Map v2.0 Class Level 2 lineage, merged with USGS footprint-derived `Unclassified` polygons and clipped to the 2016/2019 lidar footprint intersection. Preserve `Unclassified` separately from `Not Classified`.

**Next:** build a research-only spatial comparison between these historical v2.0 block aggregates and the already inventoried FWC v2.2 polygons. First verify coordinate transformations, block coverage, geometry validity and overlap accounting; then report class crosswalks and areas with source versions kept explicit. Do not call geometry records patches, do not infer current habitat or fish use, and do not use the comparison in production scoring. The 2016 vertical CRS discrepancy remains unresolved and is not addressed by this habitat overlay.


## 2026-12-08 | Historical HabitatClips v2.0 lineage vs FWC v2.2 comparison

**Baseline implemented; full GIS audit #171 running.** Added research-only comparison script, tests, workflow step, and artifact output. The Python test stage passed after installing GeoPandas in the workflow. Independent reproduction from artifact #169 gives 73 historical records (51 valid, 22 invalid), 27,512 FWC v2.2 features within the union of five USGS block extents (89 invalid, 27,423 valid), and 14,585 positive-area feature-pair intersections. Summed pairwise intersection area is 290.1304 km²; it is not dissolved unique coverage. The preliminary 19,706-pair count was not reproduced and is superseded.

Largest discrepancy: historical Seagrass Continuous area 98.1017 km² vs 13.3966 km² pairwise intersection with valid v2.2 features. Treat this as a map-version/coverage question, not ecological change. Preserve Unclassified separately from Not Classified. No geometry repair or class normalization was applied.

Next gates: inspect #171 artifact; add bounded geometry-repair sensitivity with area deltas; compute dissolved unique coverage by class/source; then review class definitions and investigate the seagrass discrepancy. All work remains research-only, with no production scoring or Permit fish-use/network claims.


## 2026-12-08 | GIS audit #171 completed

GIS audit [#171](https://github.com/markeetox/LUPITA/actions/runs/48090330689) completed successfully on commit `d2c0c0abbecf0d29e144217b1cabf0607d6fc1b3`. All workflow steps passed, including the research-only USGS v2.0-lineage vs FWC v2.2 comparison, GeoTIFF bounded header inspection, candidate validation, and artifact upload. Artifact `16182790224` was downloaded and the comparison JSON inspected.

The workflow independently reproduced 14,585 positive-area feature-pair intersections and 290.130374 km² summed pairwise intersection area (not dissolved unique coverage). It confirmed 73 historical USGS class-dissolved records (51 valid, 22 invalid), 37,673 FWC v2.2 features (96 invalid overall), 27,512 FWC features in the union of five USGS block extents (89 invalid, 27,423 valid candidates). CRS transform to EPSG:6346 was applied. All invalid geometries were excluded without repair.

Important precision correction: Unclassified did have 35 extremely small positive-area sliver intersections totaling approximately 3.62e-6 km², not literal zero. This is negligible at the report scale and does not change the interpretation that it is a footprint-derived outside-source category, not biological absence. It remains distinct from Not Classified.

The Seagrass Continuous discrepancy remains: 98.101728 km² valid historical area vs 13.396638 km² pairwise intersection area (13.66% of historical area). This is a mapping/version discrepancy requiring investigation, not proof of ecological change. No production model or data was changed. Next gates remain bounded geometry-repair sensitivity, dissolved unique-area accounting, and source-definition review.

## 2026-12-08 | Geometry repair sensitivity

**Implemented; Python CI passed; full GIS artifact run pending.** The research comparison now runs bounded Shapely `make_valid` diagnostics on invalid historical and FWC candidate geometries, preserving original data and reporting per-feature area/type/validity deltas. Hard cap: 256 invalid features per source. A diagnostic pairwise overlay measures sensitivity relative to the unrepaired valid-only baseline. It is not dissolved unique coverage and does not replace source geometries.

Regression coverage includes a self-intersecting bow-tie polygon. Python CI #48096558113 passed 423 tests, 0 failures. GIS audit #48096431215 remains queued behind the prior GIS audit. Next: inspect the full GIS artifact and report how much repair changes the pairwise results; then separately implement dissolved unique-area accounting.

## 2026-12-08 | Dissolved unique-area accounting

**Implementation committed; validation pending.** Comparison now emits dissolved global unique areas for valid historical USGS geometry and FWC v2.2 geometry within the union of the five USGS block bounding boxes, plus their single dissolved common overlap. It also emits unique per-class areas and dissolved class-pair intersections. Class-level outputs may overlap across classes and are explicitly non-additive. Invalid geometries remain excluded; repair sensitivity is a separate diagnostic.

A regression test checks overlapping polygons and distinguishes unique overlap from the larger pairwise sum. Python CI #48098593055 and GIS audit #48098592742 are pending. Next: validate CI, inspect the actual GIS artifact, compare unique overlap with the 290.130374 km² pairwise baseline, then move to source-definition-backed class crosswalk and the Seagrass Continuous lineage discrepancy.

## 2026-12-08 | FWC class crosswalk source review

Completed a source-definition review using FWC's 2016 Mapping Guide, URM v2.0 User Guide, and URM v2.2 metadata. Documented four supported label variants for dredged/excavated, continuous seagrass, discontinuous seagrass, and scattered coral/rock in unconsolidated sediment. Other non-identical classes remain un-crosswalked pending direct definition support. Preserve the distinction between USGS `Unclassified` (outside source-map coverage in this lineage) and `Not Classified` (unclassified habitat). FWC warns that cross-time map comparisons may be affected by mapping/collection/processing differences and that URM is not survey data.

The crosswalk is documentation-only; no source class values are normalized or overwritten. See the comparison report for definitions and official source links.

## 2026-12-08 | Geometry-repair sensitivity findings

GIS audit #48096391177 completed successfully. All 111 invalid candidates (22 historical, 89 FWC) were successfully made valid; no failures. Every invalidity reason was a ring self-intersection. Individual geometry areas were preserved to floating-point precision. Yet including the formerly excluded features changed the pairwise overlay from 14,585 pairs / 290.130374 km² to 35,033 pairs / 940.117157 km². The +649.986783 km² difference is an inclusion effect, not area created by repair, and the pairwise sum is not unique coverage.

Next: validate the latest explicit attribution fields, then inspect the current GIS artifact with dissolved unique-area outputs. Do not use repaired pairwise totals as unique habitat area or production evidence.

Latest Python CI #48100236714 passed 424 tests, 0 failures. The current full GIS artifact run #48100236776 remains queued; actual unique-area source-layer values are still pending.

## 2026-12-08 | Unique-area index-alignment correction

Caught and fixed a Pandas index-alignment issue in the first local unique-area calculation. The initial 150.88 km² common overlap was invalid and is superseded. The clipped FWC GeoSeries now preserves original candidate indexes; a regression test uses non-contiguous indexes [7, 19].

Corrected local result against the inspected source artifact: historical unique area 377.410355 km²; FWC unique area within the block-bbox union 2,658.825290 km²; global unique overlap 290.130364 km². The pairwise sum is 290.130374 km², only ~9.9 m² higher. Thus global pairwise overlap is effectively unique for this input set. The broad FWC envelope is not an exact lidar footprint. Latest corrected GIS audit is queued for workflow-level verification.

Corrected index-preserving implementation passed Python CI #48101861783: 424 tests, 0 failures. Full corrected GIS audit #48101861767 is queued behind an older GIS audit.


## 2026-12-08 | USGS/FWC map-version comparison: workflow verification complete

The corrected index-preserving unique-area implementation is now verified by successful [GIS audit #48101861767](https://github.com/markeetox/LUPITA/actions/runs/48101861767), run #179, on commit `955b521ac505cd364aff07c4ac3a9a57897b6d82`. Artifact **16187249701** was downloaded and its comparison JSON inspected.

Verified results: historical dissolved unique area **377.410355 km²**; FWC v2.2 dissolved unique area within the union of five USGS block bounding boxes **2,658.825290 km²**; global dissolved common overlap **290.130364 km²**; pairwise intersection sum **290.130374 km²** (approximately 9.9 m² difference); **14,585** positive-area pairs. The FWC denominator is a broad bounding-box envelope, not the exact lidar footprint.

Historical Seagrass Continuous remains **98.101728 km²**, with **13.396638 km² (13.6559%)** overlapping valid FWC v2.2 geometry. This is a map-version/source-coverage discrepancy to investigate, not ecological change. Next research task: trace the source-map footprints, contributing source identifiers, acquisition dates and class lineage behind the Seagrass Continuous difference. Preserve original labels and source provenance; do not normalize unsupported classes or infer fish use.

The geometry-repair sensitivity output remains separate from the valid-only unique-area baseline. No production habitat layer, Permit network, species profile, score, probability, ranking, or prediction input was changed.


## 2026-12-08 | Seagrass Continuous source-lineage correction

Targeted source-lineage analysis found that the historical USGS Seagrass Continuous polygon (Block03; **98.101728 km²**) lies entirely inside the FWC Florida Keys NOAA source footprint (2006–2011; 1 acre MMU). The FWC v2.2 valid-only overlap of **13.6559%** was incomplete because it excluded invalid geometries.

FWC feature OBJECTID **27246** (Keys NOAA; Level 4 Sand, Seagrass (Continuous)) is invalid due to a ring self-intersection. Its diagnostic make_valid copy preserves area to floating-point precision and contributes **84.705094 km²** of overlap. Valid FWC features contribute **13.396618 km²**; combined unique overlap after diagnostic repair is **98.101712 km²**, approximately **99.9999845%** of the historical class area. This corrects the earlier interpretation: the apparent map-version gap is largely an invalid-geometry exclusion effect, not evidence of ecological change.

A repeatable source-lineage diagnostic and source-footprint input were added to the existing GIS workflow. Python CI #733 passed 425 tests, 0 failures. GIS audit #48112068145 (run #183) completed successfully. Its uploaded artifact confirms the source-lineage output and feature-level attribution: 635 `Keys NOAA` continuous-seagrass candidates, six invalid, with OBJECTID 27246 contributing 84.705094 km² after diagnostic repair. Combined unique overlap is 98.101712 km² (99.9999845% of the historical class), and the Florida Keys NOAA source footprint intersects 100% of the historical geometry. All workflow steps passed. Next: inspect the new workflow JSON, confirm source and footprint attribution, then retain the corrected interpretation in the comparison report. No production model or data changes.


## 2026-12-08 historical invalid-record lineage diagnostic

Added `historical_invalid_lineage` to the research-only USGS HabitatClips v2.0 vs FWC URM v2.2 comparison output. For each of the 22 invalid historical USGS records, the diagnostic applies `shapely.make_valid` to a temporary copy and records its source row index, USGS block, original class, validity reason, original/repaired geometry types, validity, area delta, FWC feature-intersection count, dissolved overlap by original FWC v2.2 class, and any intersecting FWC source-map footprints.

FWC v2.2 candidate geometries are included when valid or when a temporary repair succeeds. Within each FWC class, overlaps are dissolved before measuring area; valid FWC overlap and repaired-invalid FWC overlap are reported separately. Different FWC classes may overlap, so their areas are not additive. Each historical record is also an independent diagnostic; per-record overlap totals must not be summed as global unique coverage where historical records overlap.

A regression test covers an invalid historical polygon that, after diagnostic repair, intersects both a valid FWC feature and an invalid FWC feature repaired in a separate diagnostic copy, plus a source-map footprint. Python CI run #735 (run ID 48122882236) passed **426 tests, 0 failures**. The full GIS audit #185 (run ID 48122882376) is pending; no full-source numerical findings are claimed until its artifact is inspected.

This output is lineage and comparison diagnostics only. It does not alter source geometries, class labels, production habitat, Permit network evidence, species profiles, scoring, predictions, or data exports.


## Completed research milestone — 2026-12-08

- [x] Add and verify per-feature lineage diagnostics for all invalid historical USGS habitat polygons against FWC v2.2 classes and source-map footprints (GIS audit #185, artifact 16197772040).
- [x] Confirm all 22 temporary historical geometry repairs are valid/non-empty and area-preserving to floating-point precision.
- [x] Distinguish valid FWC overlap from overlap contributed by FWC candidates that require diagnostic repair; retain explicit non-additivity and lineage caveats.
- [ ] Keep repaired geometries diagnostic-only. Do not promote them to production habitat or use them as Permit occupancy/aggregation evidence without independent source validation.


## Completed research milestone — 2026-12-08

- [x] Review source-footprint intersections and source metadata for the 22 invalid historical USGS habitat records.
- [x] Document non-exclusive source-footprint coverage, Date_Range/MMU caveats, provider-specific imagery and field methods, and FWC URM integration/edit history.
- [ ] Preserve source/class-level overlap as research diagnostics only; do not interpret source footprints as exact per-feature provenance, current habitat, or Permit use.


## GIS lineage verification update — 2026-12-08

- [x] Verify per-historical-record FWC v2.2 overlap grouped by exact provider source and class (GIS audit #187, artifact 16206148006).
- [x] Retain separate valid-FWC and repaired-invalid-FWC overlap attribution and explicit non-additivity caveats.
- [x] Confirm GIS audit #187 succeeds after #186's transient Range-request timeout and artifact-finalization failure.
- [ ] Do not treat summed per-record source/class overlaps as global habitat area or current ecological condition.
- [ ] Keep USGS 2016/2019 lidar raster extraction blocked until TIFF IFD/tags, tile offsets, CRS, vertical datum, nodata, acquisition epoch, tile bounds and uncertainty can be independently inspected. Current bounded header probe cannot reach the IFD within its 4 MiB cap; no raster samples were read.

## FWC v2.2 source-label attribution gate | 2026-12-08

**Completed:** reviewed the official Layer 7 schema and v2.2 metadata against the source labels in GIS audit #187. Confirmed the layer's source/class fields and dissolve fields; documented strong, related-but-not-exact, and unresolved source-label correspondences in the comparison report.

**Next:**
1. Obtain an authoritative crosswalk or original source geodatabase/project metadata mapping exact FIRST_Source strings to component source records.
2. Resolve Biscayne East NPS, Biscayne East NSU, and Unified Patch Reef Map v1.3 only where direct evidence supports the mapping.
3. Preserve original labels and distinguish source-footprint overlap from actual feature lineage; do not infer per-feature provider provenance from footprint intersection.
4. Keep all attribution research-only. Do not change habitat geometries, Permit network evidence, production inputs, scoring, predictions, or NOAA settings.

## BNP source-component attribution | 2026-12-08

**Completed and artifact-verified.** GIS audit #188 returned 8,506 Layer 3 BNP detailed habitat polygons; all 8,506 have raw `Source=Biscayne_NPS`, with geometry checks passing. This is related to the Layer 7 `Biscayne East NPS` source group by BNP component lineage, but it is not an exact attribute alias and must not be normalized without a direct crosswalk. Layer 3 is overlapping and remains separate from Layer 7 totals.

1. Preserve both source labels verbatim and keep exact alias unresolved.
2. Keep Layer 3 research-only; do not infer Permit occupancy, aggregation, or movement from mapped habitat.
3. Return focus to validating the complete LUPITA data pipeline and the two-branch architecture: `main` for code/runtime, `data` for generated exports.


## Production pipeline reliability gate | 2026-12-08

**Blocking issue:** published `data/latest.json` (2026-12-08 16:34:13 UTC) reports failed refresh because required MUR SST (`jplMURSST41`) returned HTTP 403 from both configured NOAA ERDDAP hosts; the runner IP is explicitly reported as blacklisted. Last-known-good predictions were preserved, but they are not freshly generated.

1. Manually run the existing `Diagnose SST ERDDAP access` workflow to test both hosts with metadata, small South Florida, and production-size queries.
2. If both remain blocked, request NOAA to remove the runner IP from the blacklist; assess whether hourly identical broad-grid requests need a better approved request/caching strategy.
3. Independently evaluate an equivalent surface-SST source only if NOAA access cannot be restored; do not substitute bottom-temperature data for SST.
4. After an approved fix, verify multiple scheduled/manual pipeline cycles, fresh timestamps, `pipeline_health=healthy`, prediction refresh, and successful `data` branch publication.
5. Preserve the two-branch architecture: `main` for code/runtime/config/tests; `data` for generated exports only.

No endpoint, request cadence/bounds, health gate, model scoring, or prediction behavior is changed by this research gate.


## Coastal fishing access and unified species coverage | 2026-12-08

**Architecture decision:** LUPITA is one connected species and fishing-intelligence system across shore, inshore, reef and offshore environments. Do not create a separate shore-only species catalog. Access locations are distinct spatial records linked to the same canonical species system and environmental/habitat evidence. Access filters affect reachable opportunities, not which species exist in the catalog.

**Research foundation added on `main`:**
- `data/spatial/coastal-fishing-access-sources.json`
- `docs/coastal-fishing-access-research-plan-2026-12.md`

**Official source inventory:** FWC Fishing Pier Finder (public piers, jetties, fishing-specific bridges and fishing fingers); Florida DEP Coastal Access Guide (public coastal access and amenities, not fishing permission); FWC Where to Saltwater Fish (regional named destinations/species/seasonal guidance); FWC Boating and Angling Guides (regional maps, piers, ramps and regulations).

**Next gates:**
1. Inspect the FWC Pier Finder ArcGIS item and identify the authoritative operational layer/service URLs, schema, IDs and update metadata.
2. Identify the DEP Coastal Access Guide's authoritative access layer and metadata.
3. Extract South Florida candidate records for Miami-Dade, Broward, Palm Beach and Monroe, preserving original IDs and attributes.
4. Crosswalk bridge candidates against existing NOAA ENC and county bridge/causeway geometry to avoid duplicates; geometry alone does not establish fishing permission.
5. Independently verify fishing permission, managing authority, hours, fees, parking, swimming restrictions and closures.
6. Add species-site links only from site-specific evidence or validated model coverage. Regional fishing advice remains regional guidance.
7. Add extraction, schema, geometry and provenance tests after source schemas are confirmed.

No production scores, species profiles, prediction behavior, NOAA configuration, API contract, map behavior or `data` branch exports change until source extraction, permission review and promotion criteria are approved.


## Coastal access implementation | 2026-12-08

**Unified species decision:** all existing species remain in the same canonical catalog across beach/surf, shoreline, inlet/pass, bridge/pier, flats, bays, reefs and offshore environments. Regional species guidance is not converted into individual site claims. Access filters affect reachable opportunities, not species identity or catalog membership.

**Implemented on `main`:**
- `data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json`: 16 FWC named South Florida destinations (4 Miami-Dade, 2 Broward, 10 Palm Beach), with no invented geometry or permission status. Regional species, seasonal and habitat context is retained separately for Miami-Dade/Broward and Palm Beach.
- `scripts/audit_dep_coastal_inlets.py`: research-only extractor for official FDEP Coastal Inlet Management layer 7. Preserves source IDs/attributes, captures service metadata, queries a South Florida WGS84 envelope, validates point geometry and refuses partial pagination.
- `.github/workflows/coastal-inlet-audit.yml`: focused tests on relevant main pushes; manual dispatch performs extraction and uploads a research artifact.
- `tests/test_dep_coastal_inlets.py`: extraction input and evidence-scope tests.
- `data/spatial/coastal-fishing-access-sources.json`: now registers the verified DEP inlet endpoint.

**Next gates:**
1. Confirm the push-triggered focused test workflow passes.
2. Manually dispatch Coastal inlet source audit; inspect source metadata, GeoJSON records, county counts, coordinate validation and any source errors.
3. Resolve FWC Pier Finder's underlying feature-service endpoint/schema and extract its fishing-specific structures.
4. Identify the raw DEP Coastal Access Guide beach-access layer, then verify individual fishing permission independently.
5. Crosswalk extracted inlet, pier/bridge and beach candidates against existing NOAA/county spatial geometry to avoid duplicate physical features.
6. Add individual species-site links only with site-specific observations/research or validated spatial model coverage; keep FWC regional guidance explicitly regional.

The DEP inlet extraction is not yet executed and has no claimed feature count. The source layer is management context only, not proof of access, permission, fish presence, navigational boundary or catch likelihood. No production scores, profiles, prediction behavior, API/map output, NOAA config or `data` exports change at this stage.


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


## 2026-12-09 | Coastal access extraction review and FWC source discovery

- DEP Public Beach Access Sites extraction completed: 644 records; four core counties account for 515, and the spatial envelope also returned 129 neighboring-county records. `FISHING_PIER=Yes` is sparse and is not a complete pier inventory.
- DEP Coastal Inlet Management extraction completed: 24 points. Both datasets remain research-only and do not establish fishing permission or fish presence.
- FWC Florida Fishing Pier Finder ArcGIS Web AppBuilder item identified: `bd38784e43d74550b682e448ef1f7a71`. Underlying service URLs and schemas remain unresolved.
- Next: recover the FWC map's operational layer endpoints and schema; verify source freshness; cross-check FWC structures against DEP access context; then verify current rules with managing authorities. Do not promote these records to production scoring or predictions.


## 2026-12-09 | FWC Pier Finder automated service discovery

The official FWC app item is known, but its raw ArcGIS item data could not be inspected through the current direct research interface. To avoid guessing at a FeatureServer URL, an automated, research-only audit has been added:

1. Run `python scripts/audit_fwc_pier_finder.py --output-dir artifacts/fwc-pier-finder-audit`.
2. Inspect the app item metadata and linked Web Map item ID.
3. Inspect every operational layer URL and retrieved layer schema.
4. Only after reviewing the artifact, design a bounded South Florida feature query that preserves source OBJECTIDs and original attributes.

The manual Coastal access source audit workflow now runs this audit and uploads its JSON report alongside the DEP research artifacts. The script records source-unavailable/partial outcomes explicitly and never treats them as an empty dataset. It does not download feature records, infer coordinates or change production behavior.

**Next gate:** manually dispatch the workflow on `main`, inspect the FWC service audit artifact, and then decide which verified layer(s) warrant South Florida extraction.


## 2026-12-09 | FWC source resolved; bounded extraction next

The manual audit [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904) resolved the FWC app to one operational point FeatureServer layer:

- App item: `bd38784e43d74550b682e448ef1f7a71`
- Web map: `8460570c0aa04dfb85e31499e2fd0626`
- Layer: `Fishing_Piers_Jetties_and_Bridges_Public/FeatureServer/0`
- Service item: `6158f62bd4fc411f82e5d9dc58ad9238`

The layer contains source coordinates and useful access/structure context fields. A bounded extractor now discovers the source's County values and queries only the South Florida target counties. The manual workflow runs its tests and extraction, uploading a research-only GeoJSON and summary.

**Next gate:** manually dispatch the workflow; inspect actual county and structure-type counts, point geometry and source IDs; then crosswalk against DEP access points and the existing FWC destination candidates. Do not promote the points to production or infer current permission or fish presence.


## 2026-12-09 | FWC extraction result and geometry validation gate

The first bounded FWC South Florida extraction completed in [workflow #48322885849](https://github.com/markeetox/LUPITA/actions/runs/48322885849) and returned 133 records: Broward 19, Collier 6, Lee 23, Martin 12, Miami-Dade 10, Monroe 21, Palm Beach 28 (one source county value is capitalized `Palm beach`) and St. Lucie 14. Structure types: 106 fishing piers, 16 fishing bridges, 10 fishing jetties and 1 fishing fingers record. All 133 source FIDs and names are populated and FIDs are unique.

**Important validation finding:** the first artifact preserved ArcGIS point geometry objects (`x`/`y`) instead of valid GeoJSON Point geometry. The extractor has been corrected to convert to `[longitude, latitude]`, validate WGS84 bounds, and fail closed for invalid geometry or duplicate/missing source IDs. Focused tests cover valid conversion and invalid coordinates.

**Next gate:** run the corrected manual workflow, then verify all 133 geometries, source-ID uniqueness, county/type counts, duplicate locations, coordinate consistency against `LonDD`/`LatDD`, and overlap with DEP beach access and existing FWC destination candidates. Keep the data research-only. Source status, hours, condition, amenities, fees, access and fishing permission require current authority verification. No fish presence, species association or catch probability is inferred.


## 2026-12-09 | Corrected FWC extraction validated

Manual Coastal access audit [#48328657124](https://github.com/markeetox/LUPITA/actions/runs/48328657124) completed successfully on `main` at `ef3ee8e20d929ed454111680413fa6c79b3d05f8`. All 13 workflow steps passed, including the corrected FWC extraction and both DEP research extractions. Artifact `16295249026` contains 133 FWC records. All 133 features now have valid GeoJSON `Point` geometry with two finite WGS84 coordinates, and all 133 FID values are unique. County counts remain Broward 19, Collier 6, Lee 23, Martin 12, Miami-Dade 10, Monroe 21, Palm Beach 28 (27 `Palm Beach`, 1 source value `Palm beach`) and St. Lucie 14. Structure types remain 106 fishing piers, 16 fishing bridges, 10 fishing jetties and 1 fishing fingers record.

The corrected geometry is structurally valid, but a coordinate audit found three records where GeoJSON geometry coordinates differ from the separate `LonDD`/`LatDD` attributes: FID 709 (C. B. Smith Park - West Pier), FID 714 (John Prince Park, South - Square Lake) and FID 715 (John Prince Park, North - PAvillion 3). Both representations are retained; do not silently overwrite or reconcile them. Two exact geometry-coordinate pairs are shared by two records each: FIDs 85/86 (Channel Five Fishing Pier - East/West) and 168/169 (Ft. Pierce Fishing Jetty Park/Ft. Pierce Jetty Park). These may be co-located source features, not proven duplicates; retain both pending source-level review. No other pairs were within 50 m in this extraction.

DEP outputs also completed: 24 coastal inlet-management points and 644 public beach-access points. The DEP beach-access query is a rectangular South Florida pilot envelope, not a strict four-county filter; it includes adjacent counties. These remain reference layers, not evidence of fishing permission, fish presence, or exact casting positions. FWC records remain research-only, and no data-branch export, production scoring, prediction, species-profile or NOAA/source-configuration change was made.

Next: review the three FWC geometry-vs-coordinate-attribute discrepancies and the two co-located record pairs against the source service; then crosswalk the corrected FWC points with DEP beach-access points and the existing 36 FWC destination candidates. Preserve all original source fields and provenance. Do not promote any access point to production until access and fishing permission are independently verified.


## 2026-12-09 | FWC/DEP spatial crosswalk complete; verification gate remains

The corrected FWC extraction has been cross-checked spatially against the DEP Public Beach Access layer and the existing Monroe FWC destination locators. See `docs/FWC_DEP_COASTAL_ACCESS_CROSSWALK_2026-12-09.md` for thresholds, example pairs, coordinate discrepancies and limitations.

**Next research gate:** resolve FWC FIDs 709, 714 and 715 against the live source; investigate co-located FID pairs 85/86 and 168/169; review Monroe locator mismatches; then verify current access and fishing permission with managing authorities. Do not merge records based on proximity, infer fishing permission from DEP access points, or promote research records into production until independently verified.


## 2026-12-09 | Reproducible FWC/DEP crosswalk added

The spatial crosswalk is now reproducible through `scripts/crosswalk_fwc_dep_coastal_access.py`, its focused test module, and the manual Coastal access source audit workflow. The generated JSON report accompanies FWC and DEP source extracts. Push-triggered Coastal access audit [#48331526090](https://github.com/markeetox/LUPITA/actions/runs/48331526090) passed, including the new crosswalk tests. Because it was a push event, extraction steps were skipped as designed. Manual workflow [#48331788013](https://github.com/markeetox/LUPITA/actions/runs/48331788013) generated artifact 16300550523; its crosswalk JSON was inspected and the automated results reproduced the documented proximity counts, Monroe comparisons, coordinate discrepancies and co-located pairs. The remaining research gate is source-level review of FWC coordinate discrepancies/co-located pairs and current access/permission verification. Proximity alone must never merge or promote records.


## 2026-12-09 | Automated crosswalk artifact verified

The manual Coastal access source audit [#48331788013](https://github.com/markeetox/LUPITA/actions/runs/48331788013) completed successfully and generated artifact `16300550523`. Its JSON crosswalk has been inspected and reproduces the documented FWC/DEP and Monroe locator screening results, including all unresolved coordinate discrepancies and co-located records. The next research gate is now source-level resolution of FWC FIDs 709/714/715 and 85/86, 168/169, plus verification of current access and fishing permission. Keep all data research-only until verified.

## 2026-12-09 | Coastal access verification matrix implementation

Implemented the first structured South Florida coastal access verification matrix. The builder combines the audited FWC structure inventory, FWC regional named-destination candidates, DEP public beach-access references and the generated proximity crosswalk into one research artifact.

The matrix keeps three record classes separate:
- FWC fishing-structure inventory records;
- FWC regional named-destination candidates;
- DEP public beach-access reference points.

Each FWC structure has independent verification states for site identity, managing authority, public access, fishing permission, operating status, restrictions/closures and ecological evidence. All remain unverified by default and production_eligible=false. Nearest-point matches are candidate relationships only. Coordinate discrepancies and co-located FWC records remain flagged and unchanged.

The manual Coastal access source audit now tests the matrix builder on pushes and generates coastal-access-verification-matrix.json on manual dispatch. Next: validate the push-triggered tests, manually dispatch the workflow, inspect matrix counts/flags, then start current-authority access and permission verification for the strongest crosswalk candidates. Do not promote records, infer species-site links or change production scoring.

## 2026-12-09 | Municipal authority review queue started

Created a structured authority-review queue and completed the first three source checks:
- Deerfield Beach International Pier (FWC FID 119 / DEP OBJECTID 2101): current City facility page documents fishing access, hours, fees and dynamic operating details.
- Fisher Family Pier (FWC FID 417 / DEP OBJECTID 1878): current City pages document fishing access, hours, fees and pier rules; parking arrangements changed in November 2026.
- Naples Pier (FWC FID 348 / DEP OBJECTID 579): official historical sources disagree in freshness. A 2018 guide retains a closure notice, while a FY2020 City report says repairs were completed and the pier fully reopened in August 2018; 2021 City code contains pier fishing rules. Current 2026 status remains unknown pending direct confirmation.

See docs/COASTAL_ACCESS_AUTHORITY_REVIEW_2026-12-09.md and data/spatial/research/coastal_fishing/coastal_access_authority_review_queue.json. These reviews establish authority-published access details for named piers, not fish presence, species-site evidence, or exact FWC/DEP same-site identity. Continue current-authority verification; no production promotion.



## 2026-12-09 | Coastal access verification matrix build accepted

**Completed:** Manual workflow run [#48343301463](https://github.com/markeetox/LUPITA/actions/runs/48343301463) successfully generated and uploaded the research-only matrix. Verified counts: 133 FWC structures, 36 named destination candidates, 644 DEP public-access references. All structures and named candidates have `production_eligible=false`; unknown access/permission/operations and unreviewed restrictions/ecology remain explicit. No proximity match was promoted to same-site identity. No production or `data` branch export.

**Next:** Continue prioritized authority review. For each candidate, capture current source, managing authority, public access, explicit fishing permission, operating status, fees/hours, restrictions/closures, source check date and evidence class separately. Resolve FWC coordinate/co-location anomalies only with source-owner evidence. Add site-specific species evidence only when the source supports the exact place and relevant time/method. Retain the matrix as research-only until the full verification and production-contract gates are approved.


## 2026-12-09 | Annie's Dock authority review

Added Annie's Dock (FWC FID 20; DEP OBJECTID 2117; 8.57 m proximity) as authority review order 4. Town Ordinance 003-2025 explicitly permits fishing, but not cast-netting, from Annie's Dock and sets time and guarded-beach restrictions. A Town planning document identifies it as a maintained passive park/open-space area. A secondary report says Ordinance 30-2026 passed first reading on 2026-12-08 and will be revised before second reading; final official text remains unverified. Do not interpret the proposed water-entry rule as a fishing ban.

Next: obtain the official final/second-reading status and current Town site conditions; continue to the next high-proximity candidates only with source-specific authority evidence. Keep all records research-only and production-ineligible.


## 2026-12-09 | Coastal access source feasibility decision

West Palm Beach Water Resources public query diagnostic [#48382051181](https://github.com/markeetox/LUPITA/actions/runs/48382051181) returned ArcGIS REST **499: Token Required**. No count, sample, records or artifact were retrieved. Treat the layer as restricted and discovery-only; do not bypass authentication or build an extractor without City-authorized access and reuse terms.

**Next:** move to the Palm Beach County Parks and Recreation official Fishing page as a textual authority list. Preserve freshwater versus saltwater and shore versus pier/jetty distinctions. Keep named parks separate from exact access geometry and do not infer coordinates, site-specific permission beyond the page's stated scope, or fish presence. No production or data branch export.


## 2026-12-09 | Palm Beach County named fishing candidates

Persisted 47 category-specific entries from the official County Fishing page: 15 freshwater shore, 4 freshwater pier, 19 saltwater shore and 9 saltwater pier/jetty. Repeated park names remain in separate source categories. The County's guarded-swimming-area restriction and page-level license notes are preserved. Dataset: `data/spatial/research/coastal_fishing/pbc_parks_fishing_named_candidates.json`; tests: `tests/test_pbc_parks_fishing_named_candidates.py`.

These records have names/localities only, no geometry, and remain production-ineligible. **Next:** extract Broward County Parks' official Fishing guidance into the same source-preserving structure, keeping environment, access mode and site restrictions distinct.


## 2026-12-09 | Broward County fishing access inventory

Added 28 research-only access entries from Broward County Parks' official Fishing guidance. The inventory preserves distinct access modes and the source's fishery/restriction notes; it does not invent exact shoreline or structure coordinates. All entries remain non-spatial and production-ineligible. Next: discover authoritative GIS geometry and current site-specific access/permission details for Broward and Palm Beach candidates. Do not turn County-level fishery descriptions into site-specific species observations or prediction inputs.


## 2026-12-09 | Coastal access research layers in map

Added a provenance-checked publisher for the complete DEP public beach-access and FWC South Florida fishing-structure GeoJSON layers. The manual coastal audit workflow now has a separate write-scoped job that publishes only these research exports and a manifest to `data/spatial/research/coastal-fishing-access/` on the `data` branch. The web map has separate FWC structure and DEP public-access toggles and detail panels. FWC markers are enabled by default; DEP references are optional. All access evidence remains research-only and explicitly distinct from legal permission and fish presence.

**Next:** manually dispatch the coastal access workflow to publish the layers, confirm the data-branch publish job, and visually verify the map. Then build a separate species-evidence layer from georeferenced observations/surveys with source, date, method, effort and spatial support. Never place a fish marker at a generic access point or treat park-level fishery guidance as a site-specific observation.


## 2026-12-09 | FWC inshore fish survey evidence layer

Prepared a bounded South Florida FWC/FWRI Inshore FIM SRS positive-catch extraction and a manual workflow that publishes its source-preserving GeoJSON and summary to the data branch. The web map now has a separate clustered fish-survey layer filtered by selected species using exact normalized canonical names. The source is positive-catch-only and has no zero-catch denominator; points are inshore survey stations, not beach-access points, recreational catches, or proof of current occupancy. The first live extraction and data-branch publish are pending manual dispatch.

**Next:** run and inspect the FWC fish-observation workflow; review record counts, species/gear/date coverage and unmatched catalog names. Then identify direct surf-zone/beach observation sources. Do not label the FIM points as beach sightings or infer absence from missing records.


**Code validation complete:** Python tests #791 passed (519 passed, 115 warnings); map JavaScript syntax check passed; coastal access audit #50 passed focused publisher tests. **Operational step pending:** manually dispatch the coastal access source audit and the FWC fish-observation map workflow so the validated source layers are generated and published to the data branch.

## 2026-12-09 | South Florida five-species research cohort

The South Florida comparison cohort now contains Bonefish, Permit, Common Snook, Atlantic Tarpon and Yellowtail Snapper. See `docs/SOUTH_FLORIDA_FIVE_SPECIES_EVIDENCE_COMPARISON_2026-12-09.md`.

The existing 15-site set remains a shared baseline (8 inlet, 4 cut, 3 flat), not a universal habitat sample. Next research priorities:
1. Inspect the 2016–2021 Everglades Snook/Tarpon acoustic telemetry dataset and metadata, including spatial/temporal support, environmental covariates, detections and effort/denominator semantics.
2. Inspect SEDAR 64 juvenile Yellowtail Snapper Florida Bay/Keys survey tables and SEFCRI/NCRMP adult reef survey records; keep life stages separate.
3. Continue Bonefish/Permit evidence work with separate flats-foraging, nursery, reef occupancy, spawning aggregation and connectivity records.
4. Build claim-level evidence records and compare each claim to actual available LUPITA source coverage before proposing model changes.

No species profile or production model changes are approved by this research milestone. Do not change factors, ranges, weights, gates, scoring, site eligibility or predictions until evidence review and explicit approval.
## Next source validation: NOAA 2014 Yellowtail audit

The research-only downloader/validator is implemented in `scripts/audit_sefcri_yellowtail_2014.py`, with focused tests and manual workflow [South Florida Yellowtail SEFCRI data audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). Focused tests passed in [run #48395307525](https://github.com/markeetox/LUPITA/actions/runs/48395307525); its live source step was skipped because push events run tests only. Full Python suite [#48395307370](https://github.com/markeetox/LUPITA/actions/runs/48395307370) was still in progress at the time of this entry.

After full CI is green, manually dispatch the workflow and inspect the artifact. Verify actual CSV row count, code dictionary mapping, sample-unit coverage, positive/explicit-zero/unknown/no-target-row counts, and source checksum. Do not treat explicit zero as biological absence until source design/effort and zero-row generation are confirmed. No data branch export, profile edit, or model change is authorized by this research step.


## Validation checkpoint: Yellowtail audit ready for manual acquisition

Focused tests passed and full Python suite [#48395307370](https://github.com/markeetox/LUPITA/actions/runs/48395307370) completed with **525 passed, 0 failures, 115 warnings**. The source acquisition step is intentionally manual-only and has not run yet. Next action: manually dispatch [South Florida Yellowtail SEFCRI data audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml), inspect the uploaded artifact and validate actual zero/non-detection semantics before any spatial comparison.


## Yellowtail audit: next diagnostic run

The first manual run [#48397428622](https://github.com/markeetox/LUPITA/actions/runs/48397428622) downloaded both NOAA files but failed at species dictionary parsing. No artifact or extracted observations were produced. The adapter now detects common CSV delimiters and reports actual headers; the workflow retains source files and a download manifest on failure. Focused validation [#48398613657](https://github.com/markeetox/LUPITA/actions/runs/48398613657) passed 7/7 tests. Full Python CI [#48398539998](https://github.com/markeetox/LUPITA/actions/runs/48398539998) was still in progress at this checkpoint.

After full CI passes, manually rerun [South Florida Yellowtail SEFCRI data audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). Inspect the retained source artifact if parsing still fails. Do not interpret zero/no-record states or publish data until source encoding and sampling denominator are verified.


## Validation checkpoint: Yellowtail adapter ready for next live run

The corrected NOAA dictionary adapter passed 7/7 focused tests in [#48398633513](https://github.com/markeetox/LUPITA/actions/runs/48398633513). Full Python CI [#48398633320](https://github.com/markeetox/LUPITA/actions/runs/48398633320) passed 526 tests, 0 failures, 115 warnings. Push events skip the manual NOAA download. The manual workflow now preserves downloaded source files and a manifest on failure. Next: manually dispatch the [Yellowtail SEFCRI audit workflow](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml), then inspect either the completed audit or diagnostic artifact.

## Yellowtail NOAA crosswalk: acquisition retry gate

Run [#48446802769](https://github.com/markeetox/LUPITA/actions/runs/48446802769): 17 focused tests and the existing Yellowtail audit passed; NOAA crosswalk source acquisition failed with a remote connection close. The uploaded artifact contains no crosswalk files. Added bounded retries/backoff and a test for the request policy. Next: validate via push CI, then manually rerun the [South Florida Yellowtail audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml). Do not interpret site joins until source files and diagnostic JSON are present. No model changes or data export.


## Yellowtail crosswalk: schema validation fix

Run [#48571458936](https://github.com/markeetox/LUPITA/actions/runs/48571458936) passed 18 focused tests and completed the Yellowtail audit, but crosswalk diagnostics stopped at a case-folded header validation mismatch. Fixed the required field-name casing and added a regression test for the uppercase sample-status CSV headers. Commits: [1963ae4](https://github.com/markeetox/LUPITA/commit/1963ae401d1628405a1ca910076f9e642f79fd80) and [711e1af](https://github.com/markeetox/LUPITA/commit/711e1afe4f840f73c59b09eb8b06d949480bf9ec). Push-triggered validation is next; only after it passes should the workflow be manually rerun. No crosswalk interpretation, model change, or data export yet.


## 2026-12-10 | NOAA SEFCRI workflow resilience

The Yellowtail SEFCRI manual workflow now has a separate NOAA crosswalk-source acquisition stage that runs before the primary species CSV audit. Its boatlog-only mode can preserve boatlog version comparisons, sampling-point inventory and source hashes independently of the analysis-ready species CSV. The full candidate crosswalk remains gated on the primary audit's sample-status output. This separates recoverable research work from the source dependency without relaxing evidence requirements.

Next: validate the new mode in push CI, manually run the workflow, and inspect the source artifact. If the primary CSV remains unavailable, continue with boatlog-version and metadata reconciliation only; do not infer fish presence, H/U suffix meaning, or PSU equivalence from that work.


**Code validation complete:** the focused audit workflow [#48598620671](https://github.com/markeetox/LUPITA/actions/runs/48598620671) passed 27 tests, and full Python CI [#48598382303](https://github.com/markeetox/LUPITA/actions/runs/48598382303) passed 546 tests (115 warnings). Manual NOAA acquisition remains pending; push runs skip network acquisition by design.


## 2026-12-10 | NOAA acquisition resilience follow-up

The first decoupled manual acquisition run [#48622781296](https://github.com/markeetox/LUPITA/actions/runs/48622781296) passed its focused tests but was cancelled at the workflow's 25-minute job timeout. It produced no artifact because source diagnostics were written only after the entire sequential acquisition loop.

The acquisition now checkpoints atomically before network access and after each source attempt, records pending/downloaded/reused/failed states and progress counts, and uses a bounded retry/timeout policy for this standalone stage. The existing retry defaults used by the full crosswalk are preserved. The manual workflow timeout is now 40 minutes. This improves partial-result preservation without weakening any scientific guardrails.

Next: confirm CI, then rerun manually and inspect which NOAA sources can be retrieved. No production data or exports are authorized by this milestone.


**Validation update:** the first checkpoint implementation produced invalid JSON because of an escaped-newline typo; push CI exposed it and it was corrected. Focused audit workflow [#48671246798](https://github.com/markeetox/LUPITA/actions/runs/48671246798) passed. Full Python CI [#48671246723](https://github.com/markeetox/LUPITA/actions/runs/48671246723) is pending completion.

## NOAA source availability and cache recovery (2026-12-11)
- Manual audit run [#48683535016](https://github.com/markeetox/LUPITA/actions/runs/48683535016) passed its 29 focused tests, but all six live NOAA crosswalk-source requests failed (five read timeouts and one HTTP 503); the primary analysis-ready CSV returned HTTP 502.
- The checkpoint artifact was preserved and confirms 0/6 fresh crosswalk-source downloads. This is an upstream NCEI availability failure, not a test failure or evidence about fish distribution.
- Recovered the prior successful audit artifact from run #48575334204. It contains the 28.4 MB analysis-ready CSV, species dictionary, final boatlog, sampling-point inventory, journal, and both dictionaries, with recorded SHA-256 hashes. It does not contain the intermediate boatlog.
- Added a workflow input to restore that prior artifact as a local source cache. The species audit now reuses existing files, and the crosswalk audit can complete without the optional intermediate-version comparison file while recording its absence. No source data was committed to the repository.
- Validation push run [#48686557623](https://github.com/markeetox/LUPITA/actions/runs/48686557623) passed 30 focused tests. The full Python CI check is still to be confirmed separately.
- Next: manually dispatch the audit using the default source artifact run ID `48575334204`. Inspect the resulting artifact and confirm cached hashes, the primary audit, and candidate crosswalk. The intermediate/final boatlog comparison remains pending until that source is available. No production eligibility or `data` export is authorized.

## 2026-12-11 | Yellowtail SEFCRI identifier reconciliation gate

The recovered Yellowtail artifact is reproducible and its candidate key test still matches 605/605 SSU rows, but identifier semantics are not fully established. NOAA metadata confirms the PSU/SSU/station roles and the diver meaning of `REPLICATE_CD`. The final boatlog's six-character `fieldid` structure is consistent across all 1,213 rows, despite NOAA's five-character description. The 2014 PSU metadata type (Numeric) conflicts with the alphanumeric H/U values; a later 2018 SEFCRI metadata record describes PSU as Character but does not decode H/U.

The 308 final-boatlog site IDs match the 308 sites reported sampled in 2014. Three site IDs (3291, 3313, 3900) are absent from the analysis-ready file's 305 numeric stems. The 2014 InPort child list does not separately catalog the SEFCRI raw fish sample/species/substrate tables, but its journal explicitly documents a RAW_Data/SEFCRI/ directory inside the full version 3.3 archive. The raw files may be present even though they are not separate child records. A manual-only archive inventory workflow now exists to inspect the complete package. Its push-triggered focused suite passed 4 tests and full Python CI passed 553 tests; the manual archive download remains pending.

**Next gate:** seek an authoritative NOAA/provider definition or crosswalk for H/U, the three omitted site IDs, and the fieldid length discrepancy. Keep literal PSU identifiers intact, keep zero-only SSUs unvalidated, and do not promote this source to production or the `data` branch. Full details: [Yellowtail SEFCRI reconciliation note](YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md).

### Next evidence gate: inspect the full 2014 archive before contacting NOAA

The accession journal confirms a raw SEFCRI directory inside the complete 0156445 version 3.3 archive. Dispatch [NOAA SEFCRI 2014 raw archive inventory](https://github.com/markeetox/LUPITA/actions/workflows/noaa-sefcri-2014-raw-archive.yml) manually. Inspect the archive inventory and extracted raw sample/species/substrate/boatlog files, then test whether raw sample IDs or verification records explain H/U and the three unmatched site IDs. The script hashes all sources and extracts only relevant raw/dictionary files. It does not change production data, analysis-ready source files, scoring, or data exports.

The 2016 fish accession's raw and verify_4_psu files are a secondary process-reference lead, not a substitute for 2014 evidence. NOAA metadata recommends contacting the 2016 submitter before using those raw files. The 2014 accession names Jeremiah Blondeau as data steward. If the 2014 archive lacks the needed raw/verification material, request an authoritative crosswalk and clarification from the data steward.


## 2026-12-13 | NOAA archive route identified

Manual archive run [#49027803548](https://github.com/markeetox/LUPITA/actions/runs/49027803548) passed all 6 focused tests but again received HTTP 200 HTML from the accession-management endpoint. The uploaded diagnostic artifact (ID 16640096006) contains the actual OAS page links. Its page title is `prd OAS: Download accessions`, and it explicitly links to the versioned archive `/archive/archive-management-system/OAS/bin/prd/jquery/download/156445.3.3.tar.gz` and individual-file directory `/data/oceans/archive/arc0101/0156445/`. These URLs were extracted from the returned NOAA HTML; the direct TAR response has not yet been validated.

Updated the archive audit's default URL to the exact versioned TAR link published on that page and added a regression test for the default route. Next: validate focused tests and full Python CI, then manually dispatch the archive workflow. If the TAR is valid, inventory/extract only the bounded SEFCRI raw and dictionary files. If it is not, retain response diagnostics and inspect the individual-file directory route. No archive data, production data, scoring, or `data` export has been changed.


## 2026-12-13 | SEFCRI archive inspection complete; provider clarification next

The full NOAA 0156445 version 3.3 archive was successfully downloaded and inventoried in [run #49126022719](https://github.com/markeetox/LUPITA/actions/runs/49126022719); all 7 focused tests passed. The complete 63-member inventory shows the SEFCRI raw directory has boatlog workbooks/corrected CSVs, but no separate raw sample/species/substrate or verification tables. The analysis-ready species CSV and dictionaries are present. Raw fish tables for DRTO and Florida Keys are separate survey areas and must not be used as SEFCRI substitutes.

The corrected 100 m boatlog workbook and CSV match on all 1,213 unique six-character `fieldid` records. This does not define H/U or explain the unmatched site IDs.

**Next evidence gate:** request from the 2014 NOAA data steward (1) raw SEFCRI sample/species/substrate tables and any verification/crosswalk files, (2) authoritative meaning of H/U in `PRIMARY_SAMPLE_UNIT`, (3) disposition of site IDs 3291, 3313 and 3900, and (4) clarification of the five-character `fieldid` dictionary description versus the six-character source values. Until then, retain literal identifiers, do not validate zero-only SSUs as absence, and do not promote the candidate join or publish to `data`.

See [SEFCRI 2014 archive inventory review](SEFCRI_2014_RAW_ARCHIVE_INVENTORY_2026-12-13.md) for source hashes and exact findings.


## 2026-12-13 | Requested map-first frontend layout implemented; visual verification pending

After the user reported that the live site still showed a black map and the requested compact area/detail experience was absent, source inspection confirmed the detail sheet remained full-width and habitat polygon fill opacity was only 0.01. Updated `web/index.html` in commits [550df16](https://github.com/markeetox/LUPITA/commit/550df16bdfda811e408317a7af14de933d8ccb31) and [1884eca](https://github.com/markeetox/LUPITA/commit/1884eca0ead228ef2ceede662630a8df24b5261c). The changes add a light map canvas and a 12-second Positron-to-OSM fallback, constrain and compact the top controls, use a right-side desktop detail drawer and smaller mobile bottom drawer, make habitat polygons visible with translucent fill and dashed species-colored outlines, and label the selected place as an area in the fish preview. No model/scoring/species/source/export behavior changed. **The new visual implementation is not yet verified on the live deployment**: prior smoke run #49158059161 predates these commits. The user must manually trigger the live smoke test after deployment; inspect screenshots for visual acceptance. See [frontend implementation report](FRONTEND_MAP_FIRST_LAYOUT_IMPLEMENTATION_2026-12-13.md).
