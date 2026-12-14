## 2026-12-14 | Confidence-first species detail and fixed map toolbar

Updated the species detail hero to present the model's reported confidence rating as the primary signal. Environmental input coverage is shown secondarily as the percentage of active inputs available at that area; when coverage is absent it is explicitly labeled not reported. The habitat-suitability caveat remains visible: this is not catch probability.

Moved **What's in here?** into the persistent upper-left map toolbar beside the location/species controls and panel toggle. The area-results panel now sits at the bottom of the viewport, includes a close button, and automatically reruns against the current visible bounds after a pan/zoom settles while the results panel is open. The area-search button preserves its icon and uses an accessible busy state during scans.

Moved warnings into a full-width strip immediately below the fixed toolbar. When the top control panel opens, the alert strip transitions down below the panel instead of overlapping it. The panel toggle now shares the fixed toolbar and retains its open/closed arrow state.

Updated the live frontend smoke test to check toolbar membership/position, bottom alignment and close control for area results. Commits: application [12e65a4](https://github.com/markeetox/LUPITA/commit/12e65a40595f486144734557acd1b6acd130b27d), toolbar alignment [04b2cd3](https://github.com/markeetox/LUPITA/commit/04b2cd3f8f0f96225e3d2b86c7dd4f74516b3f80), smoke test [765f2bb](https://github.com/markeetox/LUPITA/commit/765f2bb746588d6ddb1f3e0b8c1ac32929d5b81b).

No ecological model, scoring, thresholds, species profiles, source data, or `data`-branch exports changed. Browser validation is pending the user's manual dispatch of the Frontend live smoke test.

## 2026-12-13 | Current map-area species finder

Added a **What is in here?** action to the top sliding panel. At zoom level 7 or closer, it checks the visible map bounds against published modeled habitat-area coordinates across species (using the API v1 detail index and cached species details where the v1 API is active). Results list species and counts of modeled areas; selecting a species loads its modeled areas into the existing map. Available FWC/FWRI positive-catch survey records are shown separately as historical evidence, never presented as current predictions. The search is limited to area-center points inside the viewport; it does not claim every species present in the water or detect fish. Partial API failures are disclosed in the results. No model, scoring, source data, or export behavior changed. Browser validation is pending.

## 2026-12-13 | Orange UI highlight

Changed the frontend accent/highlight treatment from teal to orange (`#ff6600`, with darker and hover variants) across primary UI accents, scrollbar, legend, and selected-panel borders. Background palette and map/species colors remain unchanged. Presentation-only; no model, source data, or exports changed.

## 2026-12-13 | Three-level habitat match overlay

Restored a score-driven color fill for mapped habitat polygons using three opacity tiers: 0.12 (lower relative match), 0.23 (middle), and 0.38 (strongest relative match). Tiers are assigned by the rank of distinct existing habitat-match scores within each selected species, so multiple selected species are not ranked against one another. Areas without a numeric score receive no fill. This is a visual presentation of existing model scores, not a new scoring system or catch-probability estimate. No model weights, thresholds, source data, or exports changed. Browser validation is pending.

## 2026-12-13 | Responsive detail drawer and map controls

Expanded the fish-detail side drawer to about half the desktop viewport width, with vertical margins so it does not cover the full map height. On smaller screens it remains a wider, inset side drawer for readable content. The top controls now span the full viewport width. Added teal/navy themed scrollbars, suppressed horizontal overflow across the interface, and changed modeled habitat-zone outlines from dashed to solid. Presentation-only CSS/map-layer styling; no model, scoring, source data, species profiles, or exports changed. Desktop/mobile browser validation is pending via the manual [frontend live smoke workflow](../.github/workflows/frontend-live-smoke.yml).

## 2026-12-13 | 2014 SEFCRI denominator reconciliation

Added a research-only site/SSU accounting audit. It reconciles 308 boatlog site IDs to 305 analysis-ready numeric PSU stems and 605 analysis-ready station/date keys, identifies the nine boatlog keys without analysis-ready counterparts, and preserves the unresolved NOAA 320-versus-308 published count difference. Details: docs/SEFCRI_2014_DENOMINATOR_RECONCILIATION_2026-12-13.md. No H/U normalization, absence labels, production/model changes, or data export.

## 2026-12-13 | Map-first frontend refresh

The LUPITA map client now defaults to the lighter OpenFreeMap Positron basemap, with a calmer teal/navy interface palette. Replaced the glowing prediction circles and raster heat overlay with layered, contour-inspired habitat markers and species labels. The map no longer fetches or displays the legacy heat raster; its underlying published data and prediction scores remain unchanged. Selecting a habitat marker now shows a compact fish-image/name preview; tapping that preview opens the existing detailed habitat sheet. The compact map-attribution control remains visible as an information icon, with a smaller, bounded popup. Existing buoy, closure, Gulf Stream, public-access, and FWC evidence layers are retained. This is presentation-only: no prediction logic, species profiles, scoring, source data, or exports changed. Browser validation is pending via the manual [frontend live smoke workflow](../.github/workflows/frontend-live-smoke.yml).

## 2026-12-13 | 2014 paired H/U station-attribute audit

Added a research-only diagnostic comparing station-level attributes across all 34 paired 2014 H/U numeric stems. It reads the analysis-ready CSV and corrected boatlog, collapses repeated species rows only when station attributes agree, preserves literal PSU identifiers, and records station mappings, habitat/stratum/rugosity, depth, visibility, coordinates, mapped boatlog attributes, comments, and A/B replicate availability. The local source replay found 34/34 pairs, 68/68 candidate boatlog station-key matches, and A/B replicate rows at both stations for every pair. H is station 2 in 29 pairs and station 1 in five. Habitat codes match in 29 pairs, stratum in 4, and rugosity in 6; depth and visibility differences run in both directions. No single observed attribute explains the H/U assignment. See [the full audit](docs/SEFCRI_2014_HU_STATION_ATTRIBUTE_AUDIT_2026-12-13.md). The manual workflow now emits a paired-site CSV and summary JSON. Five focused regression tests cover the new diagnostic; push-triggered workflow [#49133327406](https://github.com/markeetox/LUPITA/actions/runs/49133327406) passed **36/36 focused tests**. Full Python CI [#857](https://github.com/markeetox/LUPITA/actions/runs/49133327360) passed **569 tests, 0 failures, 115 warnings**. Research only: no suffix semantics, production/model/scoring changes, or data export.

## 2026-12-10 | Yellowtail audit rerun and PSU reconciliation checkpoint

Manual audit [#48441610351](https://github.com/markeetox/LUPITA/actions/runs/48441610351) completed successfully; all 11 focused tests passed. Refreshed artifact ID `16352107440`, SHA-256 `ad79498037d245ca99f1277d9c06ac5fd557bc0bfa78a2d597cdd1a17396a4d6`. Source CSV and species dictionary hashes match the prior audit. Independent artifact recount confirmed 287,786 source rows, 1,062 Yellowtail rows, 605 SSUs and 339 literal PSU identifiers. The identifiers include 304 `U` and 35 `H` suffixes; removing the final character yields 305 numeric stems, with 34 stems represented in both forms. NOAA documentation located so far does not define these suffixes. The published 308 (SEFCRI five-year report) and 320 (NOAA 2014 accession) site counts are from different source descriptions and remain unreconciled with the 339 CSV identifiers. No identifier normalization or denominator approval has been made. See [Yellowtail SEFCRI 2014 Reconciliation](docs/YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md). No production/model or `data` exports.

## 2026-12-10 | Yellowtail SSU/PSU metric clarification validated

The research audit now reports primary sampling units (PSUs) and secondary sampling units (SSUs) separately, labels zero-filled analysis-ready values explicitly, and counts SSUs that contain both positive and zero rows. Added a regression test for mixed positive/zero rows within one SSU. Commits: [audit script](https://github.com/markeetox/LUPITA/commit/3e01d941e44976c7656231e160290c39ab341e88), [initial metric tests](https://github.com/markeetox/LUPITA/commit/b56389a668b3d720ad24b8f1c57802286a4e323a), [mixed-row regression test](https://github.com/markeetox/LUPITA/commit/b3018cb04aaac89e3964dd1ae31d2ee3d7e16b4d). Focused workflow [#25](https://github.com/markeetox/LUPITA/actions/runs/48440841235) passed **11/11** tests; full Python CI [#811](https://github.com/markeetox/LUPITA/actions/runs/48440841218) passed **530 tests, 0 failures, 115 warnings**. Push-triggered runs skipped NOAA acquisition. The earlier intermediate full-suite run #809 failed because the script's metric rename landed before the paired test update; the subsequent test commit and final validation are green.

Next: manually rerun the [South Florida Yellowtail SEFCRI audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) once to regenerate the artifact with the clarified PSU/SSU and zero-fill fields. Then continue reconciling the 339 CSV PSU identifiers against the published 308/320 site counts. No production/model changes or `data` exports.

## Yellowtail SEFCRI 2014 full-source audit completed (2026-12-10)

Manual workflow [#48439788370](https://github.com/markeetox/LUPITA/actions/runs/48439788370) completed successfully on `main` at commit `0bff972`. All 10 focused tests passed and the full 287,786-row NOAA NCEI source was audited. Artifact `yellowtail-sefcri-2014-audit` ID `16351511131`, SHA-256 `321ce19509d38feb2201ff36cac1607732571e4c6a2a2ed077acd7170448dadc`. The extract contains 1,062 Yellowtail rows across 605 secondary sampling units (SSUs) and 339 distinct primary sampling unit (PSU) identifiers: 509 positive rows, 553 source-encoded zero rows, 156 positive SSUs, and 449 zero-only SSUs. Ninety-two positive SSUs also contain zero rows; zero rows must not be counted as separate negative samples. NOAA RVC lineage says analysis-ready files average replicates at SSU and add zeros for calculations. Zero-only SSUs remain candidate, not validated, non-detections pending reconciliation of sample completeness and the 339 PSU identifiers against the 308 PSUs reported for 2014. No model, production, or `data` export changes. See [the species data-access audit](docs/SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md).

## Yellowtail adapter validation checkpoint (2026-12-09)

NOAA species dictionary adapter now detects common delimiters and preserves source diagnostics on failure. Focused tests: **7 passed**. Full Python CI: **526 passed, 0 failures, 115 warnings**. Live source acquisition remains pending manual dispatch. [Run the Yellowtail audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml).

## Yellowtail NOAA audit diagnostic update (2026-12-09)

The first live NOAA download succeeded but dictionary parsing failed before extraction. The adapter now detects common delimiters and the manual workflow preserves downloaded source files and a manifest on failure. Focused tests pass 7/7; full CI is being checked before another manual acquisition. No observations were ingested or model changes made. [Audit workflow](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml).

## Yellowtail data audit validation (2026-12-09)

The new manual research workflow passed focused tests, and full Python CI passed **525 tests, 0 failures, 115 warnings**. The live NOAA source download remains pending manual dispatch. No production exports or species model changes were made. [Open the manual workflow](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml).

## NOAA Yellowtail SEFCRI raw-data audit (2026-12-09)

A manual-only research workflow now validates NOAA NCEI's 2014 SEFCRI RVC CSV and extracts Yellowtail records with explicit sample statuses. It keeps positive, explicit-zero, unknown-count, and no-target-row states separate; no data-branch export is configured. Focused tests passed; live source acquisition remains pending manual dispatch after full CI. See [workflow](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) and [data-access audit](docs/SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md).

## South Florida five-species data-access audit (2026-12-09)

The five-species cohort is Bonefish, Permit, Common Snook, Atlantic Tarpon, and Yellowtail Snapper. The source-access audit identified a public NOAA NCEI 2014 SEFCRI analysis-ready CSV with sample-unit coordinates, depth, habitat, visibility, species, length, and count fields, plus an EDI data package for the 2025 Everglades Snook/Tarpon telemetry study. Metadata is verified; row-level data and zero/non-detection semantics remain pending inspection. See [South Florida Species Data-Access Audit](docs/SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md) and [Five-Species Evidence Comparison](docs/SOUTH_FLORIDA_FIVE_SPECIES_EVIDENCE_COMPARISON_2026-12-09.md). No raw observations or production/model changes have been made.

## South Florida coastal source expansion (2026-12-09)

The next coastal inventory phase now has four additional authoritative sources registered: Miami-Dade ParkFinder Parks, West Palm Beach Water Resources, Palm Beach County Parks Fishing, and Broward County Parks Fishing. Their different evidence roles, geometry, freshness limitations and next gates are documented in [South Florida Coastal Source Discovery](docs/SOUTH_FLORIDA_COASTAL_SOURCE_DISCOVERY_2026-12-09.md).

A bounded Miami-Dade ParkFinder audit has been implemented. It preserves native ArcGIS features and compares them against a separate service-transformed WGS84 representation. Focused tests passed in Coastal access audit [#33](https://github.com/markeetox/LUPITA/actions/runs/48362417718). The manual source query has not yet run. No new records have been added to the 801-record inventory and no production or `data` branch changes were made.

## Coastal structure bulk ingestion v1 validated (2026-12-09)

The source-preserving research inventory was generated and verified in [Coastal access audit run #32](https://github.com/markeetox/LUPITA/actions/runs/48358322238). It contains 801 records: 133 FWC fishing structures, 644 DEP public-access references and 24 DEP inlet-management references. All 801 original source GeoJSON features were preserved exactly, source IDs are unique, and two co-located FWC pairs remain separate and flagged. The verification matrix contains 133 structures, 36 named candidates and 644 DEP access references. All records remain production-ineligible. See [the validation report](docs/COASTAL_STRUCTURE_BULK_INGESTION_RUN_2026-12-09.md) and [the v1 design](docs/COASTAL_STRUCTURE_BULK_INGESTION_2026-12-09.md).

## Coastal structure bulk ingestion (2026-12-09)

A source-preserving, research-only bulk ingestion builder now combines the audited FWC fishing-structure inventory with DEP public-access and inlet-management reference layers while retaining each original GeoJSON feature and all source attributes. Source IDs remain namespaced and separate; exact co-location is flagged rather than merged; access, fishing permission, operating status and ecological evidence remain independent. Every record is production-ineligible. The builder is documented in [Coastal Structure Bulk Ingestion v1](docs/COASTAL_STRUCTURE_BULK_INGESTION_2026-12-09.md). Push-triggered validation passed: Coastal audit run [#31](https://github.com/markeetox/LUPITA/actions/runs/48357640804) succeeded, and full Python CI [#766](https://github.com/markeetox/LUPITA/actions/runs/48357612534) passed 484 tests with 0 failures (115 existing warnings). The push event intentionally skipped source extraction and artifact generation; manual artifact generation and inspection remain pending.



## Permit reef-habitat geometry and lidar research (2026-12-08)

The existing manual GIS audit has now extracted and validated the FWC Unified Reef Map v2.2 over the published USGS Florida Reef Tract lidar envelope: 37,673 Level 1 habitat polygons, 16 reef-zone polygons, and 10 contributing source-map footprints. The overlapping reef-detail view is not an additional independent set. The workflow also persisted 219 source-preserving tidal-flat polygons for Biscayne research. These are mapped habitat features, not Permit occupancy, aggregation sites, or confirmed movement links. See [Project Status](docs/PROJECT_STATUS.md) and [Progress Log](docs/PROGRESS_LOG.md).

The USGS lidar metadata and archive headers are verified, but archive members and raster headers are not yet inspected. The source is historical (2016/2017 and 2018/2019), partial coverage (939.4 km2), and 1 m binned. Do not use its depth values until tile CRS, vertical datum, nodata, acquisition epoch, bounds, and uncertainty are verified. The next research step is bounded ZIP member inventory, not downloading multi-gigabyte archives wholesale.

# LUPITA | Fishing intelligence and habitat mapping

LUPITA combines live marine conditions, per-species habitat models, spatial context, and a map-facing prediction API. Predictions are evidence-weighted estimates, not guarantees of fish presence or catch probability.

## Current project direction

The project has two connected workstreams:

- **Prediction platform:** maintain the production habitat and bite-timing pipeline, environmental inputs, species profiles, API contract, and map client.
- **Spatial intelligence research:** build a defensible South Florida geographic model from NOAA, FWC, FDEP, county, and other authoritative sources. Research geometry is not production geometry until it passes source review, topology checks, and explicit promotion.

The active Biscayne Bay GIS work is tracked in [Project Status](docs/PROJECT_STATUS.md), with decisions and historical milestones in the [Progress Log](docs/PROGRESS_LOG.md). The current engineering handoff and next acceptance criteria are in [Roadmap](docs/ROADMAP.md). The 2026-11-14 [Species Catalog Audit](docs/SPECIES_CATALOG_AUDIT_2026-11-14.md) records the full 130-profile static review and scoring-engine findings. The [Species Model Confidence Policy](docs/SPECIES_MODEL_CONFIDENCE_POLICY.md) defines the proposed evidence-aware confidence approach, pending approval. The [Active Factor Evidence Review](docs/ACTIVE_FACTOR_EVIDENCE_REVIEW_2026-11-14.md) records source review of eight previously unsupported active factors. Source acquisition and validation policy is documented in [Biscayne research pipeline policy](docs/biscayne-research-pipeline-policy-2026-11.md).

## Repository records and change discipline

Every implementation batch must update this README and the relevant project records in the same commit.

- [Project Status](docs/PROJECT_STATUS.md): current branch/PR state, completed work, blockers, and next milestone.
- [Species Catalog Audit](docs/SPECIES_CATALOG_AUDIT_2026-11-14.md): static review of all species profiles, scoring compatibility, evidence quality, coverage, and missing-data behavior.
- [Species Model Confidence Policy](docs/SPECIES_MODEL_CONFIDENCE_POLICY.md): proposed rules for separating biological evidence quality from environmental coverage and prediction confidence.
- [Active Factor Evidence Review](docs/ACTIVE_FACTOR_EVIDENCE_REVIEW_2026-11-14.md): source and limitation review for eight previously unsupported active factors across six species.
- [Progress Log](docs/PROGRESS_LOG.md): dated, chronological record of changes, commits, decisions, and validation outcomes.
- [Biscayne research pipeline policy](docs/biscayne-research-pipeline-policy-2026-11.md): source-freeze, provenance, and targeted-validation rules.

Keep production changes separate from research-only work. Do not promote candidate geography, infer inlet connectivity from proximity, or merge unlike shoreline datums. A successful extraction or green workflow proves that a process ran, not that an ecological interpretation is correct.

## Current architecture at a glance

- `data/species/`: species habitat and timing profiles.
- `data/parameters.json`: factor registry, units, sources, evidence tiers, and status.
- `config/`: stations, source datasets, tides, and named places.
- `pipeline/`: environmental data ingestion, grid construction, scoring, prediction, and API generation.
- `data/spatial/`: curated spatial catalog and named-water source geometry.
- `data/spatial/research/`: source-preserving NOAA/FWC/FDEP/county research datasets, derived comparison layers, and audit outputs.
- `scripts/`: repeatable GIS extraction, curation, topology/audit tools, and read-only NOAA HF Radar product comparisons.\n- `pipeline/site_sampling.py`: non-scoring South Florida site-by-layer diagnostics, including FWC benthic habitat coverage; unknown inputs remain unknown and are never converted into suitability scores.
- `tests/`: prediction, data-contract, extraction, and spatial QA tests.
- `web/`: MapLibre fishing map client with live species areas, contour-style habitat markers, buoy observations, closures, Gulf Stream context, source-freshness diagnostics, and factor-level explanations.
- `.github/workflows/`: scheduled production refresh/export, lightweight PR validation, and manual-only source-acquisition workflows.
- `requirements-research.txt`: optional GIS/research QA dependencies for tests and source analysis; not required by the production runtime.

## Frontend live validation

The manual [Frontend live smoke test](.github/workflows/frontend-live-smoke.yml) checks desktop and mobile behavior against the deployed public site. It covers species selection, opportunity cards, prediction-time context, map-pan refresh, detail-drawer sizing, the local-zoom gate and completion state of **What is in here?**, full-width top controls, and horizontal-overflow prevention. The workflow is manually dispatched so a deployment can be checked deliberately. Screenshot artifacts are required for visual acceptance; a successful automated run does not replace review of the rendered map and overlays.


## Compact searchable map header

The map header now uses icon-only location and fish controls. Each opens a searchable dropdown; location selection continues to use the existing region filter, and species selection retains the existing five-species limit and Nola Mode behavior. The header keeps the selected location/species and compact model, buoy, closure, access, fish-evidence, and data-health status summaries visible. The detailed prediction/conditions and map-layer controls are grouped under a collapsed “Conditions, predictions & map layers” disclosure so the map remains the primary surface. The map-area finder remains in the top control row.

Local warnings are rendered in dismissible floating alerts outside the header. Current alert conditions include degraded/failed pipeline health, unavailable closure data, and active Nola Mode. Dismissal affects only the current page session and does not change source data, map layers, predictions, or warning state.

Application commit: [da4ec9d](https://github.com/markeetox/LUPITA/commit/da4ec9d94d38f2d6e6d61d54a25675d447b71fca). Smoke coverage commit: [72a9c62](https://github.com/markeetox/LUPITA/commit/72a9c62ff2e259fdfd20f62ced212b8a0959f462). Browser validation is pending. No ecological model, scoring, source data, or export behavior changed.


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
