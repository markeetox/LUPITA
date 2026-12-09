# South Florida coastal access source discovery - 2026-12-09

## Purpose and decision

This source-discovery milestone follows validation of the 801-record coastal bulk inventory. It identifies additional authoritative county and municipal sources for future research ingestion. It does not add features to the bulk inventory, approve fishing locations, or change production behavior.

The source-selection rule remains: ingest original records without assuming they are accurate, preserve publisher IDs, attributes and geometry, keep source roles separate, and never infer fishing permission or fish presence from proximity.

## Sources reviewed

### 1. Miami-Dade County ParkFinder - Parks layer

- Publisher: Miami-Dade County.
- REST layer: https://gisweb.miamidade.gov/ArcGIS/rest/services/ParkFinder/MapServer/0
- Open Data Hub: https://opendata.miamidade.gov/
- Geometry: Point; ArcGIS metadata may report legacy WKID 102658 with current `latestWkid` 2236. The audit accepts this documented identifier pair and requests native output using WKID 2236; original spatial-reference metadata is preserved.
- Query formats: JSON, GeoJSON and PBF; pagination supported; max record count 1,000.
- Relevant fields: OBJECTID, ID, NAME, ADDRESS, CITY, ZIPCODE, PHONE, CONTACT, CLASS, TYPE, MNGTAGCY, LAT, LON, POINT_X, POINT_Y, FISHING and other amenity attributes.
- FISHING is coded Yes/No. This is a candidate-discovery attribute, not legal permission or proof of current access.
- Miami-Dade's GIS data service says most publicly available production data can be downloaded free from the County Open Data Hub and that layer maintenance is performed by the responsible department.
- Layer-specific update cadence, last-modified timestamp, feature count, query result and reuse terms have not yet been verified.
- Decision: **audited, no positive yield in this layer snapshot**. The live unfiltered query returned 762 records, all coded `FISHING=No`. Retain the diagnostic as research evidence only; do not treat this as evidence that Miami-Dade has no fishable parks or access.

### 2. City of West Palm Beach - Water Resources layer

- Publisher: City of West Palm Beach.
- FeatureServer: https://wpbgisportal.wpb.org/server/rest/services/Watershed/Water_Resources/FeatureServer/0
- Geometry: Point; source spatial reference WKID 2881 (Florida State Plane East, feet).
- Source metadata purpose: displays City parks with fishing access or boat launches.
- Categories include Fishing Site, Boat Launch and Marina; these must remain separate.
- Metadata says the layer is intended as a reference for the Water Resource Locator web map and is **not on an update workflow**.
- Schema fields confirmed in indexed metadata include OBJECTID, siteid, name, fulladdr, locdesc and type. Full schema and records have not yet been retrieved.
- The research browser was redirected to a login page on direct open, so public query access is not yet established.
- Decision: **high-value, conditional candidate**. Indexed ArcGIS metadata documents a query-capable point layer, WKID 2881, max record count 2,000, and a `Fishing Allowed` field alongside distinct `type` categories. The metadata describes park locations with fishing access or boat launches, but says the layer is not on an update workflow. A direct tool open redirected to login, so runner-based public query access remains unconfirmed. A read-only diagnostic has now been added to the Coastal access source audit to test metadata, count and a five-record attribute sample. No full extraction is included.

### 3. Palm Beach County Parks and Recreation - Fishing page

- Official page: https://discover.pbc.gov/parks/Amenities/Fishing.aspx
- This is a textual authority list, not a GIS dataset.
- It distinguishes freshwater shore, freshwater pier, saltwater shore, and saltwater pier/jetty locations.
- It explicitly says saltwater shore fishing is permitted outside designated guarded swimming areas.
- Named saltwater pier/jetty entries include DuBois Park, Jim Barry Light Harbor Park, Juno Beach Park, Jupiter Beach Park, Ocean Inlet Park, Peanut Island Park, Phil Foster Memorial Park, South Inlet Park and Waterway Park.
- Decision: **high-value authority cross-check and named-candidate source**, not a spatial adapter. Use it to validate or enrich candidate records, retaining environment and access mode separately.

### 4. Broward County Parks and Recreation - Things to Do / Fishing

