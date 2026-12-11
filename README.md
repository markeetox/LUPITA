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
- `web/`: MapLibre fishing map client with live species areas, heat overlays, buoy observations, closures, Gulf Stream context, source-freshness diagnostics, and factor-level explanations.
- `.github/workflows/`: scheduled production refresh/export, lightweight PR validation, and manual-only source-acquisition workflows.
- `requirements-research.txt`: optional GIS/research QA dependencies for tests and source analysis; not required by the production runtime.

## Research-only White Grunt RVC audit

The White Grunt validation work is a research-only source audit and does not feed production scoring. The existing manual workflow .github/workflows/white-grunt-rvc-audit.yml retrieves NOAA's migrated SEFCRI analysis-ready sample ZIPs and records the sample SSU universe, White Grunt coverage, positive and explicit zero-only SSUs, missing target rows, and invalid NUM values for 2014–2024. An explicit all-zero target-species record is a candidate non-detection, not automatically an approved absence label; missing target rows remain unknown. NUM is recorded by species and length at an SSU and may be fractional after diver-pair averaging.

A 2021 source-content disagreement remains unresolved: 94 SSUs are positive in the migrated API but zero-only in the prior ERDDAP extract despite matching keys and dates. Do not use those disputed rows as absence labels or change production inputs until the exact archived NCEI source version or NOAA's revision history resolves the difference. Methods and run evidence are in [White Grunt NOAA API audit](docs/WHITE_GRUNT_NOAA_RVC_API_RUN_2026-12-04.md).

## Map interface and model transparency
The static MapLibre client in `web/index.html` reads the published `data` branch and opens to South Florida & the Florida Keys on a first visit, while retaining saved region choices and national/regional options. It displays the current species catalog, modeled habitat areas, heat layers, buoy observations, mapped closures, and Gulf Stream context. When the legacy root `fish.json` is empty or unavailable, the client falls back to `api/v1/index.json` and lazily loads detail files only for selected species. The **Modeled opportunities** panel shows up to three highest habitat-match areas per selected species in the active region, ranks equal scores by distance from map center, and opens the existing area detail sheet when a card is selected. Habitat-match score, model confidence, declared profile evidence and measured buoy context at prediction time remain separate; none is a catch probability. The **Nearby conditions** panel ranks reporting buoys by distance from the current map center and shows each station's water temperature, wind/gust, wave height, observation ages, and distance. It uses only fields present in the published buoy feed; missing values remain unavailable, and moving the map refreshes the station ranking. Selecting a station opens its full buoy detail. The status bar's **Data health** panel reports the published prediction snapshot and the freshness/coverage of major environmental inputs. Selecting a modeled area exposes active factor scores, model weights, declared evidence status, profile notes, and listed source links.

The map score is a habitat-match score, **not catch probability**. Model confidence describes evidence and input limitations, not the chance of catching a fish. The client does not invent sample fishing areas when live prediction data fails to load; it reports prediction unavailability instead.

## Execution and data-export boundary

- `main` is the only authoritative application/code branch. The pipeline, API generator, species profiles, source configuration, tests, and maintained spatial catalog live there.
- The hourly pipeline checks out `main`, runs tests and prediction generation, and creates the app-facing export from the generated outputs.
- `data` is a publication target for generated JSON/API assets, not a source-code dependency or a place where application logic is maintained. Its current 725-path snapshot contains only JSON/API/PNG publication assets and no source-code files.
- The pipeline's optional checkout of the previous `data` publication is only a last-known-good export fallback. It is not used to run the prediction engine. A missing `data` branch must not prevent tests, prediction generation, or a new export.
- Keep research acquisition artifacts and candidate geometry separate from production scoring until explicit validation and promotion.
- Production runtime dependencies remain in `requirements.txt`. CI installs `requirements-research.txt` separately when it runs the full suite or GIS extraction tests.

## Current operational process

