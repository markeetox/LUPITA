# Coastal fishing access and all-environment species integration

**Date:** 2026-12-09  
**Status:** FWC and DEP coastal source extracts reviewed; FWC/DEP proximity crosswalk completed; South Florida coastal access verification matrix generated and validated as research-only; prioritized authority review underway  
**Branch:** `main`  
**Scope:** South Florida pilot, designed for statewide and wider geographic expansion

## Product decision

LUPITA will be one connected fishing-intelligence system covering all supported species and environments. Shore fishing is not a separate species catalog, a separate map, or a separate prediction product.

The existing canonical species profiles remain the source of species identity and biological evidence. Access locations are another spatial context layer. Species, habitat, environmental observations, access points, restrictions, and predictions must be queryable together.

The key distinction is between two independent evidence questions:

1. **Ecological evidence:** where a species may occur under documented habitat and environmental conditions.
2. **Access evidence:** where an angler can legally and practically reach the water and fish.

The map and user experience connect these layers. The data model keeps their evidence separate so a public beach-access point cannot accidentally become a claim that fishing is permitted there, or that a particular fish is present.

## User-facing behavior target

A user should be able to select any supported species and see relevant opportunities across the whole supported region, including:

- beaches and surf zones;
- public shoreline access;
- fishing piers and fishing-specific bridges;
- jetties, inlets and passes;
- flats, bays, channels and mangrove shorelines;
- patch reefs, reef tracts and nearshore habitat;
- offshore and deeper-water areas.

Where the user selects an access mode such as shore, pier, bridge, kayak or boat, LUPITA filters or ranks the same underlying species opportunities by access feasibility. It must not silently remove species from the canonical catalog just because a given access type is unsuitable.

The system should eventually explain:
- why the species/location pairing is relevant;
- which evidence is biological, environmental, observational or access-related;
- whether the location is verified as fishable;
- current temperature, wind, waves, tides and currents where supported;
- seasonal or tidal patterns only where sourced;
- parking, fees, hours, restrictions and closures;
- uncertainty and missing data.

## Official source inventory

### 1. FWC Florida Fishing Pier Finder

Official FWC documentation says the finder includes publicly accessible fishing piers, jetties, fishing-specific bridges and fishing fingers. Its filters include county, feature name, city, feature type and whether the pier owner provides a fishing license.

- Landing page: https://myfwc.com/research/gis/fisheries/
- Interactive map: https://myfwc.maps.arcgis.com/apps/webappviewer/index.html?id=bd38784e43d74550b682e448ef1f7a71
- FWC launch announcement: https://myfwc.com/news/all-news/pier-finder-521/

**Current finding:** the authoritative map is identified. Its underlying ArcGIS feature service, layer schema, raw record export and update cadence still need inspection. Do not scrape names or invent coordinates from screenshots.

### 2. Florida DEP Coastal Access Guide

DEP's Florida Coastal Management Program maps public coastal access points and describes facilities such as parking, accessibility, shelters, picnic areas, boardwalks, boat ramps and fees.

- Guide: https://floridadep.gov/rcp/coastal-access-guide/content/florida-coastal-access-guide
- Access map: https://ca.dep.state.fl.us/
- Florida Beach Access: https://floridadep.gov/comm/comm/content/florida-beach-access

**Critical limitation:** this is public coastal access evidence, not proof that fishing is allowed at a particular beach or access point. Each candidate must be cross-checked with the managing authority, local ordinances, park rules, guarded swimming areas and current closures.

### 3. FWC Where to Saltwater Fish

- https://myfwc.com/fishing/saltwater/outreach/wheretofish/

This provides named regional fishing destinations, commonly caught species and seasonal context. FWC explicitly notes that its list is not exhaustive and that fish behavior varies with weather, temperature, tide, moon phase, salinity and time of year.

Use it as a discovery and regional-guidance source, not as a site-specific catch database or numerical prediction source.

### 4. FWC Boating and Angling Guides

- https://myfwc.com/research/gis/boating-guides/

Regional guides include detailed maps, fishing piers, boat ramps and local fishing regulations. The South Florida review queue should begin with Biscayne Bay, Florida Keys, Lake Worth Lagoon and Treasure Coast. Guide-specific publication dates and limitations must be retained.

## Initial South Florida extraction order