- Official page: https://www.broward.org/Parks/ThingsToDo
- The Fishing section is marked updated August 12, 2026.
- It names county park fishing locations and describes shore, dock, pier, boat and restricted-area conditions.
- Examples include Anne Kolb Nature Center, Brian Piccolo Park, C.B. Smith Park, Hollywood North Beach Park, Markham Park, West Lake Park and others.
- The page contains narrative site guidance rather than a structured GIS feature layer.
- Broward County GeoHub: https://geohub-bcgis.opendata.arcgis.com/
- The GeoHub is the official GIS discovery portal, but a fishing-specific spatial layer has not yet been verified.
- Decision: **high-value authority and named-candidate source**; next search the GeoHub and municipal portals for spatial layers. Do not geocode narrative locations and treat them as exact access points.

### 5. Broward County GIS - QAlert ParkAllMerged layer (lower priority)

- Service: https://services.arcgis.com/JMAJrTsHNLrSsWf5/arcgis/rest/services/QAlert_ParkAllMerged/FeatureServer
- Description: merged County, City and State parks in Broward County.
- Effective date: August 3, 2021; update cycle: as needed.
- This is a general park inventory, not a fishing-access inventory. No fishing-specific attribute has been confirmed.
- Decision: **context-only candidate** for later cross-checking, not an initial fishing-access source.

## Comparative assessment

| Source | Spatial records? | Fishing-specific? | Freshness evidence | Priority |
|---|---|---|---|---|
| Miami-Dade ParkFinder | Yes, point layer | Fishing amenity field | Layer cadence unknown; County says responsible departments maintain layers | High |
| West Palm Beach Water Resources | Yes, point layer | Yes, purpose/category | Explicitly no update workflow | High, conditional |
| Palm Beach County Fishing page | No, named list | Yes | Live page; individual conditions still need checking | High authority reference |
| Broward County Fishing page | No, named/narrative list | Yes | Section updated Aug 12, 2026 | High authority reference |
| Broward QAlert ParkAllMerged | Yes, park layer | No confirmed fishing field | Effective 2021, as-needed updates | Low/context only |

## Miami-Dade ParkFinder audit implementation

Added `scripts/audit_miami_dade_parkfinder.py` and `tests/test_miami_dade_parkfinder.py`, integrated into `.github/workflows/coastal-inlet-audit.yml`.

The audit performs a bounded `FISHING = 'Yes'` query in two representations:
- Native ArcGIS JSON at source WKID 102658, preserving the complete native source feature attributes and x/y geometry.
- GeoJSON transformed by the ArcGIS service to EPSG:4326.

It requires both queries to return identical unique OBJECTID sets, validates native and WGS84 point geometry, records layer metadata and query parameters, and writes SHA-256 hashes for both output files. It refuses partial pagination and keeps every output research-only. The two representations are not reconciled by overwriting source coordinates.

