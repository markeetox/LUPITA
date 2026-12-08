# USGS HabitatClips v2.0 lineage vs FWC URM v2.2 comparison

**Date:** 2026-12-08  
**Repository:** markeetox/LUPITA  
**Source artifact:** GIS audit #169, artifact 16167455643  
**Comparison code:** scripts/compare_usgs_fwc_habitat_versions.py  
**Workflow:** GIS audit #171, run 48090330689 (full rerun pending at time of this report)

## Purpose and scope

This is a research-only spatial comparison between the historical USGS HabitatClips layer, derived from FWC Unified Reef Map v2.0 Class Level 2, and FWC Unified Reef Map v2.2 Level 1. The comparison preserves the five USGS block identifiers, original class labels, and source-version distinction.

The USGS input consists of five block shapefiles in NAD83(2011) / UTM Zone 17N (EPSG:6346). The FWC v2.2 GeoJSON is serialized in geographic coordinates and is reprojected to the USGS analysis CRS before spatial operations.

No geometry repair, snapping, buffering, class normalization, production data writes, or model changes are performed. Invalid geometries are counted and excluded from the baseline overlay.

## Input and geometry validation

| Measure | Result |
|---|---:|
| Historical USGS class-dissolved records | 73 |
| Valid historical records | 51 |
| Invalid historical records | 22 |
| FWC v2.2 Level 1 features | 37,673 |
| Invalid FWC features overall | 96 |
| FWC features intersecting the union of the five USGS block bounding boxes | 27,512 |
| Invalid FWC features inside that comparison footprint | 89 |
| Valid FWC comparison candidates | 27,423 |

All 22 invalid historical records and all 89 invalid FWC candidates are reported as ring self-intersections. Historical invalid records are distributed across 12 original classes. FWC invalid candidates are concentrated in Unconsolidated Sediment (35), Seagrass (Continuous) (27), Seagrass (Discontinuous) (17), with the remainder across other mapped classes.

The five block bounding boxes are used as a broad candidate filter, not as habitat boundaries. The exact historical geometries define the overlay.

## Valid-geometry baseline

The reproducible local calculation against the inspected #169 artifact returned:

- 14,585 candidate geometry-intersection pairs.
- 14,585 positive-area intersection pairs.
- 290.130374 km² summed pairwise intersection area.
- The comparison JSON independently reproduces the preliminary artifact-based baseline.

**Area accounting warning:** this is the sum of intersections for individual historical-feature/FWC-feature pairs. It is not dissolved unique coverage and can double-count where FWC features overlap. It must not be presented as a unique habitat area total. The script records this limitation in its JSON output.

### Historical class area and pairwise intersection

Areas below are square kilometres. The intersection column is pairwise overlay area across all intersecting FWC classes, not a dissolved unique coverage measure.

| Historical ClassLv2 | Valid historical area | Pairwise intersection area |
|---|---:|---:|
| Aggregate Reef | 23.0000 | 22.8679 |
| Colonized Pavement | 14.8275 | 14.8275 |
| Dredged Excavated | 0.7766 | 0.7766 |
| Individual or Aggregated Patch Reef | 21.6648 | 21.6647 |
| Not Classified | 1.3137 | 0.8656 |
| Pavement | 50.8094 | 50.8094 |
| Pavement with Sand Channels | 5.2390 | 5.2390 |
| Pavement with Seagrass | 4.0034 | 4.0034 |
| Reef Rubble | 3.5194 | 3.5194 |
| Reef Rubble with Seagrass | 0.3783 | 0.3783 |
| Scattered Coral or Rock in Unconsolidated Sediment | 3.8607 | 3.8607 |
| Seagrass Continuous | 98.1017 | 13.3966 |
| Seagrass Discontinuous | 116.1134 | 115.9551 |
| Spur and Groove | 7.8915 | 7.8915 |
| Unclassified | 0.8779 | 0.0000 |
| Unconsolidated Sediment | 25.0330 | 24.0745 |

The most important discrepancy is **Seagrass Continuous**: the valid historical geometry covers about 98.10 km², while pairwise intersections with valid FWC v2.2 features classified as intersecting it total about 13.40 km². This is a strong map-version/coverage discrepancy worth investigating, but it does not by itself establish whether habitat changed, was reclassified, was omitted, or was affected by source-map methodology.

Unclassified has only 3.62 × 10⁻⁶ km² summed pairwise intersection (35 tiny sliver pairs), effectively negligible at this reporting scale. This is consistent with its USGS lineage as a footprint-derived category for areas outside the v2.0 source map. It must not be interpreted as habitat absence. Keep it separate from Not Classified.

## Class-label handling

Original labels are retained verbatim. The comparison does not automatically normalize punctuation or infer semantic equivalence. Examples requiring an explicit, documented crosswalk include:

- USGS Seagrass Continuous vs FWC Seagrass (Continuous).
- USGS Seagrass Discontinuous vs FWC Seagrass (Discontinuous).
- USGS Dredged Excavated vs FWC Dredged/Excavated.
- USGS Scattered Coral or Rock in Unconsolidated Sediment vs FWC Scattered Coral/Rock in Unconsolidated Sediment.

The JSON output preserves the full observed class-pair matrix and flags exact label matches only. Exact text equality is not treated as a semantic validation.

## Geometry repair and unique-area gates

No geometry repair was applied in the baseline. Do not repair invalid geometries silently or mix repaired and unrepaired areas.

The FWC invalid candidates are ring self-intersections, and their classes are not evenly distributed. A repair-sensitivity follow-up must be isolated and report, per feature and class:

1. Original validity reason and original geometry area.
2. Repaired geometry type and validity.
3. Absolute and percentage area change.
4. Whether the repair produces multipart or geometry-collection output.
5. Pairwise overlay differences before and after repair.

The repair experiment should be bounded and diagnostic-only. If a feature is computationally pathological, record it as unresolved rather than expanding processing budgets without limit.

A separate unique-area calculation must dissolve/union FWC geometry by original source and class, with overlap accounting and topology validation. Do not infer unique coverage from the current pairwise sum.

## Interpretation boundaries