1. **Miami-Dade:** FWC fishing structures; DEP beach-access records; named destinations from FWC guidance; county and state-park access/rules.
2. **Broward:** same source classes, with explicit review of municipal beach rules and inlet/jetty management.
3. **Palm Beach:** same source classes, including county and municipal pier/shoreline rules.
4. **Florida Keys / Monroe:** FWC structures and regional guide locations; state-park, county, sanctuary and federal-area restrictions.

This is a source-review order, not a claim that these areas have equal coverage or that every candidate site is open to fishing.

## Proposed data relationships

Keep these as distinct entities linked by stable IDs:

- **Species:** canonical record in `data/species/`.
- **Access site:** a verified or candidate physical place where people may reach the water.
- **Habitat context:** mapped bay, flat, channel, reef, inlet, surf or other ecological feature.
- **Species evidence:** a sourced association, observation, survey result or validated model output linking a species to a defined spatial and temporal support.
- **Environmental observation:** a measurement with its own coordinates, depth, time, coverage and quality.
- **Restriction/closure:** a legal or operational constraint with authority, geography, effective period and source.

A site may be associated with many species, and a species may be associated with many sites and environments. Do not maintain separate shore-only species lists.

## Minimum access-site record before promotion

Every promoted site needs:
- stable ID and canonical name;
- type (beach/surf, shoreline, pier, bridge, jetty, inlet/pass access);
- source geometry and original source ID;
- geometry validation status and CRS;
- managing authority;
- public-access status;
- fishing-permission status, with source and check date;
- operating hours, fees, parking and accessibility where published;
- closures, swimming-zone restrictions and safety notes;
- source URLs, source version/date and last verification time.

Use explicit states such as `verified`, `supported`, `provisional`, `unknown`, `restricted` and `closed`. Unknown permission must never be displayed as permission.

## Species integration rules

- All current and future species profiles remain eligible for the unified system.
- Do not hard-code a location's species list from broad regional fishing advice.
- A species can appear at an access site when supported by site-specific records, appropriate spatial habitat context, or a validated model result whose geographic/environmental support covers that location.
- Regional FWC species guidance may be displayed as regional context, clearly labelled as such.
- A model result must remain distinct from a confirmed observation or catch report.
- Access filters should change the set of reachable opportunities, not the species catalog itself.

## Safety and evidence gates

- Public beach access does not imply fishing permission.
- A bridge is not a fishing bridge unless an authoritative source says fishing is allowed there.
- A mapped inlet or jetty does not imply safe access, parking or legal fishing.
- Fishing permission, park hours, swimming restrictions, seasonal closures and protected-area rules require separate source checks.
- Habitat polygons are not fish observations.
- Nearby species reports are not proof of current occupancy.
- No coordinates, fish-presence records, species-site links, probabilities, rankings or scores may be invented.
- Missing evidence remains unknown.
- No production scoring, species profile, pipeline, API or map behavior changes in this initial research milestone.

## Immediate next engineering steps

1. Inspect the FWC Pier Finder ArcGIS item metadata and discover the exact operational layer/service URLs and fields.
2. Inspect the DEP Coastal Access Guide map's authoritative data endpoint and update metadata.
3. Extract only South Florida records using source-native filters and retain original IDs/attributes.
4. Crosswalk candidate records against existing NOAA bridge/causeway geometry and named-water features to avoid duplicate structures.
5. Build a candidate inventory with separate access and permission statuses; do not promote any record until the permission source is reviewed.
6. Add source-specific extraction tests and geometry QA after the real schemas are known.
7. Add site-specific species evidence only when a source supports the actual place, species, date/season and method.

## Files created in this milestone

- `data/spatial/coastal-fishing-access-sources.json`: source registry and non-inference contract.
- This document: research plan, product integration decision, source inventory and next gates.

All files are on `main`. No `data` branch export is appropriate until the access dataset has passed validation and an approved app/API contract exists.


## Implementation update | 2026-12-08

The first candidate and extraction implementation is now on `main`:

