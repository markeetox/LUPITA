# FWC South Florida habitat source inventory

**Audit date:** 2026-12-01  
**Status:** Source metadata reviewed; bounded feature extraction tooling added; first regional geometry artifact pending.  
**Scope:** Research-only inventory supporting the South Florida White Grunt adult reef/hardbottom validation pilot. This is not a production habitat model.

## Study envelope

The extraction envelope is WGS84:
- Latitude: 25.65–27.30° N
- Longitude: 80.35–79.85° W

It brackets the SEFCRI White Grunt survey extent observed in the current NOAA ERDDAP extract. It is a query envelope, not an ecological region boundary. The survey records themselves remain the authoritative locations for the later point-to-polygon comparison.

## Source inventory

| Dataset | Layer | Geometry | Information retained | Role |
|---|---:|---|---|---|
| Unified Reef Map source footprints | 0 | Polygon | Source, Date_Range, MinMapUnit, Legend | Provenance and map coverage |
| Unified Reef Map Level 0 | 10 | Polygon | Source, zone, UC Levels 0–4 | Broad standardized habitat classes |
| Unified Reef Map Level 1 | 7 | Polygon | Source, zone, UC Levels 0–4 | Detailed habitat and reef classes |
| Unified Reef Map reef-habitat detail | 13 | Polygon | Source, zone, UC Levels 0–4 | Reef-form subset for detailed inspection |
| FWC Artificial Reef Locations | 12 | Point | Name, deployment date, material, depth, relief, jurisdiction, county, location accuracy | Artificial deployment-event context |

### 1. Unified Reef Map v2.2

FWC landing page: https://myfwc.com/research/gis/fisheries/unified-reef-map/  
Project service: https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer

- Release: January 2025.
- Coverage: Martin County through the Florida Keys and Dry Tortugas.
- Projected source coordinate system: NAD 1983 (2011) Florida GDL Albers, WKID 6439.
- Extraction requests output in EPSG:4326.
- FWC describes the map as a regional integration of partner maps and monitoring data. Habitat classes are cross-walked to the Unified Classification; source dates and mapping detail vary by contributor.
- The Level 0 layer has the broad classes Coral Reef and Hardbottom, Seagrass, Unconsolidated Sediment, Artificial, and Dredged/Excavated.
- The Level 1 layer preserves more detail, including patch/aggregate reef, pavement, rubble, scattered coral/rock, ridge, continuous/discontinuous seagrass, unconsolidated sediment, artificial, and dredged/excavated.
- The Level 1 and reef-habitat detail layers are generalized integrated products. The service description reports 10 m Douglas-Peucker simplification. Do not treat them as raw survey footprints or as reef-scale bathymetry.
- Level 0, Level 1, and reef-habitat detail are related views of the same integrated mapping project. Their feature counts must not be added together or treated as independent evidence.

### 2. Source-map footprints (layer 0)

The footprint layer represents the geographic extent of contributing benthic maps. Its fields include:
- `Source`
- `Date_Range`
- `MinMapUnit`
- `Legend`

The current source service lists contributing sources including Biscayne Bay NPS, Biscayne Bay FWC, Broward-Miami NSU, Deerfield NSU, North Palm Beach NSU, South Palm Beach NSU, and other regional mapping projects. A footprint is map coverage provenance, not a habitat polygon and not a bay or subregion boundary.

The `Date_Range` value must be retained per feature. The project-wide January 2025 release date must never be substituted for the source-map collection date.

### 3. Unified Level 0 (layer 10)

The Level 0 class field is `FIRST_ClassLv0`. The five marine/benthic categories exposed by the service are:
- Coral Reef and Hardbottom
- Seagrass
- Unconsolidated Sediment
- Artificial
- Dredged/Excavated

This level is suitable for broad context and mapped-coverage accounting. It cannot distinguish sand from mud, continuous from discontinuous seagrass, or specific reef forms.

### 4. Unified Level 1 (layer 7) and reef detail (layer 13)

The service preserves `FIRST_Source`, `FIRST_Zone_`, and `FIRST_ClassLv0` through `FIRST_ClassLv4`. Level 1 allows a more specific descriptive comparison of positive White Grunt survey points with reef and non-reef habitat classes.