- Historical USGS records are class-dissolved multipart aggregates, not 73 independent patches.
- FWC v2.2 mapped habitat is not evidence of fish occupancy, Permit aggregation, or fish movement.
- The historical and v2.2 maps are different source versions and products; differences are not automatically ecological change.
- No Permit aggregation nodes, habitat-network edges, suitability scores, probabilities, rankings, or production inputs are created.
- The separate unresolved 2016 lidar vertical-CRS discrepancy is not addressed by this habitat overlay.
- The first conversational preliminary count of 19,706 positive-area pairs was not reproduced by the artifact-based calculation. The corrected baseline is 14,585.

## Next steps

1. GIS audit #171 completed successfully and its comparison artifact was inspected. The output confirms the 14,585-pair baseline and 290.130374 km² pairwise sum.
2. Add a bounded geometry-repair sensitivity diagnostic, with original and repaired area deltas preserved separately.
3. Compute dissolved unique-area coverage by class and source, not only pairwise intersections.
4. Build a documented class crosswalk only after reviewing the exact source definitions/dictionary for each differing label.
5. Investigate the Seagrass Continuous discrepancy against source footprints, class lineage, and the FWC v2.0-to-v2.2 classification changes.

All work remains on main. No production prediction, species profile, NOAA acquisition setting, score, weight, gate, threshold, or data export was changed.

## 2026-12-08 geometry-repair sensitivity implementation

Added a bounded diagnostic to `scripts/compare_usgs_fwc_habitat_versions.py`. It applies Shapely `make_valid` only to an in-memory diagnostic copy of invalid historical and FWC candidate geometries. For each repaired feature it records the original validity reason, original/repaired geometry types, repaired validity/emptiness, original and repaired area, absolute area delta, and percentage delta when the original area is nonzero.

The diagnostic cap is 256 invalid features per source. It then recomputes the pairwise overlay using valid original geometries plus successful repairs, and reports pair count, positive-area pair count, pairwise area, and delta from the unrepaired valid-only baseline. Failed or unsupported repairs are reported rather than silently dropped. This remains a pairwise sensitivity calculation, not dissolved unique coverage or a corrected habitat layer.

Regression coverage includes a bow-tie polygon whose repair changes its area and creates a positive-area overlay, while the unrepaired baseline remains unchanged. Python CI on commit `5fbfd31d2d01454185553df652f1d8e5e1c997df` passed 423 tests, 0 failures, 115 warnings. The full GIS audit for the new diagnostic remains queued behind an earlier GIS audit; no full-artifact sensitivity results are claimed yet.

No source files, production geometries, model parameters, predictions, or data exports were changed.

## 2026-12-08 dissolved unique-area accounting implementation

Added a separate `unique_area_accounting` section to the comparison output. Valid historical geometries are dissolved by original USGS class and then globally unioned. Valid FWC candidates are clipped to the union of the five USGS block bounding boxes, dissolved by original FWC class, and globally unioned. The report separately calculates global historical unique area, FWC unique area within that broad comparison envelope, and their single dissolved common-overlap area.

Per-class outputs report unique area within each class and overlap with the opposite source's global union. A class-pair table reports intersections between dissolved class geometries. These class-specific and class-pair rows are explicitly non-additive across classes where different classes overlap; only the global dissolved common-overlap value is the non-double-counted overlap measure.

Invalid source geometries remain excluded. Geometry repair sensitivity remains separate. FWC clipping uses the union of USGS block bounding boxes, which is a broad envelope rather than an exact lidar footprint polygon. The new regression test uses overlapping polygons to verify that two 10,000 m² features with 5,000 m² overlap dissolve to 15,000 m², and that the pairwise sum is larger than the global unique overlap.

Implementation is committed on `main`; Python CI and the full GIS artifact run for this latest version are pending. No numerical results from the real source layers are claimed yet.

## 2026-12-08 source-definition review: conservative class crosswalk

Reviewed the FWC 2016 Mapping Guide for Partners, the FWC URM v2.0 User Guide, and the official FWC URM v2.2 metadata. The v2.2 metadata defines `ClassLv2` as Unified Classification Level 2, matching the Level 2 field used in this comparison. The v2.2 metadata also warns that comparison across different time periods may be inaccurate because mapping conventions, data collection, and computer processes can differ; it states that URM is not a survey dataset.

The FWC mapping guide explicitly documents scale/MMU sensitivity for patch-reef grouping and seagrass delineation, and notes that hardbottom classes such as pavement, aggregate reef, and patch reef have not always been mapped consistently. It defines continuous seagrass as at least 90% cover and discontinuous seagrass as 10–90% cover. It also defines scattered coral/rock in unconsolidated sediment as primarily sand with scattered small rocks or coral heads below the individual patch-reef mapping threshold.

Conservative crosswalk decisions for the observed label variants:

| Historical USGS HabitatClips label | FWC v2.2 ClassLv2 label | Decision | Basis |
|---|---|---|---|
| Dredged Excavated | Dredged/Excavated | Supported label variant | Same Unified Classification class; punctuation-only label difference |
| Seagrass Continuous | Seagrass (Continuous) | Supported semantic label variant | FWC guide defines continuous seagrass as ≥90% substrate cover |
| Seagrass Discontinuous | Seagrass (Discontinuous) | Supported semantic label variant | FWC guide defines intermittent seagrass as 10–90% cover |
| Scattered Coral or Rock in Unconsolidated Sediment | Scattered Coral/Rock in Unconsolidated Sediment | Supported semantic label variant | FWC guide describes the same sand-dominant habitat with scattered small rocks/coral below individual-patch scale |

These are label/definition crosswalks, not proof that the mapped polygons are spatially or temporally equivalent. They do not remove the need to retain original source, map version, and class labels.

No automatic crosswalk is assigned for `Colonized Pavement`, `Pavement with Seagrass`, `Pavement with Sand Channels`, `Reef Rubble with Seagrass`, or other non-identical classes without a specific source-definition match. In particular, do not collapse `Pavement with Seagrass` into `Pavement`: the FWC guide explains that hardbottom and seagrass dominance can lead to different class assignments and modifiers.