Focused tests cover native geometry, source fishing attribute, WGS84 bounds and source identity. The push-triggered workflow [#33](https://github.com/markeetox/LUPITA/actions/runs/48362417718) passed all focused steps, including the six Miami-Dade tests. First manual extraction run [#48362805608](https://github.com/markeetox/LUPITA/actions/runs/48362805608) reached the live layer but failed schema validation because the validator expected `MUNICIPALCOUNTY` while the source field is `MunicipalCounty`. No records were extracted and no artifact was produced. Corrected the validator to use the source's exact field casing in commit `f645008670e414e43e590aca4d0469725c14b1bb`. Coastal source audit push run [#35](https://github.com/markeetox/LUPITA/actions/runs/48363922919) then passed all focused test steps, including the Miami-Dade tests. The actual extraction step was skipped on push by design. The full manual source query must now be rerun to verify the live extraction.

## Next execution sequence

1. **Completed:** the ParkFinder diagnostic found 762 records, all `FISHING=No`, with complete pagination and unique IDs. This layer yields no fishing-positive candidates; it does not prove there are no fishable parks. Workflow [#48376020066](https://github.com/markeetox/LUPITA/actions/runs/48376020066).
2. **In progress:** test West Palm Beach public query access from GitHub Actions. The new diagnostic checks metadata, total count and a small attribute-only sample; it does not ingest a full dataset. If access is denied or terms cannot be established, retain the source as documented but do not build an adapter.
3. Convert the official PBC and Broward fishing pages into source-preserving named-candidate lists, keeping freshwater/saltwater and shore/pier/dock/boat categories distinct. These lists are authority references, not spatial records.
4. Search Broward municipal GIS portals and Miami-Dade municipal GIS sources for fishing-specific pier, shoreline and park layers.
5. Compare new candidates with the existing FWC/DEP inventory using proximity-only candidate links. Never auto-merge.
6. Extend tests so missing permission, restrictions, current status or ecological evidence keeps records production-ineligible.

## Non-negotiable boundaries

- No invented coordinates or geocoded casting positions.
- No source records merged by name or proximity alone.
- No blank values interpreted as No.
- Public park access, fishing permission, operating status, restrictions and ecological evidence remain independent.
- No production source configuration, model scoring, predictions, API behavior or data branch export changes in this milestone.

## References

- Miami-Dade ParkFinder layer: https://gisweb.miamidade.gov/ArcGIS/rest/services/ParkFinder/MapServer/0
- Miami-Dade GIS data service: https://www.miamidade.gov/global/service.page?Mduid_service=ser1468850841882434
- Miami-Dade Open Data Hub: https://opendata.miamidade.gov/
- West Palm Beach Water Resources FeatureServer: https://wpbgisportal.wpb.org/server/rest/services/Watershed/Water_Resources/FeatureServer
- Palm Beach County Fishing: https://discover.pbc.gov/parks/Amenities/Fishing.aspx
- Palm Beach County GIS catalog: https://maps.co.palm-beach.fl.us/EGISdata_catalog/
- Broward County Parks Fishing: https://www.broward.org/Parks/ThingsToDo
- Broward County GeoHub: https://geohub-bcgis.opendata.arcgis.com/
- Broward County GIS: https://www.broward.org/Planning/Pages/GIS.aspx/GISData.htm
- Broward QAlert ParkAllMerged: https://services.arcgis.com/JMAJrTsHNLrSsWf5/arcgis/rest/services/QAlert_ParkAllMerged/FeatureServer

## Miami-Dade ParkFinder extraction attempts

- Manual run [#48366684578](https://github.com/markeetox/LUPITA/actions/runs/48366684578) passed all focused tests (including six ParkFinder tests) and reached live source metadata, then failed before feature extraction because the service reported `latestWkid=2236` while the script only accepted 102658. No records or artifact were produced.
- Corrected the validator to accept the equivalent ArcGIS identifiers 102658 and 2236, use 2236 as the canonical native query WKID, and reject unrelated coordinate systems. Added three tests for the alias pair, current identifier, and unsupported identifier.
- Code commits: `b43e1cea508f06ac64bdf44f275fd8bfb75e06ec` (audit) and `18bb8ce210129eb1343bda9bb06d70c8a5cf5ec3` (tests). A fresh manual query is still required; no source records have yet been extracted.


## Miami-Dade ParkFinder live query result - 2026-12-09

Manual Coastal access source audit [#48371315428](https://github.com/markeetox/LUPITA/actions/runs/48371315428) completed successfully. All 21 substantive audit/extraction steps passed, including the ParkFinder live query, FWC service discovery and extraction, DEP inlet/beach-access extraction, crosswalk, verification matrix and bulk inventory build. Artifact `coastal-access-research` ID `16316682754`, SHA-256 `0ea2cff6ac6ef468a44ef9f2cf2ac33b584904ce7d56f3ef594f072b93b7914c`.

The ParkFinder audit returned **zero features** for `FISHING = 'Yes'`. Native and WGS84 outputs both contain zero features and their empty OBJECTID sets match. This is a successful, complete query response, not evidence that Miami-Dade has no fishable parks. The layer schema documents FISHING as a Yes/No coded field, but the run did not retrieve an unfiltered distribution or independently establish whether any records are coded Yes. Keep this source unresolved and do not interpret zero as absence. Next diagnostic: query the complete layer with only the FISHING field (distinct values/statistics if supported), plus total feature count, before deciding whether the attribute is populated or the filter is unsuitable.

FWC returned 133 South Florida fishing-structure records (106 piers, 16 bridges, 10 jetties, 1 fishing-fingers feature). DEP returned 644 public beach-access references and 24 inlet-management references. The research-only bulk inventory was rebuilt. All outputs remain research-only; no production inputs, model behavior, or `data` branch exports changed.


## Miami-Dade ParkFinder unfiltered attribute diagnostic implementation

Added a read-only diagnostic to `scripts/audit_miami_dade_parkfinder.py` and regression tests to `tests/test_miami_dade_parkfinder.py`.

The diagnostic:
- Calls the layer query endpoint with `where=1=1` and `returnCountOnly=true` to establish the total feature count.
- Pages through every record requesting only `OBJECTID,FISHING`, with deterministic OBJECTID ordering and no geometry.
- Rejects missing/duplicate OBJECTIDs, pagination beyond the configured page ceiling, and any mismatch between the count endpoint and extracted records.
- Reports exact raw value counts, with null and blank kept distinct, plus normalized Yes/No/unknown/other totals.
- Preserves the FISHING coded-value domain from layer metadata.
- Writes a separate source-attributed diagnostic JSON artifact; the original bounded native/WGS84 `FISHING='Yes'` extraction remains unchanged.

Commits:
- Diagnostic implementation: `c5b8372fdccbba147fc692f22f0140c417a1c559`
- Focused tests: `46c57278e43f4cf02a1d64712ab288bb508ba373`
- Newline correction: `268ddf2eab480bb60f9c738e3ee911a8af1956d6`

Push validation passed: Coastal access source audit [#42](https://github.com/markeetox/LUPITA/actions/runs/48374740231) passed all focused audit tests, and Python tests [#774](https://github.com/markeetox/LUPITA/actions/runs/48374740051) passed **495 tests, 0 failures**. The actual source query is intentionally skipped on push. No live distribution has been retrieved yet, and no production or `data` branch behavior has changed.


## Miami-Dade ParkFinder unfiltered diagnostic result — 2026-12-09

Manual workflow [#48376020066](https://github.com/markeetox/LUPITA/actions/runs/48376020066) completed successfully. Artifact ID `16322500554`; ZIP SHA-256 `fa369d0be06d98d1c859223fa55ceaf979a0971de5472590656f507109764db0`.

The unfiltered query returned **762** features. All 762 records were extracted across two pages with 762 unique OBJECTIDs; extracted count exactly matched the count-only endpoint. The source-coded `FISHING` domain is Yes/No. Raw values: `No=762`; no Yes, null, blank or unexpected values. Normalized counts: Yes 0, No 762, unknown 0, other 0.

Conclusion: the Miami-Dade ParkFinder `FISHING` attribute yields no fishing-positive candidate records in the audited layer snapshot. This is not evidence that Miami-Dade has no fishable parks or access locations; it is a limitation of this particular source field/layer. Retain the audit result as source research, do not reinterpret No as absence of fishing opportunity, and do not add any records to production from this layer.

The separate unfiltered diagnostic artifact is `miami_dade_parkfinder_fishing_attribute_distribution.json`. The bounded `FISHING='Yes'` native/WGS84 extraction remains empty, correctly. No production inputs, model behavior, or `data` branch exports changed.

Next source: assess West Palm Beach Water Resources FeatureServer layer 0. First establish public query accessibility and metadata/schema; do not ingest or normalize records until access and semantics are verified.


## West Palm Beach Water Resources diagnostic implementation

Added `scripts/audit_wpb_water_resources.py` and `tests/test_wpb_water_resources.py`, integrated into the manual Coastal access source audit workflow.

The diagnostic is deliberately limited to:
- retrieving layer metadata and verifying point geometry, source WKID 2881 and required fields;
- querying the total feature count;
- retrieving at most five attribute-only sample records with stable OBJECTID ordering;
- preserving the source field schema and renderer's facility categories;
- failing closed on missing fields, unexpected spatial reference, invalid counts, duplicate sample IDs or incomplete sample results.

It does not perform full extraction, save geometry, normalize records, merge with any source, or export to production/`data`. Indexed official ArcGIS metadata describes facility categories Fishing Site, Boat Launch and Marina, a `Fishing Allowed` attribute, max record count 2,000, and no update workflow. Public query access remains unconfirmed until the manual GitHub Actions run completes.

Code commits:
- Diagnostic: `a709c4fc699b89cbc3a60635fc072a330ebeb0a3`
- Tests: `5bab9c01da8d1b2e442d6989c059e6cd372587b4`
- Workflow integration: `8c9431f5e9ca04e52c5f833a0488fdd43371649f`
- Artifact newline fix: `e25814189516c816af6306e670e1078082032a1b`

Official indexed layer metadata: https://wpbgisportal.wpb.org/server/rest/services/Watershed/Water_Resources/FeatureServer/0


## West Palm Beach Water Resources live query result — 2026-12-09

Manual Coastal access source audit [#48382051181](https://github.com/markeetox/LUPITA/actions/runs/48382051181) reached the live City of West Palm Beach ArcGIS endpoint after all focused tests passed. The source returned ArcGIS REST error **499: Token Required** on the layer metadata/query request. The diagnostic stopped before retrieving the total count or sample records. No West Palm Beach records, geometry or artifact were produced.

The failure is an access restriction at the source endpoint, not a test failure or evidence of an empty layer. Indexed official metadata remains useful as discovery context, but the layer is not publicly queryable from the GitHub Actions runner without an authorized token. Do not attempt to bypass authentication, scrape the viewer, or assume permission to redistribute the records. Keep this source documented as **restricted / no public extraction**; no adapter or full extraction should be built unless the City provides authorized access and reuse terms.

The manual run's preceding Miami-Dade audit completed successfully and again returned zero FISHING='Yes' candidates. The unfiltered 762-record audit remains the relevant interpretation: all 762 ParkFinder records were coded FISHING=No. Focused test steps passed, including 15 DEP inlet tests, 14 DEP beach-access tests, 7 FWC service-discovery tests, 11 Miami-Dade tests and 3 West Palm Beach diagnostic tests. The live WPB step failed on the token requirement; downstream FWC/DEP extraction and artifact-upload steps were skipped, so this run produced no artifact.

**Decision:** close the public-access feasibility check for West Palm Beach as restricted. Proceed to Palm Beach County Parks and Recreation's official Fishing page as a textual authority source. Preserve freshwater/saltwater and shore/pier/jetty distinctions; do not invent coordinates or treat named parks as exact fishing points. No production inputs, model behavior, spatial source records or data branch exports changed.


## Palm Beach County Parks and Recreation fishing page extraction — 2026-12-09

Reviewed the official [Fishing (Freshwater and Saltwater)](https://discover.pbc.gov/parks/Amenities/Fishing.aspx) page. It separates named entries into four categories: 15 freshwater shore, 4 freshwater pier, 19 saltwater shore and 9 saltwater pier/jetty entries (47 category-specific entries total). Repeated parks are retained separately where the County lists them under multiple access modes.

Created `data/spatial/research/coastal_fishing/pbc_parks_fishing_named_candidates.json` with the source page URL, source check date, exact category heading, park name, locality text, environment, access mode and applicable page-level notes. The page identifies Caloosa Park and Okeeheelee Park as FWC Urban Fishing Program locations and describes their fish/stocking context. It states saltwater shore fishing is permitted outside designated guarded swimming areas and notes that Juno Beach Park admission includes a fishing license while fishing from its pier.

The source page provides names and localities, not coordinates or geometry. The 47 entries therefore have null geometry, unknown exact access points and `production_eligible=false`. No geocoding, source merging, species-site inference or production export was performed. Added `tests/test_pbc_parks_fishing_named_candidates.py` to validate category counts, stable unique entry IDs, preservation of repeated park/category memberships, explicit guarded-swimming-area language, and research-only/non-spatial status.

Next: inspect the individual County park pages for current access details only where needed, then build the Broward County official fishing-page named-candidate list using the same source-preserving structure. Keep freshwater and saltwater, shore/pier/dock/boat access, and site restrictions separate.


## Broward County Parks fishing guidance extraction — 2026-12-09

Reviewed the official [Broward County Parks Fishing section](https://www.broward.org/Parks/ThingsToDo), marked updated August 12, 2026. Created `data/spatial/research/coastal_fishing/broward_county_parks_fishing_named_candidates.json` with 28 source-specific access entries across named parks and fishing areas. Entries preserve distinct shore/shoreline, pier, dock, boat, bridge, boardwalk/pier, levee, canal, lake-bank and rental-boat descriptions rather than collapsing each park to one generic point.

The County source identifies fishery context at selected sites, including bream, bass and catfish at Plantation Heritage; bass, bream, catfish, spotted tilapia and peacock bass at C.B. Smith; peacock bass at Tradewinds; and snook, sheepshead, black drum and mangrove snapper at West Lake. These are County page descriptions, not dated catch observations or georeferenced species-presence records. The dataset also preserves source restrictions, including shore-only access at Plantation Heritage, the Ski Rixen USA lake exclusion at Quiet Waters, no boats at Brian Piccolo, one-pole guidance at Plantation Heritage, and electric/self-propelled-only boats at West Lake.

The source page does not provide exact fishing-access coordinates or geometries. Environments are explicitly marked unspecified where the source does not establish freshwater/saltwater classification. All 28 entries have null geometry, unknown exact access points and `production_eligible=false`. Added `tests/test_broward_county_parks_fishing_named_candidates.py` for record counts, unique IDs, access-mode separation, source restrictions, species-context preservation, and research-only/non-spatial status. No geocoding, production input, prediction behavior or `data` branch export was created.

Next: investigate authoritative GIS sources and managing-authority pages to locate exact shoreline segments, piers, bridges and docks for Broward and Palm Beach candidates. Keep access records separate from fish species/presence evidence; only create site-specific species links when the source supports that exact location and evidence type.


## Coastal access map-layer publication and UI integration — 2026-12-09

Added `scripts/publish_coastal_access_map_layers.py` and `tests/test_publish_coastal_access_map_layers.py`. The publisher validates the DEP and FWC source GeoJSON feature collections against their completed source summaries, checks Point geometry and WGS84 bounds, verifies unique source IDs and source-coordinate agreement, and copies the complete source-preserving collections without coordinate edits or record merges. It writes a manifest with source URLs, feature counts, county counts, SHA-256 hashes and interpretation limits.

Updated `.github/workflows/coastal-inlet-audit.yml`: manual dispatch now prepares the map-layer export and, after successful audit/artifact creation, publishes only three research map files to `data/spatial/research/coastal-fishing-access/` on the `data` branch. The publish job alone receives `contents: write`; the audit job remains read-only. The data-branch export contains the 644 DEP public coastal-access references, 133 FWC fishing-structure records and a manifest. Original source attributes and identifiers are retained.

Updated `web/index.html` with separate toggles and clickable detail panels for FWC-listed fishing structures and DEP public coastal-access references. FWC structures are shown by default; the broader DEP public-access reference layer is opt-in to avoid visual clutter. Detail panels preserve blank source values as “Not reported” and explicitly state that public access is not fishing permission, FWC source status is not live verification, and neither layer is fish-presence evidence. The UI reads the published research layers from the existing `data` branch base URL. Until a successful manual workflow dispatch publishes the files, the map will report these layers unavailable; existing prediction layers remain unchanged.

This is an access-map milestone, not a species-observation layer. Broward County's named species context remains source narrative at park level and is not placed at a structure coordinate. Next: use georeferenced, source-backed fish observations or survey records to build a distinct species-evidence layer, preserving spatial/temporal support, observation method, survey effort, and uncertainty. Do not turn park-level fishing guidance or access points into fish sightings.


## FWC/FWRI inshore fish survey evidence map layer — 2026-12-09

Added `scripts/extract_south_florida_fwc_fim_positive_catches.py` and `tests/test_south_florida_fwc_fim_positive_catches.py`. The extractor queries the official FWC/FWRI Inshore Saltwater FIM Stratified-Random Sampling MapServer within the same bounded South Florida envelope used by the coastal pilot (west -82.0, south 24.4, east -79.7, north 27.3). It verifies the service layer schema, point geometry, WGS84 bounds, source-coordinate consistency, unique OBJECTIDs, paginated retrieval and agreement with the service count endpoint. It preserves all returned source attributes and source IDs in GeoJSON and writes per-species, gear, date and TotalNum diagnostics.

Added manual-only workflow `.github/workflows/south-florida-fish-observation-map.yml`. After successful extraction, a separate write-scoped job publishes only the GeoJSON and summary to `spatial/research/fish-observations/` on the `data` branch. Updated `web/index.html` with a separate, clustered FWC fish-survey evidence layer. It is filtered by the user's selected canonical species using exact normalized common/scientific-name matches; unmatched source records are not drawn. Each marker opens a record detail showing source date, survey reference, gear code, TotalNum and source size fields.

**Critical interpretation:** this is FWC/FWRI fisheries-independent inshore survey evidence, not recreational catch reports, a beach-access layer, a surveyed beach boundary, or exact shore-casting evidence. The public source export is positive-catch-only per the existing FWC FGDC metadata audit; it does not include a zero-catch denominator. Missing rows are not non-detections. The extracted points may provide useful inshore ecological context near the access map, but they must not be presented as current beach occupancy, beach fishing permission, or catch predictions. The exact South Florida record count and date coverage remain pending the first manual workflow dispatch and artifact review.

No species profile, model score, geographic mask, production input, prediction, or production API behavior changed. Next: manually run the new FWC fish-observation map workflow, inspect the source summary and data-branch publish job, then assess a separate source that directly documents surf-zone or beach-associated fish observations. Keep survey, access, recreational catch, and model layers distinct.


**Validation update, 2026-12-09:** Python tests workflow #791 passed (519 passed, 115 warnings); the map client's JavaScript syntax check passed. Coastal access source audit workflow #50 passed all focused checks, including the map-layer publisher tests. These are code/test validations only. The live DEP/FWC access extraction and data-branch publication still require manual dispatch; the new FWC FIM fish-observation workflow also awaits manual dispatch.