1. Inspect existing source manifests and persisted artifacts before acquiring data.
2. Reuse frozen source snapshots unless the source, extraction logic, or a documented QA condition changes.
3. Keep `main` as the authoritative application branch. Make production implementation changes directly on `main` in coherent, tested batches; keep unapproved GIS interpretations and candidate geometry in research-only artifacts.
4. Run targeted syntax checks and unit tests before expensive extraction or spatial audits.
5. Run only the workflows affected by the change. Use the full Python suite for broad integration milestones or pre-merge validation, not every research iteration.
   - The focused Biscayne landmark workflow is `.github/workflows/biscayne-landmark-evidence.yml`; it compiles its extraction/reconciliation scripts and tests before tests or network extraction.
   - Expensive FWC/NOAA discovery and geometry extraction workflows are manually triggered only. PR automation validates code and tests; it must not launch repeated source acquisition or write extraction outputs back to a PR branch.
6. Record outputs, source provenance, uncertainty, and limitations. Keep candidate and verified states explicit. The pipeline's `latest.json` also carries research-only named-site layer coverage diagnostics; these do not feed species scores or eligibility.
7. Update this README, Project Status, and Progress Log in the same commit as each implementation batch.


Experimental: scores show where conditions match published habitat preferences; they have not
been checked against catch reports. The versioned app API exposes these outputs to the map client.

## Layout
- `data/parameters.json`: registry of every factor (key, unit, source, tier, status)
- `data/species/*.json`: one profile per fish (biology, habitat factors, weights, sources, display color and regional regulation notes). Treat species evidence and harvest rules as region-specific; Atlantic/Gulf, state/federal, management zones and protected areas are not interchangeable. Unsupported numeric preferences remain provisional rather than being presented as established biology. Reviewed species and source/verification history are tracked in `docs/PROGRESS_LOG.md`.
- `config/`: buoy stations and ERDDAP dataset settings
- `pipeline/`: data pulls (`sources/`), `layers.py` (common grid), `scoring.py`, `predict.py`, `run.py`
- `web/index.html`: map viewer (deployed on Vercel, root directory `web`)
- `.github/workflows/pipeline.yml`: runs hourly at 10 minutes past the hour (UTC), tests and refreshes the pipeline from `main`, then exports app-facing JSON to the `data` branch

## Run locally
```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-research.txt  # full test suite and GIS research QA only
python -m pytest -q
python -m pipeline.check_sources     # confirms stations, dataset IDs, dimensions, units
python -m pipeline.run               # writes data/live/latest.json and data/live/fish.json
```
Helpers: `python -m pipeline.find_stations`, `python -m pipeline.find_datasets "search words"`.

Read-only HF Radar comparison (no production ingestion):

    python scripts/compare_hfr_products.py --time 2026-11-13T04:00:00Z

This compares NOAA 1 km, 2 km and 6 km native grids at one exact UTC timestamp, writes JSON/Markdown under `artifacts/hfr-comparison/`, and exits nonzero if any product cannot be retrieved at that exact time. A manual-only GitHub Actions workflow can run the same diagnostic and retain its report as an artifact.

## How a score is made
Each map cell gets 0-1 per factor from the species profile (ideal band, allowed range), weighted
and re-normalized over the factors that have data. A `gate` factor (mahi: depth) removes cells
outright. Temperature-break strength is judged relative to today's offshore conditions (95th percentile).
Only the best 15% of cells scoring at least 0.55 become areas. Species whose key data is missing
(reef map for yellowtail, tides and shoreline for snook) are reported as "waiting for" instead of guessed.

## Species
Map-based (scored on the grid): mahi-mahi, sailfish, wahoo, yellowtail snapper, mutton snapper, cobia.
Site-based (scored at named inlets): snook, tarpon. Each species file lists every factor with its source and a
`value_status` (sourced, partly_sourced, provisional, needs_source). Seasonal fish (sailfish, wahoo, cobia, mutton snapper,
tarpon) use a calendar-month factor. Wahoo uses seafloor slope from the ETOPO depth grid. The workflow runs hourly.

## Bite timing (when, not where)
Habitat match says where a fish lives. Bite timing says whether it is likely feeding at each moment over the next
24 hours, and picks a best window of up to 3 hours. Each species file can carry a `timing` block with light
(dawn/day/dusk/night), tide stage, moon (a window around the full moon, in certain months) and cold-front parts.
A fish with no `timing` block shows "No reliable time-of-day information" instead of a guess. Every block is tagged
`angler_lore`: patterns reported by local captains and fishing writers, not tested by studies, with sources listed.
- Light: computed sunrise and sunset (`pipeline/astro.py`). Moon: true new/full moon times (`pipeline/moon.py`, within minutes).
- Tide: NOAA CO-OPS predictions. Cold front: seen in the last 48 hours in buoy wind, air temperature and pressure,
  or forecast in the next 36 hours from the National Weather Service hourly forecast (`pipeline/weather.py`).
  A front is a wind shift from the south/west side to a firm northerly, plus an air-temperature fall or pressure rise.