Keep `Unclassified` and `Not Classified` separate. The USGS HabitatClips lineage defines `Unclassified` as areas outside the v2.0 source-map coverage, whereas `Not Classified` represents habitat area lacking a classification. Neither is a habitat type and neither should be used as a fish-absence label.

Sources:
- FWC, *Mapping Guide for Partners of the Florida Reef Tract* (December 2016): https://archive.myfwc.com/Archive/Research/GIS/unifiedreefmap-mappingguide.pdf
- FWC, *Users Guide to the Unified Florida Reef Tract Map, Version 2.0* (December 2016): https://archive.myfwc.com/Archive/Research/GIS/unifiedreefmap-usersguide-version20.pdf
- FWC-FWRI, *Unified Reef Map v2.2* metadata (released January 2025): https://www.arcgis.com/sharing/rest/content/items/6f4c1a90afc84222945874345fb092a2/info/metadata/metadata.xml?format=default&output=html

This crosswalk is research documentation only. It does not alter source attributes, overlay geometry, production habitat layers, Permit evidence, or model behavior.

## 2026-12-08 actual geometry-repair sensitivity results

The geometry-repair experiment was run in **Biscayne Bay GIS audit #48096391177**, artifact **16184583910** (commit `4d878508f6634c561672ecbaf70efd0961693048`). The audit completed successfully and the comparison output reported:

- Baseline valid-only overlay: 14,585 positive-area pairs; 290.130374 km² summed pairwise area.
- Invalid features repaired in diagnostic copies: 22 historical USGS and 89 FWC v2.2 candidates.
- All 111 repaired geometries became valid and non-empty; zero repair failures.
- All 22 historical inputs were MultiPolygons and remained MultiPolygons.
- All 89 FWC inputs were Polygons and remained Polygons.
- Every invalid source geometry was categorized as a ring self-intersection.
- Historical per-feature area deltas were at floating-point scale: net +1.3977 × 10⁻¹² km²; maximum absolute feature delta 8.9407 × 10⁻¹³ km².
- FWC per-feature area deltas were also at floating-point scale: net −1.1317 × 10⁻¹¹ km²; maximum absolute feature delta 9.4771 × 10⁻¹² km².
- Overlay after including all successfully repaired features: 35,033 positive-area pairs; 940.117157 km² summed pairwise area, +649.986783 km² relative to the valid-only baseline.

**Interpretation correction:** the +649.986783 km² difference is not area created by `make_valid`. Individual feature areas were effectively preserved. The larger pairwise total results from admitting previously excluded invalid features into the overlay. Because this is a pairwise sum, it can double-count overlaps and is not a unique habitat area estimate. It does show that excluding the invalid features materially changes the pairwise overlay result. The source geometries remain unchanged, and this sensitivity output is not a corrected truth layer.

The FWC invalid candidates were concentrated in Unconsolidated Sediment (35), Seagrass (Continuous) (27), and Seagrass (Discontinuous) (17). The 22 historical invalid records spanned 12 original classes. These distributions should be retained when interpreting class-specific comparisons.

The latest code now labels this explicitly as a delta from the valid-only baseline and includes per-source area-change summaries. Python CI for the unique-area implementation passed 424 tests; the newest attribution-summary test run and the full latest GIS artifact run are still pending.

## 2026-12-08 unique-area validation and index-alignment correction

A local validation against the inspected GIS #48096391177 source artifact exposed an index-alignment defect in the first unique-area implementation: the clipped GeoSeries was assigned a default RangeIndex to a GeoDataFrame retaining the original, non-contiguous FWC feature indexes. Pandas aligned by index labels, misassigning/dropping clipped geometries. The preliminary 150.88 km² overlap from that first local calculation was invalid and is superseded.

Corrected the GeoSeries construction to preserve `fwc_valid.index` explicitly and added a regression test with non-contiguous FWC indexes `[7, 19]`. The corrected local calculation against the same source artifact now reports:

- Valid historical dissolved unique area: **377.410355 km²**.
- Valid FWC dissolved unique area clipped to the union of the five USGS block bounding boxes: **2,658.825290 km²**.
- Global dissolved common overlap: **290.130364 km²**.
- Existing valid-only pairwise intersection sum: **290.130374 km²**.
- Difference between pairwise sum and dissolved common overlap: **0.000009897 km²** (about 9.9 m², 0.0000034% of the pairwise sum).

The corrected result shows that the baseline pairwise sum is effectively the same as global unique overlap for these inputs; there is no material double-counting at the global comparison scale. The FWC area denominator is clipped to the broad block-bounding-box union, not an exact lidar footprint, so it should not be treated as a comparable habitat-area denominator. The global common overlap is the appropriate non-double-counted comparison metric.

Per-class dissolved intersections reproduce the prior class-level baseline to rounding precision. Seagrass Continuous remains the major discrepancy: 13.396638 km² of its 98.101728 km² historical unique area overlaps the valid FWC union (13.6559%). The full 16×20 dissolved class-pair table is retained in the JSON output by the workflow.

The fixed code and non-contiguous-index regression are committed on `main`. The full GIS artifact run for the corrected implementation is queued; these are local calculations against the previously inspected artifact and will be checked against the workflow-produced JSON before being treated as final.


## 2026-12-08 corrected full-workflow verification: GIS audit #179