- `data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json` contains 16 named destinations from FWC regional guidance: four in Miami-Dade, two in Broward and ten in Palm Beach. The records intentionally have no coordinates or fishing-permission claims.
- The same file retains FWC species/season/habitat guidance separately for the Miami-Dade/Broward and Palm Beach regions. This is regional context only; no species is asserted at any individual destination.
- `scripts/audit_dep_coastal_inlets.py` extracts FDEP Coastal Inlet Management layer 7 using a bounded South Florida query, source metadata capture, original OBJECTID preservation, EPSG:4326 geometry validation and paginated retrieval.
- `.github/workflows/coastal-inlet-audit.yml` runs tests on relevant main pushes and provides manual extraction with an uploaded artifact.
- `tests/test_dep_coastal_inlets.py` verifies schema assumptions, geometry/coordinate validation and the distinction between regional species guidance and site-specific evidence.

The FDEP endpoint and layer fields have been inspected. The extraction workflow has not yet been dispatched; the first source artifact and actual record counts remain pending. The FWC Pier Finder operational service and DEP beach-access raw layer are still unresolved. No production data or prediction behavior has changed.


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


## FDEP inlet extraction review | 2026-12-08

- Manual workflow [run #13](https://github.com/markeetox/LUPITA/actions/runs/48162602147) passed; artifact `coastal-inlet-research` (ID `16220305187`) contains 24 DEP inlet-management reference points.
- All 24 records passed Point geometry, source OBJECTID and WGS84 coordinate checks. County distribution is Collier 8, Lee 5, Dade 4, Palm Beach 4, Broward 2 and Martin 1; 18 are marked managed and 6 unmanaged.
- The query is a geographic envelope, not a county filter. No Monroe record was returned. DEP's `Dade` source label corresponds to Miami-Dade. Four Dade records: Bakers Haulover Inlet, Government Cut, Norris Cut and Bear Cut; Broward records: Hillsboro Inlet and Port Everglades Entrance.
- DEP points are management references only, not fishing-access, permission, safety, navigation-boundary, fish-presence or connectivity evidence. They remain outside production.
- Next: identify the FWC Pier Finder operational service/layers and extract South Florida fishing structures; independently locate the DEP Coastal Access Guide raw layer.


## 2026-12-08 | Full CI revalidated after coastal candidate test correction

The earlier Python CI run [#746](https://github.com/markeetox/LUPITA/actions/runs/48161597355) failed during test collection because of a malformed newline in a newly edited test. The follow-up correction was validated by Python CI [#747](https://github.com/markeetox/LUPITA/actions/runs/48161757169) and [#748](https://github.com/markeetox/LUPITA/actions/runs/48161922966). Latest full CI #748 passed: **442 tests passed, 0 failed, 115 warnings**; JavaScript syntax checks, species profile audit and artifact upload also completed. The #746 failure is superseded; current test file on `main` is syntactically valid.



## DEP public beach-access layer discovery | 2026-12-09

Identified the official DEP Coastal Access Guide data layer:

- Layer: [Public Beach Access Sites (MapServer/1)](https://ca.dep.state.fl.us/arcgis/rest/services/External_Services/ORP_APP/MapServer/1)
- Service item ID: `449259d6e7f64156880397939e7552f2`
- Geometry: Point; source spatial reference WKID 102967 (latest WKID 6439); extractor requests EPSG:4326.
- The layer supports JSON/GeoJSON queries, pagination and a 6,000-record maximum per response.
- Its schema includes county, access/site names, address, access status, parking and fees, ADA parking/accessibility, lifeguard, restrooms, showers, boat ramp, `FISHING_PIER`, marina, notes and web URL fields.

The source layer has been reviewed at its REST metadata endpoint. It is appropriate for public beach-access and amenity context, not fishing-permission decisions. In particular, `FISHING_PIER` is an amenity attribute in a beach-access record; it must not be treated as a legal determination that fishing is allowed. DEP's access points are reference points, not surveyed shorelines or exact casting positions. Source update cadence and freshness still need confirmation.

Implemented:

- `scripts/audit_dep_coastal_beach_access.py` for bounded South Florida envelope extraction, source metadata capture, source OBJECTID preservation, pagination, Point/WGS84 validation and explicit interpretation limits.
- `tests/test_dep_coastal_beach_access.py` for schema, geometry, ID and non-inference safeguards.
- Extended `.github/workflows/coastal-inlet-audit.yml` to test and extract both DEP inlet-management and beach-access layers into one research artifact. The workflow is now named **Coastal access source audit**.

The first extraction completed in manual workflow [#48313031245](https://github.com/markeetox/LUPITA/actions/runs/48313031245). It returned 644 public beach-access points across Broward (180), Collier (53), Lee (55), Martin (18), Miami-Dade (131), Monroe (48), Palm Beach (156) and St Lucie (3). The four core counties (Miami-Dade, Broward, Palm Beach and Monroe) account for 515 records; the rectangular envelope also returns 129 neighboring-county records. The `FISHING_PIER` field is `Yes` on 23 records total, 20 in the core counties, but most records have blank/unspecified values. Blank is not `No`, and this attribute is not a complete fishing-pier inventory. Access-status values are preserved source attributes, not current verified permissions. The DEP inlet layer returned 24 points (18 managed, 6 unmanaged). All source OBJECTIDs were unique and point geometries passed validation. The FWC Pier Finder's underlying service remains unidentified; official FWC regional guide pages continue to serve as named-structure evidence where available.


## First DEP coastal access extraction review | 2026-12-09

Artifact `coastal-access-research` from workflow #48313031245 was downloaded and inspected. The beach-access GeoJSON contains 644 features; the inlet-management GeoJSON contains 24. County counts, source attribute distributions and representative named pier/access records were reviewed. The query is a geographic envelope, not a county filter, so neighboring counties were retained and separately counted in this review. The beach-access layer has 23 `FISHING_PIER=Yes` values (20 in the core four counties), but 617 blank strings and other unspecified values; this is insufficient to use the field as a complete pier inventory. DEP access points remain reference points and do not establish legal fishing permission, current access conditions, or fish presence. Raw artifacts were not committed to production or `data`.


## FWC Pier Finder application discovery | 2026-12-09

The official FWC GIS page links to the Florida Fishing Pier Finder ArcGIS Web AppBuilder item `bd38784e43d74550b682e448ef1f7a71`. FWC describes the inventory as publicly accessible fishing piers, jetties, fishing-specific bridges and fishing fingers. Search filters include county, feature name, city, feature type and whether the owner provides a fishing license. The underlying operational service URLs, layer schema and raw records remain unidentified; no feature count or extraction is claimed. Continue by inspecting the web-map item data/operational layers and resolving each layer's service endpoint before any data acquisition. References: [FWC GIS and Mapping](https://myfwc.com/research/gis/fisheries/) and [FWC Pier Finder announcement](https://myfwc.com/news/all-news/pier-finder-521/).


## FWC Pier Finder service resolution | 2026-12-09

The manual FWC service audit in workflow [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904) succeeded. The official app item `bd38784e43d74550b682e448ef1f7a71` references web map `8460570c0aa04dfb85e31499e2fd0626`, which contains one point FeatureServer layer: `Fishing_Piers_Jetties_and_Bridges_Public/FeatureServer/0` (service item `6158f62bd4fc411f82e5d9dc58ad9238`). Its schema includes county, name/address, source longitude/latitude, structure type, water body, managing entity, hours/days, condition, amenities, accessibility, license provision, fees, feature-verification and visit-date fields. The layer advertises a 2,000-record maximum response.

A bounded research extractor has been added. It discovers the exact source county values, selects the South Florida target counties (Miami-Dade/Dade, Broward, Palm Beach, Monroe, Collier, Lee, Martin and St. Lucie where present), and downloads only those records with original attributes and point geometry. Feature extraction is pending the next manual workflow run. Source point locations are not surveyed structure footprints; operational attributes may be stale; no record proves fish presence or current permission.

## Coastal access verification matrix | 2026-12-09

A reproducible matrix builder now combines the research artifacts without collapsing distinct evidence types:

- FWC fishing-structure inventory records are tracked as official source listings, not current permission confirmations.
- FWC regional named-destination candidates remain regional discovery evidence, not site-specific access or species evidence.
- DEP public beach-access records remain supporting access references, not fishing-permission determinations.
- Nearest-point matches are candidate crosswalks only. No records are merged or assigned same-site identity based on distance.
- Each FWC structure carries separate verification states for site identity, managing authority, public access, fishing permission, operating status, restrictions/closures and ecological evidence.
- Unknown values remain unknown; all records default to research-only and production_eligible=false.

Implementation: scripts/build_coastal_access_verification_matrix.py; tests: tests/test_coastal_access_verification_matrix.py; workflow: .github/workflows/coastal-inlet-audit.yml. Manual workflow output is coastal-access-verification-matrix.json.

Next acceptance gate: pass focused tests, generate the manual artifact, confirm counts and unresolved-record flags, then verify current access and fishing permission directly with each managing authority. No production scoring, species-site association or data export is authorized by this matrix.

## Initial managing-authority verification | 2026-12-09

The first three FWC/DEP proximity candidates have been checked against official municipal sources. Deerfield Beach International Pier (FWC FID 119; nearest DEP OBJECTID 2101; 8.32 m) and Fisher Family Pier (FWC FID 417; nearest DEP OBJECTID 1878; 36.60 m) have current City facility pages documenting fishing access, operating hours, fees and selected local rules. Fisher Family Pier parking context changed in November 2026 and must be checked separately from pier access.

Naples Pier (FWC FID 348; nearest DEP OBJECTID 579; 2.13 m) illustrates source freshness problems: a 2018 City guide carries a fishing-closure notice, a FY2020 City report says the pier fully reopened in August 2018, and 2021 City code material contains fishing-pier rules. Current 2026 operating/fishing status remains unknown pending direct City confirmation.

Full source notes and exact URLs are in docs/COASTAL_ACCESS_AUTHORITY_REVIEW_2026-12-09.md; machine-readable queue is data/spatial/research/coastal_fishing/coastal_access_authority_review_queue.json. These proximity pairs are not formal same-site determinations, and none creates species-site evidence or production eligibility.



## 2026-12-09 | Verification matrix generated and validated

Manual workflow [#48343301463](https://github.com/markeetox/LUPITA/actions/runs/48343301463) successfully generated `coastal-access-verification-matrix.json` in artifact `coastal-access-research` (ID `16305081169`). The matrix contains 133 FWC fishing-structure records, 36 FWC named destination candidates and 644 DEP public beach-access references. The artifact also includes 24 DEP inlet-management points and the source extracts/crosswalk.

All 133 structure records remain unknown for public access, pending authority confirmation for fishing permission, unverified for current operating conditions, not reviewed for restrictions, and not assessed for species presence/catch evidence. All 36 named candidates remain unverified for access, permission and operations. All 169 records have `production_eligible=false`. Proximity links are candidate-only and do not prove same-site identity. No site-specific species associations or production predictions are made.

The matrix is a successful research-only deliverable. Next work is prioritized, site-specific authority verification, with explicit separation of access, fishing permission, current operations, restrictions and ecological evidence. Do not export this matrix to production or the `data` branch without a separate review and approval.


## 2026-12-09 | Annie's Dock authority evidence added

Annie's Dock (FWC FID 20; nearest DEP OBJECTID 2117; 8.57 m) is the fourth site-specific authority review. Town Ordinance 003-2025 explicitly permits fishing, but not cast-netting, from the Palm Beach North End Municipal Dock also known as Annie's Dock. It restricts fishing from Town-owned property or adjacent Lake Worth right-of-way between sunset and sunrise and prohibits fishing within 50 yards north or south of a Town lifeguarded public beach. A Town planning document lists the dock as a maintained passive park/open-space area.

A secondary meeting transcript reports first-reading approval of Ordinance 30-2026 on 2026-12-08, with revisions expected before second reading. The proposal concerns swimming/diving/jumping/entering water from Town docks and seawalls; final official text and second-reading outcome are unverified. Do not infer that it prohibits fishing from the dock.

Full evidence and limitations are recorded in docs/COASTAL_ACCESS_AUTHORITY_REVIEW_2026-12-09.md and the authority queue JSON. Annie's Dock remains research-only; current site conditions and final rulemaking need confirmation. No species-site evidence or production eligibility is created.


## Map implementation follow-up — 2026-12-09

The map now distinguishes access evidence from ecological evidence. The FWC Pier Finder layer represents listed fishing structures; DEP represents public coastal access references only; neither is a fish observation or legal permission determination. A separate FWC/FWRI Inshore FIM SRS layer is being added for positive-catch survey records, with date, source reference, gear and source catch/size fields. Survey points remain fisheries-independent inshore sample locations, not beaches or recreational fishing spots. The public extract is positive-catch-only, so missing rows cannot represent absence.

The FWC survey layer is filtered by selected canonical species and clustered at lower zooms. It will be published to the data branch only after manual extraction, validation and successful workflow publication. The next ecological source review should prioritize direct surf-zone/beach fish observations, and must retain survey effort, method, temporal support, and source geometry separately from public access records.