- Barometric pressure is used only as a sign of a front, not as a direct fish factor: studies have not shown a direct effect.

## App API
The pipeline also writes a small versioned API under `api/v1/` (published on the `data` branch): `index.json`, one JSON file per
fish, ready-to-draw heat overlay PNGs, the fish pictures, no-fishing areas and the Gulf Stream edge. See `docs/seabound-api.md`
for the contract, hosting advice and what is deliberately left out (legal sizes and bag limits), and `docs/seabound_client.dart`
for an untested Flutter starting point (`pipeline/api.py` builds the files; `tests/test_api.py` checks the contract).

## Currents and the Gulf Stream edge
Near-surface coastal currents now use NOAA/NESDIS HF Radar's near-real-time hourly 2 km product (`ucsdHfrE2`), requested
only over the configured South Florida window. Eastward and northward velocity components are `water_u` and `water_v`
in m/s. Valid HF Radar vectors are used as the near-surface current observations. NOAA CoastWatch satellite
altimetry (`nesdisSSH1day`, daily, 25 km, `ugos`/`vgos`) may fill radar gaps only when its timestamp is known,
non-future, and no older than 72 hours. Missing, invalid, future-dated, or older altimetry is excluded from current
vectors rather than presented as current conditions. HF Radar has variable coverage; its `hdop`, contributing-radar
and radial-count fields are reported as diagnostics but are not yet hard quality gates. Satellite altimetry remains
the source for the approximate Gulf Stream
inshore-edge line. The edge is the westernmost point in each latitude row where northward flow reaches half the row's
maximum (and at least about 0.8 kn); eddies are not modeled (`pipeline/currents.py`). It is approximate: roughly 20 km,
weaker near shore, and geostrophic flow leaves out wind-driven and tidal currents. Sailfish, wahoo and mahi score a
provisional band around the edge. Each feed's timestamp, freshness, grid coverage and selected/blended source are exposed
in `latest.json` and the app-facing API. The API reports both whole-grid and source-window current coverage so a sparse
coastal radar footprint cannot be hidden by a large regional denominator. Freshness limits are provisional monitoringthresholds, not biological validity limits. If dataset dimensions or variables differ, run `python -m pipeline.check_sources` and update `config/sources.json`.

## Boat conditions
A separate sea-state indicator, not part of any fish score. From the nearest fresh buoy readings (within 80 km, under
3 hours old) it rates wind and waves as Good, Fair, Rough or Dangerous (wind limits 12, 18 and 25 kn; wave limits
about 2, 4 and 6.5 ft; short steep waves count one step rougher; the worse of wind and waves wins). The forecast adds the
strongest wind expected in the next 24 hours. The limits are a rough guide for a typical 20-30 ft boat, not official
advisory levels (`pipeline/seastate.py`). Spots in Rough or Dangerous water get a warning banner. Always check the
National Weather Service marine forecast.

## Icons
Rows, headings and reasons in the popups carry small line icons (wind, tide, depth, size, diet and so on), defined inline
in `web/index.html` (`ICONS`, `ROW_ICON`, `REASON_ICONS`). Reasons get their icon from keywords in the text; a row with an
unknown label (such as a reef's name) gets the anchor.

## Fish pictures
Each popup shows a transparent picture above the fish name, read from `web/fish/<species id>.png`. These are
placeholder illustrations (drawn by `tools/make_fish_art.py`, sources in `tools/fish-svg/`). To use a real photo,
replace the PNG with one of the same name (transparent background, cropped tight to the fish, facing left looks
best), then in `data/species/<id>.json` set `image.kind` to `"photo"` and fill in `image.credit` and `image.license`
so the popup credits it. Only use images you have the right to show (public domain, or a license you can credit).
NOAA Fisheries species pages and Wikimedia Commons are good places to look; FWC species illustrations are copyrighted.
A bad or missing picture never stops the data run; the popup just shows a short note instead.

## Snook (site model)
Snook live along inlets, passes and shorelines, which a 2 km grid cannot show. Snook is therefore scored by
site: the inlets in `config/places.json`. Each site is scored from the nearest buoy's water temperature (a hard
stop below the cold limit), NOAA CO-OPS tide predictions (`config/tides.json`), computed sunrise/sunset, and
spawning season. Tide and light weights are angler guidance, so confidence is capped at Low. Not yet included:
mangrove shorelines, bridges, docks, salinity, cold-front detection.