The corrected implementation was verified by the completed [Biscayne Bay GIS geometry audit #48101861767](https://github.com/markeetox/LUPITA/actions/runs/48101861767), run number 179, on commit `955b521ac505cd364aff07c4ac3a9a57897b6d82`. The workflow completed successfully. Its review artifact is [biscayne-bay-gis-review, artifact 16187249701](https://github.com/markeetox/LUPITA/actions/runs/48101861767/artifacts/16187249701); the downloaded ZIP was inspected directly, including `artifacts/usgs-frt-habitat-comparison/habitat-v20-v22-comparison.json`.

The workflow-produced JSON confirms the corrected index-preserving calculation:

| Measure | Workflow-verified result |
|---|---:|
| Historical USGS dissolved unique area (valid geometries) | 377.410355 km² |
| FWC v2.2 dissolved unique area inside union of five USGS block bounding boxes | 2,658.825290 km² |
| Global dissolved common overlap (unique, non-double-counted) | 290.130364 km² |
| Valid-only pairwise intersection sum | 290.130374 km² |
| Difference between pairwise sum and global unique overlap | 0.000009897 km², approximately 9.9 m² |
| Positive-area feature-pair intersections | 14,585 |

The pairwise sum is effectively equal to the dissolved global overlap for this input set. The corrected workflow artifact therefore confirms the local calculation and resolves the earlier Pandas index-alignment defect. The FWC unique-area denominator remains a broad block-bounding-box envelope, not an exact lidar-footprint polygon; do not present it as a directly comparable mapped-habitat denominator.

The principal class-level discrepancy is unchanged: historical **Seagrass Continuous** has 98.101728 km² of valid dissolved unique area, of which 13.396638 km² overlaps the valid FWC v2.2 union (13.6559%). This remains a map-version/source-coverage discrepancy, not evidence of ecological change. The workflow retains the full dissolved class-pair matrix in the JSON artifact.

The same artifact independently confirms the repair-sensitivity diagnostic: 22 historical and 89 FWC candidate invalid geometries were repaired successfully in diagnostic copies, with zero failures and only floating-point-scale per-feature area changes. Repaired-inclusive pairwise totals are a separate sensitivity result and must not be substituted for the valid-only unique-area baseline.

**Interpretation boundaries remain unchanged:** invalid source geometries are excluded from the unique-area baseline; class-specific and class-pair areas are not additive across classes; source class labels remain preserved; no fish occupancy, Permit aggregation, movement, suitability, score, probability, ranking, or production input is inferred or created. No production data, species profile, NOAA acquisition setting, prediction, score, weight, gate, or threshold was changed.

The earlier local-only and queued-verification statements in this report are superseded by this completed workflow verification. Python CI #48101861783 had already passed 424 tests, 0 failures, 115 warnings.


## 2026-12-08 source-lineage correction: Seagrass Continuous

The earlier **13.6559%** figure is correct only for the valid-only FWC v2.2 geometry baseline. It is not a complete source-lineage comparison because the baseline deliberately excludes invalid source geometries. A targeted follow-up against the inspected GIS audit #179 artifact identifies one invalid FWC feature that accounts for most of the apparent gap.

### Historical geometry and source footprint

- The historical USGS Seagrass Continuous class is one valid multipart record in **Block03**, with **98.101727708 km²** of dissolved area.
- The record's full area intersects the FWC source-map footprint **Florida Keys NOAA** (footprint OBJECTID 5).
- That footprint records a source date range of **2006–2011** and a **1 acre MMU**.
- The footprint overlap is **98.101727708 km² (100%)** of the historical class geometry.
- The FWC v2.2 feature source label is **Keys NOAA**. The footprint label is **Florida Keys NOAA**. They are retained verbatim; the spatial relationship is documented without silently normalizing the labels.

### FWC v2.2 feature lineage

Within the union of the five USGS block bounding boxes, the FWC candidate set contains **2,578** Seagrass (Continuous) features: **2,551 valid** and **27 invalid**.

The relevant source is Keys NOAA. Its valid FWC continuous-seagrass features intersect the historical geometry in **14 valid features**, with **13.396618148 km²** of dissolved unique overlap.

One additional Keys NOAA feature is invalid:

| Attribute | Value |
|---|---|
| FWC OBJECTID | **27246** |
| Source row index in extracted GeoJSON | 24663 |
| ClassLv0 | Seagrass |
| ClassLv1 / ClassLv2 / ClassLv3 | Seagrass (Continuous) |
| ClassLv4 | Sand, Seagrass (Continuous) |
| Original validity | Ring Self-intersection |
| Original area | 432.449910108 km² |
| Repaired area (diagnostic copy) | 432.449910108 km² |
| Area delta | −9.4771 × 10⁻¹² km² |
| Repaired geometry overlap with historical class | **84.705094341 km²** |

The feature is a Polygon before and after make_valid; the repaired geometry is valid and non-empty. Its area is preserved to floating-point precision. The repaired feature is not evidence that the repair reconstructs the intended ecological boundary; it only makes a bounded overlay sensitivity calculation possible.

### Reconciled overlap accounting

| Measure | Unique overlap |
|---|---:|
| Valid FWC Keys NOAA continuous-seagrass features | 13.396618148 km² |
| Invalid FWC feature after diagnostic repair | 84.705094341 km² |
| Combined valid + repaired diagnostic geometry | **98.101712489 km²** |
| Historical USGS class area | 98.101727708 km² |

The combined diagnostic overlap covers approximately **99.9999845%** of the historical class area. The remaining difference is about **15.2 m²**. Invalid-feature overlap is calculated after temporary repair and dissolved before intersection; it is not added as a raw feature-area sum.

**Interpretation correction:** the previous 13.6559% valid-only result must not be described as evidence that the newer map omitted or lost roughly 86% of this seagrass area. Most of that difference is explained by one invalid FWC v2.2 polygon excluded from the baseline. The historical polygon and the FWC source footprint align spatially, and the source footprint identifies 2006–2011 mapping lineage. The 2025 v2.2 release date is not a new survey date. These records do not establish present-day habitat condition or ecological change.

A repeatable seagrass_source_lineage diagnostic was added to the comparison script. It preserves original FWC source/class fields, reports invalid feature IDs and repair sensitivity separately, and compares source-footprint metadata against the historical class. The GIS workflow now passes the source-footprints GeoJSON into the script. Python CI #733 passed **425 tests, 0 failures, 115 warnings**. Full GIS audit #48112068145 (run #183) completed successfully. The uploaded artifact (ID 16189814826) contains `seagrass_source_lineage` with the expected source-footprint rows and feature-level invalid-geometry attribution. Verified output: 2,578 FWC continuous-seagrass candidates in the comparison envelope (2,551 valid, 27 invalid); 635 `Keys NOAA` candidates (629 valid, 6 invalid); 14 valid `Keys NOAA` features intersect the historical class; their dissolved overlap is 13.396618148 km²; one invalid `Keys NOAA` feature, OBJECTID 27246, contributes 84.705094341 km² after diagnostic repair; combined unique overlap is 98.101712489 km² (99.9999845% of historical area). The Florida Keys NOAA footprint intersects 100% of the historical class. All workflow steps, including candidate validation and artifact upload, succeeded.

No source geometry was modified. No habitat layer, production input, Permit network, species profile, score, probability, ranking, prediction, or NOAA acquisition setting changed.


## 2026-12-08 historical invalid-record lineage diagnostic

Added `historical_invalid_lineage` to the research-only USGS HabitatClips v2.0 vs FWC URM v2.2 comparison output. For each of the 22 invalid historical USGS records, the diagnostic applies `shapely.make_valid` to a temporary copy and records its source row index, USGS block, original class, validity reason, original/repaired geometry types, validity, area delta, FWC feature-intersection count, dissolved overlap by original FWC v2.2 class, and any intersecting FWC source-map footprints.

FWC v2.2 candidate geometries are included when valid or when a temporary repair succeeds. Within each FWC class, overlaps are dissolved before measuring area; valid FWC overlap and repaired-invalid FWC overlap are reported separately. Different FWC classes may overlap, so their areas are not additive. Each historical record is also an independent diagnostic; per-record overlap totals must not be summed as global unique coverage where historical records overlap.

A regression test covers an invalid historical polygon that, after diagnostic repair, intersects both a valid FWC feature and an invalid FWC feature repaired in a separate diagnostic copy, plus a source-map footprint. Python CI run #735 (run ID 48122882236) passed **426 tests, 0 failures**. Full GIS audit #185 has since completed successfully; its artifact was inspected and the full-source findings are documented below.

This output is lineage and comparison diagnostics only. It does not alter source geometries, class labels, production habitat, Permit network evidence, species profiles, scoring, predictions, or data exports.


### Full-source results: invalid historical records (GIS audit #185)

The completed full GIS audit is run **#185** ([run 48122882376](https://github.com/markeetox/LUPITA/actions/runs/48122882376)), head commit `141772f7a594b2f7962d6e3e24f407e2f3baf79d`, artifact **16197772040**. All workflow steps completed successfully, including extraction, comparison, candidate validation, and artifact upload. The artifact's `historical_invalid_lineage` output was downloaded and inspected directly.

All **22/22** invalid historical USGS records were repaired successfully in temporary diagnostic copies. Every original validity reason was Ring Self-intersection; every repaired geometry remained a valid, non-empty MultiPolygon. Maximum absolute area change was **8.94 × 10⁻¹³ km²**; the signed sum of changes across the 22 records was approximately **1.40 × 10⁻¹² km²**. These are floating-point-scale changes, not meaningful area expansion or contraction from repair.

Every repaired historical record intersects at least one FWC v2.2 candidate. Under the conservative class-label crosswalk already documented above, every record has near-complete same-class FWC overlap (approximately 100% at the displayed precision). The result is consistent with the historical geometries being spatially represented in the newer FWC map; it does not establish that either map is an accurate statement of current ecological condition.

| Historical USGS class | Invalid records | Historical area represented (km²) |
|---|---:|---:|
| Aggregate Reef | 1 | 3.676023 |
| Individual or Aggregated Patch Reef | 1 | 2.472100 |
| Pavement | 1 | 19.080717 |
| Pavement with Sand Channels | 2 | 4.831287 |
| Pavement with Seagrass | 1 | 0.951332 |
| Reef Rubble | 1 | 4.242225 |
| Ridge | 1 | 2.516562 |
| Scattered Coral or Rock in Unconsolidated Sediment | 2 | 2.061164 |
| Seagrass Continuous | 4 | 203.971237 |
| Seagrass Discontinuous | 3 | 96.581897 |
| Spur and Groove | 1 | 9.444001 |
| Unconsolidated Sediment | 4 | 213.756145 |
| **Total** | **22** | **563.584689** |

The per-class area column is the sum of the 22 repaired historical feature areas grouped by source class; it is not a dissolved, globally unique area and may double-count overlap between historical records. The diagnostic also shows substantial overlap contributions from FWC features that were themselves invalid and only included after temporary repair. Summed per historical record within matching classes, these repaired-FWC contributions are approximately **161.839 km²** for Seagrass (Continuous), **77.064 km²** for Unconsolidated Sediment, and **5.397 km²** for Seagrass (Discontinuous), with smaller contributions in scattered coral/rock, pavement with seagrass, and pavement. These per-record sums are not global unique coverage and must not be added across historical records.

This is an important qualification to the earlier valid-only comparison: excluding invalid FWC candidates can understate mapped overlap for some historical polygons. It is especially consequential for continuous seagrass and unconsolidated sediment in this audit. The already-documented Seagrass Continuous source-lineage investigation remains valid and is one example of this effect. The result does **not** authorize treating repaired geometries as authoritative habitat boundaries or silently including them in production data.

Source-footprint intersections are retained per record as lineage context. Footprints can overlap one another, and their intersection percentages are not additive. The source footprint records describe mapping lineage and coverage, not fish occupancy, habitat use, or current conditions.

**Verification:** Python CI run #735 (run ID 48122882236) passed **426 tests, 0 failures**. Full GIS audit #185 completed successfully; the artifact output reports 22 invalid historical records and all 22 repaired diagnostic copies valid/non-empty. This supersedes the earlier pending-verification note above.

No source geometries, FWC class labels, production habitat layers, Permit network evidence, species profiles, scoring, predictions, or NOAA acquisition settings were changed.

## 2026-12-08 source-date and mapping-method lineage review

Reviewed the 22 invalid historical USGS records from GIS audit #185 (artifact 16197772040) against the FWC v2.2 Source Map Footprints layer, then reviewed the source-specific FWC/NOAA/NPS/NSU metadata and the FWC 2016 Mapping Guide. This is a provenance review, not a new habitat-condition assessment.

### Source-footprint intersections

The 22 repaired historical records have the following non-exclusive source-footprint intersections. One historical polygon can cross multiple source footprints, so these counts must not be added as if the records belonged to separate source maps.

| FWC source-footprint label | Historical records intersected | Footprint Date_Range | Footprint MinMapUnit |
|---|---:|---|---|
| Florida Keys NOAA | 21 of 22 | 2006–2011 | 1 acre MMU |
| Biscayne Bay NPS | 8 of 22 | 2005–2013 | 0.5 acre MMU |
| Biscayne/Miami-Dade NSU | 5 of 22 | 2002–2009 | 1 acre MMU |
| Marquesas FWC | 5 of 22 | 2006–2011 | 1 acre MMU |
| Broward-Miami NSU | 3 of 22 | 2002–2009 | 1 acre MMU |
| Hawk Channel FWC | 1 of 22 | 2012–2015 | 1 acre MMU |

These are spatial intersections with the current FWC v2.2 source-footprint layer. They do not prove that each historical polygon came exclusively from that provider or that its exact acquisition date equals the footprint Date_Range. The footprint records are broad provenance metadata; some source projects are composites and the footprints overlap.

### Source-specific methods and metadata

- **Florida Keys NOAA:** The footprint lists 2006–2011 and 1 acre. NOAA's source metadata describes a map content period of 2007–2012, IKONOS imagery from 2005–2007 and orthorectified aerial photography from 2009–2010. It describes visual on-screen interpretation, image correction for atmospheric/water-column effects, deglinting and pan-sharpening, digitizing at 1:6,000 or closer, and field checks using tethered video, snorkeling, free-diving or a look box. The detailed metadata gives a 4,047 m² MMU for most features and 625 m² for individual patch reefs. These dates/units differ in scope from the broad footprint fields and are preserved as separate metadata statements.
- **Biscayne Bay NPS:** The footprint lists 2005–2013 and 0.5 acre. The NPS Map Merge metadata describes an inshore PhotoScience map produced in 2009 and an offshore map originally produced by Avineon in 2008, refined by the South Florida/Caribbean Network in 2011. Two accuracy evaluations reported overall accuracy above 80%; the same metadata reports horizontal accuracy of 101–200 m and says feature completeness was not tested. The FWC 2016 Mapping Guide separately summarizes the NPS source as roughly 1 acre with all discernible patch reefs. The differing footprint and partner-guide MMU statements are not silently reconciled.
- **NSU Southeast Florida:** The two intersected NSU footprints each list 2002–2009 and 1 acre. However, the Southeast Florida composite metadata describes a broader 2002–2012 content period, 1:1,000 digitizing and a 0.1 ha MMU for its nearshore product, using 2013 aerial imagery, 2008 Broward lidar and 2009 NOAA bathymetry alongside earlier regional mapping. The FWC v2.0 source inventory also lists separate NSU source datasets (including Broward County 2004, North Miami-Dade 2009 and a Southeast Florida 2015 update). Therefore the broad NSU footprint label is not a unique map-product identifier and its 1-acre attribute should not be treated as a universal MMU for every NSU input.
- **Marquesas FWC:** The footprint lists 2006–2011 and 1 acre. The source metadata identifies IKONOS imagery collected March 4–October 7, 2006, interpreted in a two-phase process and field-calibrated using GPS-integrated drop video, snorkeling and SCUBA. The FWC 2016 guide reports about 1 acre for general features and 0.154 acre for patch reefs. The footprint's 1-acre field does not capture that patch-reef exception.
- **Hawk Channel FWC:** The footprint lists 2012–2015 and 1 acre. The source map metadata is dated 2014 and describes photo-interpretation primarily from side-scan sonar (2012/2013), WorldView-2 imagery (2010–2013), NOAA lidar (2012) and aerial photography. It explicitly says accuracy had not been assessed. Its source metadata lists 1 acre MMU and 0.154 acre for patch reefs.

### Why the version comparison needs these caveats

FWC's 2016 Mapping Guide says partner maps vary considerably in source imagery, scale and MMU; these differences create inconsistent linework and classification at map seams. It specifically notes that scale/MMU can change whether seagrass is represented as discontinuous coverage or subdivided into continuous patches and sediment, and that patch-reef delineation can change between individual and aggregated reef classes. It also states that there was no overall accuracy estimate for the entire URM at the time of the guide.

The FWC URM v2.0 metadata says source maps are cross-walked into a Unified Classification, and that overlapping projects are spatially edited to create seamless transitions. Its process history records edits to seams, geometry and classification as new source maps were integrated. Thus a USGS HabitatClips v2.0 class-dissolved polygon is not simply an untouched polygon from one provider. Its spatial intersection with a v2.2 source footprint is evidence of geographic source association, not definitive per-feature provenance.

The FWC v2.2 feature source field and the Source Map Footprints layer use provider labels that are not always identical (for example, the feature source label `Keys NOAA` versus the footprint label `Florida Keys NOAA`). The diagnostic preserves both verbatim and does not infer aliases. Source-specific overlaps, where added by the updated diagnostic, are dissolved within each original source/class pair; overlapping sources/classes can still make the rows non-additive.

### Interpretation

The invalid historical polygons are distributed across multiple source projects and mapping methods, not one uniform survey. Their near-complete same-class overlap with FWC v2.2 after temporary geometry repair is consistent with spatial representation in the newer map, but it does not establish present-day habitat condition, ecological change, or fish use. The source dates are historical image/map provenance, not current observation dates.

References reviewed:
- FWC Mapping Guide for Partners of the Florida Reef Tract (December 2016): https://archive.myfwc.com/Archive/Research/GIS/unifiedreefmap-mappingguide.pdf
- FWC Unified Florida Coral Reef Tract Map v2.0 metadata: https://archive.myfwc.com/Archive/Research/GIS/metadata-urmv20.pdf
- FWC Source Map Footprints layer (v2.2): https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/0
- NOAA Florida Keys benthic map metadata: https://archive.myfwc.com/Archive/Research/GIS/metadata-keys-noaa.pdf
- Biscayne National Park Map Merge metadata: https://archive.myfwc.com/Archive/Research/GIS/metadata-biscaynebay-nps.pdf
- NSU Southeast Florida benthic habitat metadata: https://archive.myfwc.com/Archive/Research/GIS/se-fl-benthic-habitats.pdf
- Marquesas/Quicksands FWC metadata: https://archive.myfwc.com/Archive/Research/GIS/metadata-marquesas-fwc.pdf
- Hawk Channel FWC metadata: https://archive.myfwc.com/Archive/Research/GIS/metadata-hawkchannel-fwc.pdf

No source geometry, habitat classification, production data, Permit network, species profile, score, probability, ranking, prediction or NOAA acquisition setting was changed.


### GIS audit #187 — source/class lineage output verified

The updated diagnostic was verified from successful GIS audit #187 (run ID **48136512120**, code commit `3fcf89f2408a2e2f71af9217f6270f8dec6f0e97`, artifact **16206148006**). The artifact contains all 22 `historical_invalid_lineage` records and the new `fwc_source_class_overlaps` grouping. The source and class names are preserved verbatim from the FWC v2.2 attributes.

Across the 22 independently repaired historical records, source-footprint intersections remain non-exclusive: Florida Keys NOAA 21 records; Biscayne Bay NPS 8; Biscayne/Miami-Dade NSU 5; Marquesas FWC 5; Broward-Miami NSU 3; Hawk Channel FWC 1. These counts match the prior source-footprint review.

The largest source/class overlap sums across the individual historical records are shown below. **These are per-record dissolved overlaps summed across records, not global unique coverage.** Historical records can overlap one another, and source/class geometries can overlap, so these rows must not be added together or interpreted as independent habitat area.

| FWC v2.2 source | FWC v2.2 class | Historical records intersected | Summed overlap (km²) |
|---|---|---:|---:|
| Keys NOAA | Unconsolidated Sediment | 20 | 155.969924 |
| Keys NOAA | Seagrass (Continuous) | 18 | 145.524600 |
| Keys NOAA | Seagrass (Discontinuous) | 18 | 70.237146 |
| Biscayne East NPS | Seagrass (Continuous) | 7 | 46.044126 |
| SE Florida NSU, v2015 | Unconsolidated Sediment | 5 | 32.977351 |
| Keys NOAA | Pavement | 17 | 18.867147 |
| Biscayne East NSU | Unconsolidated Sediment | 5 | 13.878521 |
| Biscayne East NSU | Seagrass (Discontinuous) | 4 | 13.454826 |
| Biscayne East NPS | Unconsolidated Sediment | 7 | 10.566922 |
| Biscayne East NPS | Seagrass (Discontinuous) | 7 | 10.548557 |

The repaired-invalid FWC contribution is particularly notable in the Keys NOAA continuous-seagrass row (116.322638 km² of the per-record sum) and Biscayne East NPS continuous-seagrass row (44.848912 km²). This does not mean those are newly discovered or newly restored habitats; it means the diagnostic overlay can include candidate polygons that the valid-only baseline had excluded due to self-intersection invalidity. The source geometries remain unchanged.

The successful artifact also confirms the bounded USGS TIFF header inspector completed, but its result remains `header_only_ifd_beyond_prefix` for both the 2016 and 2019 BigTIFF members. Their first IFD offsets are about 99% through each uncompressed member, beyond the 4 MiB decompression prefix. No TIFF tags, tile/strip offsets, raster samples, full-member CRC, or complete Deflate64 streams were inspected. This is **not** a successful raster metadata extraction and does not clear the vertical-reference discrepancy already documented.

### Workflow failure classification

GIS audit #186 (run ID **48136478740**) completed with failure because a bounded HTTP Range request for the USGS lidar ZIP timed out while the TIFF header inspector was seeking the end-of-member central-directory metadata. The earlier FWC inventory, USGS archive inventory, sidecar extraction, HabitatClips extraction and v2.0/v2.2 comparison steps had all completed successfully. Artifact upload then transferred the data but failed during GitHub artifact finalization after repeated HTML/non-JSON responses. GIS audit #187 reran the workflow and completed successfully, including artifact upload. Treat #186 as a transient transport/finalization failure, not a geometry comparison or test failure.

No source geometry, habitat classification, production data, Permit network, species profile, score, probability, ranking, prediction, or NOAA acquisition setting changed.

### 2026-12-08 FWC v2.2 provider-label attribution review

A further review of the official FWC v2.2 metadata and Layer 7 REST schema clarifies how to interpret the new source/class groups:

- Layer 7 exposes FIRST_Source, FIRST_ClassLv2, and related unified-class fields. Its metadata says features were dissolved/aggregated by Source, PercentBioCover, ClassLv3, and ClassLv4. The source/class groups are therefore source-labelled, integrated map features, not untouched original provider polygons.
- FWC explicitly states that overlapping or neighboring source maps are edited for consistency and class-crosswalked. The v2.2 metadata warns that cross-period comparisons may be inaccurate because mapping conventions, data collection and processing differ, and that the URM is not a survey dataset.
- The source metadata provides useful parent-source descriptions, but it does not establish an exact one-to-one alias for every FIRST_Source string in the comparison artifact. We retain exact source labels and classify attribution conservatively.

| FWC v2.2 FIRST_Source value | Related source metadata reviewed | What is supported | Attribution limit |
|---|---|---|---|
| SE Florida NSU, v2015 | Southeast Florida Benthic Habitat Update 2015 | Strong title/year correspondence. Composite of recent SE Florida maps and prior work; 1:1,000 mapping scale, 0.1 ha MMU; Photo Science imagery from 2013-03-08, 2008 Broward lidar and 2009 NOAA bathymetry. | The composite includes earlier mapping and later nearshore updates; its title year is not a single acquisition date. |
| Biscayne East NPS | Benthic Habitat East Biscayne National Park Florida 2008 (NPS/Avineon); Biscayne National Park 2005–2013 (NPS) | FWC metadata lists both East Biscayne 2008 and a separate Biscayne National Park 2005–2013 source. The latter includes patch-reef extraction/merging and geometry/class edits at overlaps with North Miami-Dade and NOAA maps. | The metadata does not explicitly map the exact Biscayne East NPS attribute string to one of these citations. Do not collapse the two source records. |
| Biscayne East NSU | Benthic Habitats North Miami-Dade Florida 2009 (NSU); Benthic Habitats Biscayne Bay 2005–2008 (FWC/NPS) | Both are relevant Biscayne-area source records in the v2.2 lineage metadata. The North Miami-Dade record cites visual interpretation of LADS bathymetry and aerial photography. | No exact one-to-one alias from Biscayne East NSU to either citation is stated in the metadata. Preserve as unresolved source-label attribution. |
| Unified Patch Reef Map v1.3 | Unified Florida Patch Reef Map_V14 2016; URM v1.3 process history | FWC describes a 2016 Unified Patch Reef Map assembled from NOAA, NSU, NPS and earlier FWC patch-reef sources, with 14,196 patch reefs, 150 m² MMU and 1:3,000 digitizing scale. | Do not equate the artifact's exact v1.3 source string with the separate V14 2016 title or the overall URM v1.3 release without a direct crosswalk. |
| Keys NOAA | Benthic Habitats of Florida Keys Derived From IKONOS satellite imagery (NOAA/NOS/NCCOS) | Strong provider/product correspondence with the NOAA Florida Keys benthic mapping record already reviewed. | The feature attribute Keys NOAA and footprint attribute Florida Keys NOAA remain distinct strings; spatial association is not an alias rule. |

The metadata also records the 2016 Unified Patch Reef Map as an integration of patch reefs extracted from several NOAA, NSU, NPS and prior FWC maps, followed by edits using newer, higher-resolution imagery. The 2015 SE Florida composite describes nearshore habitat exposure as variable with sediment shifts, beach nourishment and major storms. These are important reasons not to interpret an overlay mismatch as ecological change without source-specific temporal and method controls.

**Next source-lineage gate:** obtain an authoritative crosswalk (or source geodatabase/project metadata) that explicitly maps the exact FIRST_Source strings to their component source records. Until then, keep the source labels verbatim and treat the table above as exact, related, or unresolved attribution as stated. Do not infer that a source-footprint intersection proves which provider polygon supplied a particular edited feature.

References:
- FWC URM v2.2 metadata: https://archive.myfwc.com/archive/Research/GIS/metadataunifiedfloridacoralreefmap_v22.pdf
- FWC Layer 7, Unified Reef Map Level 1: https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/7
- FWC Source Map Footprints layer: https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/0
- FWC Mapping Guide: https://archive.myfwc.com/Archive/Research/GIS/unifiedreefmap-mappingguide.pdf

This is documentation-only. No source labels, geometry, production habitat, Permit network, species profile, scoring, prediction, or NOAA acquisition settings were changed.

### 2026-12-08 BNP detailed source-layer inventory added

The existing research-only FWC inventory now also requests MapServer Layer 3, the Biscayne National Park Detailed Reef Map Level 1 component layer. It preserves the layer's original Source attribute and unified class hierarchy alongside the existing Layer 7 inventory. The Layer 3 service description states that the map combines a 2009 PhotoScience inshore map clipped to the Biscayne National Park boundary with an offshore Avineon map produced in 2008 and refined by the South Florida/Caribbean Network in 2011. It records two accuracy evaluations for the clipped inshore portion, says the offshore portion was clipped but otherwise unmodified, and notes 10 m Douglas-Peucker simplification. The layer is dissolved by Source, PercentBioCover, ClassLv3 and ClassLv4.

This is a separate, overlapping source component and must not be added to Layer 7 feature counts or area. Its purpose is to inspect actual component Source values and help test whether exact source-label aliases can be established for the Biscayne East NPS group. The existence of this layer does not itself prove that the Layer 7 string Biscayne East NPS maps one-to-one to a particular source citation.

Implementation:
- Added bnp_detailed_reef_level_1 to scripts/audit_fwc_permit_reef_habitat.py, requesting Source and FIRST_ClassLv0–FIRST_ClassLv4 from Layer 3.
- Added regression assertions to tests/test_fwc_permit_reef_habitat.py.
- Added the script/test to the existing GIS audit workflow's trigger paths and test command.
- Python CI #740 (run ID 48145607925) passed **427 tests, 0 failures, 115 warnings**. GIS audit #188 (run ID 48145656954) is running; no Layer 3 source counts or feature-level comparisons are claimed until its artifact is downloaded and inspected.

No production habitat, Permit network, species profile, score, prediction, source geometry, or NOAA acquisition setting was changed.


### 2026-12-08 GIS audit #188: BNP component source values verified

GIS audit #188 completed successfully (run ID 48145656954; artifact ID 16210361913; code head 203adaea59dba836521a357b759cad111304fb5b). The research inventory returned 8,506 Layer 3 BNP Detailed Reef Map Level 1 polygons across nine pages: 8,504 Polygon and 2 MultiPolygon features. All returned polygon rings were closed and coordinates passed EPSG:4326 bounds checks. Every feature's raw `Source` value is exactly `Biscayne_NPS` (8,506/8,506). The unified class counts include 5,429 Individual or Aggregated Patch Reef, 973 Seagrass (Discontinuous), 897 Unconsolidated Sediment, 507 Pavement, 308 Seagrass (Continuous), 133 Aggregate Reef, 102 Scattered Coral/Rock in Unconsolidated Sediment, 71 Reef Rubble, 50 Pavement with Sand Channels, 30 Spur and Groove, and 6 Artificial.

This is useful source-component evidence, but it does not establish an exact alias between Layer 3's `Biscayne_NPS` and Layer 7's `Biscayne East NPS`: the strings differ, and Layer 3 is a separate detailed component view with overlap/integration edits. Preserve both verbatim; classify the relationship as related by documented BNP source lineage, exact attribute alias unresolved. Do not add Layer 3 counts or areas to Layer 7 totals. Layer 3 is habitat mapping, not Permit occupancy or aggregation evidence.

Python CI #740 passed 427 tests, 0 failures, 115 warnings. GIS audit #188 succeeded. No production habitat, Permit network, species profile, score, prediction, ranking, or NOAA acquisition setting changed.