Layer 13 is the reef-habitat view, with classes such as Aggregate Reef, Individual or Aggregated Patch Reef, Ridge, and Spur and Groove. It overlaps the broader Unified Reef Map and is included for inspection, not to inflate habitat counts or add a second independent source vote.

### 5. FWC Artificial Reef Locations (layer 12)

Service: https://gis.myfwc.com/mapping/rest/services/Open_Data/Artificial_Reef_Locations_in_Florida/MapServer/12

FWC item metadata states that the dataset represents deployment events through **May 7, 2026** and reports over 4,548 statewide deployment locations as of that date. Each point represents a deployment event; repeated coordinates on different dates can be separate events.

Available attributes include:
- Deployment identity: `OBJECTID`, `Name`, `Description`
- Deployment timing: `DDate`, `DeployDate`
- Material: `MatCat`, `MatDescrip`
- Structure context: `Depth` (feet), `Relief` (feet), `Tonnage`
- Administrative context: `Jurisdiction`, `Coast`, `County`
- Location: `Long_DD`, `Lat_DD`, `LocAccuracy`
- Edit metadata: `last_edited_date`

**Critical quality caveat:** FWC's item metadata says the dataset is for display purposes, not navigation, and that most reef locations have not been independently confirmed by FWC. These are deployment-event points, not surveyed reef polygons, proof of current structure condition, or proof of fish occupancy. The current production config references the artificial-reef layer through a different service URL path; this research inventory uses the live `mapping/rest` service URL and does not alter production configuration.

## CRS, scale, and geometry handling

- Query output is requested in EPSG:4326 for consistent overlay with the NOAA survey coordinates.
- The Unified Reef Map source metadata reports WKID 6439 (NAD 1983 2011 Florida GDL Albers).
- The Artificial Reef service reports WKID 6439.
- The regional Level 0/1 products are integrated regional mapping products, not uniform-resolution surveys. Source-specific date, mapping method, and scale remain important.
- The inventory script does not request geometry simplification. It preserves the service-returned geometry and validates geometry type and WGS84 coordinate ranges.
- No source feature is dissolved, snapped, buffered, or reclassified by the extraction script.

## Extraction and review artifact

Run the existing **Biscayne Bay GIS geometry audit** workflow manually. It now includes the additional bounded source inventory step and uploads:

- `source_map_footprints.geojson`
- `unified_level_0.geojson`
- `unified_level_1.geojson`
- `reef_habitat_detail.geojson`
- `artificial_reef_deployments.geojson`
- `inventory-summary.json`

The new script is `scripts/audit_fwc_south_florida_habitat_sources.py`; regression checks are in `tests/test_fwc_habitat_source_inventory.py`.

The first artifact review must record:
1. Actual feature counts, geometry types, and class/source distributions.
2. Actual source-footprint date ranges and spatial coverage.
3. Geometry validity and bounds.
4. Which White Grunt positive SSUs intersect which source polygons.
5. The distance from positive SSUs to mapped artificial-reef deployment points, without treating proximity as confirmed reef use.
6. Coverage gaps and cases where survey points fall outside map footprints.

## White Grunt comparison rules

- Start with positive White Grunt sample units from the NOAA ERDDAP extraction.
- Use the authoritative `YEAR`, `Date_UTC`, and survey coordinates; do not use the inconsistent helper `sample_year` field.
- Keep original SEFCRI habitat labels and FWC Unified Classification labels as separate fields. Do not invent a direct crosswalk.
- Point-in-polygon or nearest-feature relationships are descriptive overlays, not a causal habitat preference estimate.
- The 1,122 zero-only candidate SSUs remain unvalidated. They are not absence records and must not be used as negative examples.
- A missing FWC polygon means unmapped/unknown for that layer, not confirmed absence of habitat.
- Artificial reef proximity is a separate context from natural reef/hardbottom classification.
- Do not derive habitat weights, thresholds, suitability scores, or production profile changes from this first overlay.

## Guardrails

No production source URL, species profile, factor, score, weight, gate, threshold, eligibility rule, NOAA endpoint, or API output is changed by this inventory. No source layers are treated as independent if they are derived from the same Unified Reef Map project.