## No-fishing areas
Boundaries come from NOAA's National MPA Center MPA Inventory (2023 edition), filtered to sites whose Fishing
Restrictions text says recreational fishing is prohibited. Fish areas that are at least half inside one are never
recommended; areas that overlap one are flagged; every popup says whether the check ran. Not covered: fishery
management areas, seasonal closures, port and security zones, and anything newer than the 2023 edition.
Always confirm with FWC, NOAA Sanctuaries or the National Park Service.

## Output
- `fish.json`: species status, areas (point, polygon, score, reasons, location facts); read by `web/`
- `heat.json`: each map-based fish's full score grid (one byte per cell), painted by the map as a smooth heat layer
- `closures.json`: no-fishing area outlines and details, drawn in red on the map
- `latest.json`: buoy readings and satellite scene summaries


## Source freshness and prediction diagnostics

Dynamic ERDDAP inputs (sea-surface temperature, chlorophyll, NOAA HF Radar currents and satellite-altimetry Gulf Stream-edge support) publish their observation timestamps, calculated ages, and source-specific freshness statuses in `latest.json` and the app-facing API index. Statuses are `fresh`, `delayed`, `stale`, `unknown`, or `future`; a missing or unparseable timestamp is never treated as fresh. The chlorophyll summary freshness uses the primary scene timestamp when no aggregate timestamp is supplied; primary and gap-filled scene ages remain separately available when reported. The initial warning/stale thresholds in `config/sources.json` are provisional operational monitoring limits for daily products, not scientific validity limits or fish-presence probabilities. They should be tuned from recorded source latency before being used to exclude data from scoring. A delayed or stale input degrades pipeline health but does not silently erase a completed prediction refresh.


### ERDDAP source failover and failed-refresh semantics

The required MUR SST grid (`jplMURSST41`) is requested from NOAA CoastWatch ERDDAP first, then retried against NOAA's `upwell.pfeg.noaa.gov/erddap` mirror for the same dataset. This is host failover, not a change of scientific product. Failure at both hosts still blocks prediction refresh; no unvalidated SST product is substituted.

When SST cannot load, downstream layers are marked `not_attempted`. HF Radar is not considered tested unless its request actually starts. The published `latest.json` reports the current refresh, while `api/v1/index.json` and prediction files remain the last-known-good snapshot after a failed refresh. `api/v1/refresh.json` reports current-run health and the timestamp of the prediction snapshot being served.


The selected SST ERDDAP host is exposed as `source_endpoint` in `latest.json` and `data_quality.layers.sst`, making primary-versus-mirror selection auditable after each production refresh.


Named-site model limitations and evidence gaps are tracked in [the 2026-11-15 site-model triage](docs/SITE_MODEL_TRIAGE_2026-11-15.md).


## Species evidence review status (2026-11-17)

The source-by-source evidence review now covers all 130 species profiles. Final validation: 307 tests passed; 130 profiles parsed and structurally valid; 0 JSON errors and 0 model-compatibility issues. The evidence audit reports 68 elevated, 61 partial, and 1 documented profile. These are evidence-quality categories, not runtime-health states.

See [the full species evidence audit](docs/SPECIES_EVIDENCE_AUDIT_2026-11-17.md) for source-by-source findings, open taxonomy/region questions, and the next model-rebuild priorities. No biological values, model weights, gates, scoring, or runtime behavior were changed during this review.


## Controlled model-rebuild planning

See [the Phase 0 model-rebuild plan](docs/MODEL_REBUILD_PLAN_2026-11-17.md). The first audit found 25 grid profiles without latitude restrictions. Taxonomic metadata has been normalized for Eastern North Pacific opah and Dungeness crab; Southern flounder and White sturgeon remain explicit regional/ecological scope decisions. No scoring or numeric model changes were made.

## South Florida shadow-model research (2026-12-07)

