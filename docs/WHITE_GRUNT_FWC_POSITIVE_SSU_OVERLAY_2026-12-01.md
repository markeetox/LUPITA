# White Grunt positive-SSU overlay with FWC Unified Reef Map

**Date:** 2026-12-01  
**Status:** Research-only descriptive overlay. Not a suitability model, validation score, or production input.

## Inputs

- White Grunt RVC ERDDAP extraction artifact from workflow run [46703339084](https://github.com/markeetox/LUPITA/actions/runs/46703339084), artifact [15517721870](https://github.com/markeetox/LUPITA/actions/runs/46703339084/artifacts/15517721870).
- FWC South Florida GIS artifact from workflow run [46734439743](https://github.com/markeetox/LUPITA/actions/runs/46734439743), artifact [15534668994](https://github.com/markeetox/LUPITA/actions/runs/46734439743/artifacts/15534668994).
- Canonical spatial layer: FWC Unified Reef Map Level 1, one geometry per feature. Level 0 and reef-detail views have the same 11,487 OBJECTIDs and identical geometry hashes in this extraction; they are not additional independent spatial samples.

## SSU definition and filtering

The ERDDAP extractor defines an SSU using the composite key `PRIMARY_SAMPLE_UNIT`, `STATION_NR`, `Date_UTC`, and `REGION`. The overlay used this exact four-field key. Grouping only by PSU and station would incorrectly collapse repeat surveys across dates and does not reproduce the extractor's 2,066 SSUs.

- Total SSUs: 2,066.
- Positive White Grunt SSUs: 944 (at least one row with `NUM > 0`).
- Zero-only candidate SSUs: 1,122, excluded entirely from this overlay and not treated as absences.
- Positive SSUs with valid coordinates: 944/944.
- Unique coordinate pairs among positive SSUs: 941 (three repeated coordinate pairs across distinct survey SSUs).
- Positive SSUs by authoritative `YEAR`: 2014: 261; 2016: 298; 2021: 70; 2022: 144; 2024: 171.
- `sample_year` was not used. The source `YEAR` and `Date_UTC` fields are authoritative for this analysis.

## Point-in-polygon results

All 944 positive SSUs intersected exactly one FWC Level 1 polygon:

- Matched: 944/944.
- No polygon intersection: 0.
- Multiple polygon intersections: 0.
- Every matched polygon's `FIRST_Source` value was `SE Florida NSU, v2015`.

FWC Level 1 class at the survey coordinate:

| FWC Unified Class Level 1 | Positive SSUs |
|---|---:|
| Aggregate Reef | 393 |
| Ridge | 294 |
| Pavement | 136 |
| Individual or Aggregated Patch Reef | 73 |
| Unconsolidated Sediment | 43 |
| Scattered Coral/Rock in Unconsolidated Sediment | 5 |
| **Total** | **944** |

The original SEFCRI `HABITAT_TYPE` field was retained separately. It was not replaced or cross-walked into FWC classes. The observed cross-tab is:

| SEFCRI survey habitat | Aggregate Reef | Patch Reef | Pavement | Ridge | Scattered Coral/Rock | Sediment |
|---|---:|---:|---:|---:|---:|---:|
| Aggregated Patch Reef Deep | 0 | 45 | 0 | 0 | 0 | 2 |
| Colonized Pavement Deep | 0 | 0 | 30 | 0 | 0 | 6 |
| Colonized Pavement Shallow | 1 | 0 | 89 | 4 | 0 | 4 |
| Deep Ridge Complex | 0 | 0 | 0 | 64 | 0 | 5 |
| Linear Reef Inner | 134 | 4 | 4 | 4 | 3 | 3 |
| Linear Reef Middle | 124 | 0 | 0 | 0 | 0 | 2 |
| Linear Reef Outer | 74 | 2 | 3 | 0 | 0 | 4 |
| Patch Reef | 2 | 7 | 0 | 0 | 0 | 1 |
| Ridge Deep | 2 | 6 | 0 | 72 | 0 | 11 |
| Ridge Shallow | 1 | 0 | 8 | 150 | 1 | 3 |
| Spur and Groove | 55 | 9 | 1 | 0 | 0 | 0 |

*The table abbreviates `Individual or Aggregated Patch Reef` as Patch Reef and `Scattered Coral/Rock in Unconsolidated Sediment` as Scattered Coral/Rock.*

## Interpretation limits and provenance issue

1. This is a positive-only, survey-design-conditioned spatial description. It cannot estimate habitat preference, selection, occupancy probability, prevalence, absence, or suitability because it has no validated non-detection comparison set and no effort-weighted background/control sample.
2. A point falling inside a mapped polygon confirms only the spatial overlay result. It does not independently validate the polygon's ecological classification or mapping accuracy.
3. All positive SSUs are attributed to `SE Florida NSU, v2015`. The exact string is not a source-footprint `Source` value. FWC's Source Map Footprints layer groups several NSU footprint values under the display label `SE Florida NSU (All Maps)`, including `Biscayne/Miami-Dade NSU`, `Broward-Miami NSU`, `Deerfield NSU`, `Martin NSU`, `North Palm Beach NSU`, and `South Palm Beach NSU`. This explains why a generalized polygon source attribution does not exactly match a footprint record. The regional source family is now identified, but an exact per-polygon link to one component footprint is not established by the available attributes.
4. The Unified Reef Map release is v2.2 (January 2025), but component source-map dates vary. Do not interpret the release date as the survey or mapping date of each polygon.
5. Artificial reef deployment points are separate deployment-event records and were not used to classify these positive SSUs or infer current reef condition/occupancy.
6. The 1,122 zero-only candidate SSUs remain excluded from absence labels pending parent SSU validation. Fractional `NUM` values are derived abundance values, not literal fish counts.

## Provenance follow-up: `SE Florida NSU, v2015`

The FWC service metadata and archived source metadata resolve the broad source-family mismatch:

- FWC Unified Reef Map v2.2 Source Map Footprints layer (layer 0) describes footprints of the component benthic maps integrated into the URM. Its legend displays several distinct NSU footprint source values under the common label `SE Florida NSU (All Maps)`: `Biscayne/Miami-Dade NSU`, `Broward-Miami NSU`, `Deerfield NSU`, `Martin NSU`, `North Palm Beach NSU`, and `South Palm Beach NSU`.
- The corresponding archived FWC source metadata identifies `SE_FL_Benthic_Habitats_10Nov2015_PBuni` / `Southeast Florida Benthic Habitat Update 2015`, with Nova Southeastern University as originator. This is a credible regional source-family match for the polygon attribution `SE Florida NSU, v2015`.
- The source metadata describes a combined regional product using previous mapping efforts and updates. It reports a content date range of 2002-06-01 to 2012-12-30 and an extent from Government Cut (Miami-Dade) to Hillsboro Inlet (Broward). It also describes high-resolution mapping at 1:1,000 scale with a 0.1 ha minimum mapping unit, and references 2013 imagery, 2008 Broward LiDAR, and 2009 NOAA bathymetry.
- Metadata fields are not perfectly consistent: the archived record includes a 2013 publication date while the later FWC URM v2.2 source citation lists the update as 2015; its narrative also references later component updates. Therefore, `v2015` is treated as the source-product/version label, not as proof that every polygon was surveyed in 2015.
- The source-footprint layer's regional NSU grouping explains the naming mismatch, but the current polygon attributes and footprint attributes do not provide a verified feature-level crosswalk from each White Grunt match to one specific NSU sub-footprint. Do not assign a more precise local mapping date or footprint than the data support.

**Provenance decision:** regional source family identified; exact component-footprint assignment and per-feature acquisition date remain unresolved. The White Grunt overlay remains descriptive only.

Official references:
- FWC Source Map Footprints layer metadata: https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/0
- FWC Unified Reef Map page and v2.2 citation: https://myfwc.com/research/gis/fisheries/unified-reef-map/
- Archived FWC source metadata: https://archive.myfwc.com/archive/Research/GIS/se-fl-benthic-habitats.pdf
- FWC URM v2.2 metadata source citation: https://archive.myfwc.com/archive/Research/GIS/metadataunifiedfloridacoralreefmap_v22.pdf

## Decision

The overlay is technically complete and provides a useful descriptive alignment check between SEFCRI survey coordinates and the FWC integrated map. It is not independent ecological validation and does not justify changing model factors, scores, weights, thresholds, gates, profiles, or predictions.

## Next steps

1. Validate the source survey's full station universe and parent SSU records before using zero-only candidate SSUs as non-detections.
2. If a defensible comparison set becomes available, design a survey-effort-aware comparison rather than treating positive points alone as preference evidence.
3. Keep this analysis research-only; no production habitat factor is activated.
