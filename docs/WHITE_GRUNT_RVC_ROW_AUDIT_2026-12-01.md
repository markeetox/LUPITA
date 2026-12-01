# White Grunt NOAA RVC row-level audit

**Audit date:** 2026-12-01  
**Status:** ERDDAP extraction inspected; zero/non-detection semantics remain unvalidated.  
**Purpose:** Describe the extracted South Florida adult reef survey observations without converting uncertain zeros into absences or producing a habitat score.

## Extraction

Source: NOAA NCEI ERDDAP table `CRCP_Reef_Fish_Surveys_Florida`, queried for `Haemulon plumierii` in region `SEFCRI`, 2014–2024.

Artifact inspected: [White Grunt RVC audit run 46703339084](https://github.com/markeetox/LUPITA/actions/runs/46703339084), artifact `15517721870`.

- 5,250 species-query rows.
- 2,066 aggregated sample units (SSUs), keyed by YEAR, MONTH, DAY, PRIMARY_SAMPLE_UNIT, and STATION_NR.
- 944 SSUs contain positive White Grunt NUM values.
- 1,122 SSUs contain only zero White Grunt NUM values. These are **candidate zero-only SSUs**, not validated absences.
- 2,124 zero-valued rows and 3,126 positive-valued rows.
- 2,640 rows have fractional NUM values. NOAA's NUM field is an analysis-ready abundance value; fractional values may reflect replicate averaging and length-bin allocation. The sum 3,876.34 is not a literal fish count.
- Observations span 2014-05-06 through 2024-11-15.
- Survey years in YEAR: 2014, 2016, 2021, 2022, and 2024.
- Coordinates span approximately 25.76163–27.18972° N and 80.15757–79.99380° W.
- Subregions: Broward-Miami, Deerfield, Martin, North Palm Beach, and South Palm Beach.
- Eleven named reef habitat classes plus nine SSUs with an unknown/blank habitat label.

## Sample-unit breakdown

| YEAR | SSUs | Positive SSUs | Zero-only candidate SSUs |
|---|---:|---:|---:|
| 2014 | 605 | 261 | 344 |
| 2016 | 570 | 298 | 272 |
| 2021 | 305 | 70 | 235 |
| 2022 | 299 | 144 | 155 |
| 2024 | 287 | 171 | 116 |
| **Total** | **2,066** | **944** | **1,122** |

These are descriptive counts from the species-filtered ERDDAP extract. Do not use the positive/total ratios as validated occurrence rates until the sampled SSU universe and zero-row semantics are independently verified.

## Habitat breakdown

Counts below are SSUs with at least one row assigned to the habitat class. “Positive” means the aggregated White Grunt NUM for that SSU is greater than zero. Zero-only counts remain provisional.

| Habitat class | SSUs | Positive SSUs |
|---|---:|---:|
| Aggregated Patch Reef Deep | 137 | 47 |
| Colonized Pavement Deep | 64 | 36 |
| Colonized Pavement Shallow | 179 | 98 |
| Deep Ridge Complex | 282 | 69 |
| Linear Reef Inner | 236 | 152 |
| Linear Reef Middle | 272 | 126 |
| Linear Reef Outer | 198 | 83 |
| Patch Reef | 27 | 10 |
| Ridge Deep | 222 | 91 |
| Ridge Shallow | 280 | 163 |
| Spur and Groove | 160 | 65 |
| Unknown/blank | 9 | 4 |

The source habitat labels are survey strata/classes. They are not interchangeable with FWC Unified Reef Map Level 0 classes. A crosswalk must be explicit and retain original labels.

## Data-quality cautions

1. The extracted helper field `sample_year` is inconsistent with the authoritative `YEAR` field: it contains zero and missing values, and 677 rows differ from YEAR. Use the source `YEAR` and `Date_UTC` fields for temporal grouping unless NOAA documents a corrected interpretation.
2. The extract is species-filtered. It is not the complete station universe and cannot establish that every zero-only SSU was sampled with a valid target-species non-detection.
3. Do not treat missing White Grunt rows as zero. Do not infer absence from an SSU missing from this extract.
4. The ERDDAP survey habitat labels and FWC mapped benthic classes have different taxonomies and provenance. Any point-to-polygon overlay is descriptive until source geometry, survey coordinates, and classification levels are reviewed.
5. This dataset covers the SEFCRI reef-tract survey footprint, not all Biscayne Bay estuarine nursery habitat. It is an adult reef/hardbottom validation candidate, not juvenile nursery validation.

## Parent-file zero validation attempt

The artifact from run [46703339084](https://github.com/markeetox/LUPITA/actions/runs/46703339084) includes a parent-validation report with:

- overall status: `failed`;
- successful years: 0;
- failed years: 3 (2014, 2016, 2021);
- failure reason: read timeouts while downloading each official NOAA parent CSV.

The workflow itself concluded successfully because it handled these source failures and uploaded the artifact. That green workflow conclusion does **not** mean the zero validation passed.

A later run [46709459973](https://github.com/markeetox/LUPITA/actions/runs/46709459973) successfully repeated the ERDDAP extraction but failed at the optional legacy-archive URL probe; parent comparison was skipped. Its artifact is extraction-only.

**Conclusion:** all 1,122 zero-only SSUs remain unvalidated. No absence labels, negative training examples, prevalence rates, factor weights, thresholds, or production scores may be derived from them yet.

## Next research steps

1. Resolve the authoritative meaning and source mapping of `sample_year`; retain `YEAR` and `Date_UTC` as separate fields meanwhile.
2. Find a reliable NOAA parent-data distribution path and complete year-specific SSU universe/explicit-zero matching.
3. Inventory the existing FWC natural reef/hardbottom, artificial reef, seagrass, and unconsolidated-sediment geometries with source IDs, map dates, scales, CRS, and coverage metadata.
4. Spatially compare positive White Grunt survey SSUs with the original survey habitat classes and FWC polygons. Keep this as a descriptive overlay, not a score.
5. Preserve adult reef/hardbottom and juvenile nursery research as separate model states.

No species profile, active factor, score, weight, gate, NOAA production endpoint, or published output was changed.