The Bonefish research-only shadow observations are implemented and verified in the live data/latest.json publication for all 15 South Florida pilot sites. See [Bonefish shadow observations](docs/BONEFISH_SHADOW_OBSERVATIONS_2026-12-04.md) and the [Permit network geometry source audit](docs/PERMIT_NETWORK_GEOMETRY_SOURCE_AUDIT_2026-12-07.md). Permit remains a seasonal habitat-network research model; no offshore aggregation coordinates have been added without authoritative evidence. Shadow outputs do not feed production scoring, eligibility, confidence, rankings, or catch-probability claims.

## Permit seasonal habitat-network research (2026-12-07)

The active Permit research track now includes a research-only FWC Unified Reef Map v2.2 Level 1 inventory over the published USGS Florida Reef Tract lidar coverage envelope, plus a read-only USGS lidar metadata/archive-header audit. The existing manual Biscayne GIS audit workflow runs both and uploads their artifacts. These outputs define habitat sampling context only: they do not identify Permit aggregation sites or establish reef-to-flat movement. See [Permit network geometry source audit](docs/PERMIT_NETWORK_GEOMETRY_SOURCE_AUDIT_2026-12-07.md). No production model inputs or predictions are changed.


## 2026-12-08 | Production refresh blocker: required MUR SST ERDDAP access denied

The published `data/latest.json` snapshot generated at 2026-12-08 16:34:13 UTC reports `pipeline_health.status=failed` and `prediction_refreshed=false`. The required `jplMURSST41` SST grid request returned HTTP 403 from both configured ERDDAP hosts (`coastwatch.pfeg.noaa.gov` and `upwell.pfeg.noaa.gov`); the response explicitly says the runner IP is on the ERDDAP request blacklist. The existing host failover was exercised, so this is not simply a missing mirror configuration. The pipeline correctly preserved the last published predictions and published diagnostics rather than replacing them with a failed refresh.

The current workflow requests a broad North America grid (15–60°N, 138–50°W) hourly, with 5-cell stride. NOAA's response mentions frequent, identical, concurrent, or invalid requests as possible blacklist causes, but the precise trigger is not established. Do not claim the request cadence is definitively the cause.

Next operational gate: run the existing manual-only `Diagnose SST ERDDAP access` workflow (`.github/workflows/diagnose-sst.yml`) to compare metadata, a small South Florida request, and the exact production-size request against both hosts. Then either request NOAA removal of the GitHub runner IP from the blacklist (the ERDDAP response lists `erd.data@noaa.gov`) or evaluate a scientifically equivalent alternative SST source through a separate research/validation step. Do not substitute Copernicus bottom-temperature data for MUR surface SST, alter source endpoints, change request bounds/cadence, or weaken the required-SST health gate without explicit approval and evidence. The current published predictions are last-known-good, not a fresh successful prediction cycle.

Repository architecture check: GitHub currently lists exactly two branches, `main` and `data`. Keep `main` authoritative for code/config/tests and `data` as generated JSON/API publication only.


## Unified coastal fishing access and all-environment species coverage

LUPITA is designed as one connected species system across beach/surf, shoreline, piers, fishing bridges, jetties, inlets, flats, bays, reefs and offshore environments. Coastal access is represented as a linked spatial evidence layer, not a separate shore-only species catalog. The same canonical species profiles remain available across the whole map; access filters affect which opportunities are reachable, not which species exist.

Research-only source inventory and acceptance rules: [Coastal fishing access research plan](docs/coastal-fishing-access-research-plan-2026-12.md) and `data/spatial/coastal-fishing-access-sources.json`. Official discovery sources include the [FWC Fishing Pier Finder](https://myfwc.com/research/gis/fisheries/), [Florida DEP Coastal Access Guide](https://floridadep.gov/rcp/coastal-access-guide/content/florida-coastal-access-guide), [FWC Where to Saltwater Fish](https://myfwc.com/fishing/saltwater/outreach/wheretofish/), and [FWC Boating and Angling Guides](https://myfwc.com/research/gis/boating-guides/).
Public beach access is not automatically permission to fish. Access, legal permission, ecological habitat, species observations and model predictions remain distinct evidence types. The initial milestone does not alter production scoring, species profiles, predictions, APIs, map behavior or generated exports.


### Coastal fishing access implementation update | 2026-12-08

The first South Florida candidate inventory and DEP inlet extraction path are now implemented on `main`:
- `data/spatial/research/coastal_fishing/fwc_south_florida_destination_candidates.json` records 16 named FWC Miami-Dade, Broward and Palm Beach fishing destinations without invented coordinates or site-level species claims. FWC's Miami-Dade/Broward and Palm Beach species/season/habitat guidance is retained at regional scope.
- `scripts/audit_dep_coastal_inlets.py` extracts the official FDEP Coastal Inlet Management point layer, preserving source IDs/attributes and validating WGS84 point geometry.
- `.github/workflows/coastal-inlet-audit.yml` runs focused tests on relevant pushes to `main`; manual dispatch performs the source extraction and uploads a research artifact. The extraction has not yet been run, so no inlet feature count or downloaded geometry is claimed.
- `tests/test_dep_coastal_inlets.py` tests geometry validation and the no-inference rules for candidate destinations.

The FWC destination list is regional guidance, not site-specific catch evidence. The DEP inlet-management points are not fishing access or fish-presence evidence. Production species profiles, scoring, prediction behavior, API output and `data` exports remain unchanged.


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


Coastal access validation: the focused coastal source audit tests and full Python CI passed on 2026-12-08 (full CI run [#745](https://github.com/markeetox/LUPITA/actions/runs/48161922966)). The manual FDEP inlet extraction completed successfully: 24 management-reference points were validated and reviewed. These points are not fishing-access or fish-presence evidence.


## 2026-12-08 | FDEP coastal inlet extraction reviewed

Manually dispatched [Coastal inlet source audit run #13](https://github.com/markeetox/LUPITA/actions/runs/48162602147) on `main` at `ff9dc407c88b7d19196c28aceba2b417f5777dbb`. The workflow completed successfully; all 15 focused tests passed, the extraction completed, and artifact `coastal-inlet-research` (ID `16220305187`) was uploaded.

The artifact contains 24 DEP Coastal Inlet Management reference points in one page. Source metadata and all source OBJECTIDs were retained; all 24 features passed Point-geometry, source-ID and WGS84 coordinate checks. County counts: Collier 8, Lee 5, Dade 4, Palm Beach 4, Broward 2 and Martin 1. Management attributes: 18 `Yes`, 6 `No`.

The requested county list in the report is descriptive metadata; the actual extraction is an envelope query, not a county-filtered query. The envelope therefore returns Collier, Lee and Martin records as well. No Monroe County feature was returned. Miami-Dade is labelled `Dade` in the DEP source. The four Dade points are Bakers Haulover Inlet, Government Cut, Norris Cut and Bear Cut; Broward points are Hillsboro Inlet and Port Everglades Entrance.

These are DEP inlet-management reference points only. They do not establish public access, fishing permission, safe access, navigation boundaries, habitat suitability, fish presence or connectivity. Keep the artifact research-only and do not feed it to production scoring or predictions.

Next: inspect the FWC Florida Fishing Pier Finder's ArcGIS item and operational service/layer schema, then extract South Florida fishing structures with original IDs and attributes. The DEP Coastal Access Guide layer has now been extracted (644 beach-access points) and reviewed; it supplies access context, not a complete pier inventory or fishing permission. Cross-check candidates with current managing-authority rules before any access record is promoted.




## 2026-12-08 | Full CI revalidated after coastal candidate test correction

The earlier Python CI run [#746](https://github.com/markeetox/LUPITA/actions/runs/48161597355) failed during test collection because of a malformed newline in a newly edited test. The follow-up correction was validated by Python CI [#747](https://github.com/markeetox/LUPITA/actions/runs/48161757169) and [#748](https://github.com/markeetox/LUPITA/actions/runs/48161922966). Latest full CI #748 passed: **442 tests passed, 0 failed, 115 warnings**; JavaScript syntax checks, species profile audit and artifact upload also completed. The #746 failure is superseded; current test file on `main` is syntactically valid.



## South Florida coastal access research | 2026-12-09

The DEP Coastal Inlet Management layer has been extracted and reviewed (24 source points: 18 managed, 6 unmanaged). The DEP Public Beach Access Sites layer returned 644 reference points: 515 across Miami-Dade, Broward, Palm Beach and Monroe, plus 129 neighboring-county records returned by the spatial envelope. `FISHING_PIER=Yes` appears on 23 records total (20 in the four core counties), but most records have blank/unspecified values, so this is not a complete pier inventory. The two layers are distinct: inlet-management points describe DEP management context, while beach-access points describe public access and amenities. Neither establishes fishing permission or fish presence. The extraction artifact is linked in [workflow #48313031245](https://github.com/markeetox/LUPITA/actions/runs/48313031245). See [Coastal Fishing Access Research Plan](docs/coastal-fishing-access-research-plan-2026-12.md), [Project Status](docs/PROJECT_STATUS.md), and [Progress Log](docs/PROGRESS_LOG.md).


## FWC Fishing Pier Finder service discovery | 2026-12-09

The official FWC Web AppBuilder item has been identified, but its raw ArcGIS item data could not be inspected through the direct research interface. To avoid guessing at a service URL, `scripts/audit_fwc_pier_finder.py` now resolves the app item, linked web map, operational layer URLs and layer schemas on a GitHub Actions runner. The manual [Coastal access source audit workflow](https://github.com/markeetox/LUPITA/actions/workflows/coastal-inlet-audit.yml) runs focused tests and uploads a separate FWC service-audit JSON report. No fishing features are downloaded by this discovery step. The next step is to manually dispatch the workflow and inspect its artifact before designing a bounded South Florida extraction.


## FWC Pier Finder service resolved | 2026-12-09

Manual workflow [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904) successfully resolved the official FWC app to web map `8460570c0aa04dfb85e31499e2fd0626` and one point FeatureServer layer: [Fishing Piers, Jetties, and Bridges](https://services2.arcgis.com/z6TmTIyYXEYhuNM0/arcgis/rest/services/Fishing_Piers_Jetties_and_Bridges_Public/FeatureServer/0). The schema includes source coordinates, county, structure type, water body, managing entity, hours, fees, condition, accessibility, amenities, visit date and feature-verification fields. A bounded South Florida extractor now discovers the source's actual county values and queries only the target county set. Its tests and workflow integration are on `main`; feature extraction is pending the next manual dispatch. No feature records have yet been downloaded or promoted.


The service-discovery artifact was reviewed in workflow [#48319311904](https://github.com/markeetox/LUPITA/actions/runs/48319311904). The FWC layer is now resolved and a bounded South Florida extractor is integrated into the manual workflow. Focused extraction tests passed in [#48319680823](https://github.com/markeetox/LUPITA/actions/runs/48319680823); full Python CI [#754](https://github.com/markeetox/LUPITA/actions/runs/48319664634) passed 468 tests. Feature extraction is the next manual run; no FWC feature records have yet been downloaded or promoted.

## NOAA Yellowtail SEFCRI 2014 identifier reconciliation | 2026-12-11

The recovered research artifact now has a documented source-level identifier review. NOAA defines PSU, SSU/station, and diver replicate roles, but does not define the H/U suffixes found in the 2014 analysis-ready PSU values. The final boatlog has 308 site IDs, matching the 2014 SEFCRI report's 308 sampled sites, while three boatlog IDs (3291, 3313, 3900) have no matching numeric stem in the analysis-ready table. All 1,213 final boatlog `fieldid` values are six characters despite NOAA's five-character metadata description. These discrepancies remain open; no identifiers were normalized and no fish-presence or production conclusions were drawn.

See [the detailed Yellowtail SEFCRI reconciliation note](docs/YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md). The audit remains research-only with no `data` branch export.

## NOAA SEFCRI 2014 raw archive investigation | 2026-12-11

The 2014 accession journal confirms that the full version 3.3 archive contains a RAW_Data/SEFCRI/ directory, although individual raw SEFCRI fish tables are not listed as separate InPort child records. A manual-only workflow now inventories the complete archive and selectively extracts the SEFCRI raw files and fish dictionaries with SHA-256 provenance. This may allow a direct raw-row reconciliation of H/U identifiers and the three unmatched site IDs before contacting NOAA. Its focused push tests passed 4/4 and full Python CI passed 553 tests with 0 failures. The workflow has not yet been manually dispatched. See [the detailed Yellowtail reconciliation note](docs/YELLOWTAIL_SEFCRI_2014_RECONCILIATION_2026-12-10.md).
