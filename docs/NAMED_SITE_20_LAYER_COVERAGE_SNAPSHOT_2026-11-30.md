# Named-site 20-species layer coverage snapshot

**Audit date:** 2026-11-30  
**Prediction snapshot:** 2026-11-29 23:59:34 UTC  
**Main source SHA:** `e998d586618b7a8c9f6736a16cef247a68050496`  
**Data export commit:** `d91052bdb7ffde5deb0c0b70bca47585649da431`  
**Workflow:** [Pull ocean data run 46326192547](https://github.com/markeetox/LUPITA/actions/runs/46326192547)  
**Scope:** Read-only audit of the 20 approved named-site species outputs on the `data` branch. No data files were changed by this audit.

## Executive findings

- All 20 species outputs were present in the snapshot.
- Every returned site had exactly **one active factor**, `sst_c`, and every returned site had **Low** confidence.
- The published `data_coverage: 1.0` is not evidence of complete environmental or habitat coverage. It reflects the only active factor being available. The output still has one factor, not a multi-factor habitat model.
- Across the 20 species, **18 distinct named-site points** appeared in the prediction outputs.
- FWC benthic habitat summaries were available for **8 of those 18 site buffers**. The other 10 are reported as unknown in that FWC layer, not as confirmed absence of habitat.
- The eight mapped buffers are all South Florida sites. The FWC layer is regional and the current configured request window is lat 24–28, lon -83 to -79; it is not a North America-wide benthic habitat layer.
- Current SST was available for every returned site, but source distances vary. Some buoy-derived temperatures are 28–31 km from the named site. A temperature input being present does not make it a site-local observation.

## Per-species output coverage

`Returned sites` is the number of sites included in the published species output after the profile's geographic and site-kind filters. `FWC mapped` counts those returned site buffers with a reported FWC habitat-map coverage percentage.

| Species | Returned sites | FWC mapped buffers | Active factors | Confidence |
|---|---:|---:|---:|---|
| American shad | 7 | 0 | 1 | Low |
| Atlantic croaker | 13 | 8 | 1 | Low |
| Blacktip shark | 11 | 8 | 1 | Low |
| Bluefish | 13 | 8 | 1 | Low |
| Bull shark | 11 | 8 | 1 | Low |
| False albacore | 12 | 8 | 1 | Low |
| Ladyfish | 9 | 8 | 1 | Low |
| Lane snapper | 9 | 8 | 1 | Low |
| Scup | 3 | 0 | 1 | Low |
| Spanish mackerel | 11 | 8 | 1 | Low |
| Spinner shark | 11 | 8 | 1 | Low |
| Spot | 13 | 8 | 1 | Low |
| Spotted seatrout | 13 | 8 | 1 | Low |
| Striped bass | 8 | 0 | 1 | Low |
| Summer flounder | 6 | 0 | 1 | Low |
| Tautog | 4 | 0 | 1 | Low |
| Tripletail | 11 | 8 | 1 | Low |
| Weakfish | 6 | 0 | 1 | Low |
| White grunt | 10 | 8 | 1 | Low |
| Winter flounder | 4 | 0 | 1 | Low |

## Unique named-site buffer results

The following table is deduplicated across the 20 species outputs. Habitat composition is the output's composition among classified mapped cells; the separate coverage column is the fraction of the site buffer with mapped coverage. The top-three composition values are not percentages of the entire buffer.

| Site | FWC mapped coverage | Top reported habitat composition |
|---|---:|---|
| Government Cut | 93% | Soft bottom 57%; hard bottom 19%; seagrass 11% |
| Haulover Inlet | 91% | Soft bottom 78%; seagrass 14%; hard bottom 7% |
| Port Everglades | 48% | Hard bottom 63%; soft bottom 21%; dredged 8% |
| Hillsboro Inlet | 46% | Soft bottom 74%; hard bottom 21%; dredged 5% |
| Bear Cut | 90% | Seagrass 53%; soft bottom 47%; hard bottom 1% |
| Boca Raton Inlet | 63% | Soft bottom 80%; hard bottom 20%; dredged 0% |
| Boynton Inlet | 33% | Soft bottom 92%; dredged 5%; hard bottom 3% |
| Lake Worth Inlet | 53% | Soft bottom 80%; artificial 10%; hard bottom 7% |

The other 10 site buffers in the 18-site output set have no mapped coverage in this FWC layer. This is expected outside the layer's Florida reef-tract footprint and must remain **unknown**, not treated as no reef, no seagrass, or no habitat.

## SST source distances in this snapshot

Each site is currently scored from a single SST input. The unique-site snapshot shows:

- Satellite MUR SST was used for Chesapeake Bay Inlet (2.85 km), Oregon Inlet (2.40 km), San Pedro Harbor Entrance (1.91 km), San Diego Bay Entrance (2.41 km), Tampico Pass (3.28 km), and Halifax Harbor (0.79 km).
- NDBC buoy temperatures were used for the other 12 distinct sites. Nearest buoy distances ranged from 0.98 km at Bear Cut to 30.70 km at Boca Raton Inlet.
- Specific long-distance buoy inputs include Golden Gate Entrance (30.62 km), Humboldt Bay Entrance (30.34 km), Hillsboro Inlet (28.85 km), Boca Raton Inlet (30.70 km), and Lake Worth Inlet (18.13 km).
- The MUR grid timestamp in the snapshot is 2026-11-28 09:00 UTC. At the 2026-11-29 23:59 UTC generation time this was about 39 hours old, and its diagnostics labeled it delayed against the configured 36-hour warning threshold.
- The NDBC readings shown were generally from 2026-11-29 23:00 UTC. The current site output does not have a configured NDBC freshness threshold, so its freshness status is unconfigured.

This is a diagnostic of the existing SST-only pilot, not an approval to change the SST source selection or thresholds.

## FWC layer metadata cross-check

The live FWC Unified Reef Map Level 0 service describes a regional benthic map from Martin County through the Florida Keys to the Dry Tortugas. It is version 2.2, released January 2025, and its Level 0 categories include Coral Reef and Hardbottom, Seagrass, Unconsolidated Sediment, Artificial, and Dredged/Excavated. The configured pipeline query is narrower than the service's overall regional description (lat 24–28, lon -83 to -79).

- Unified Reef Map Level 0 service metadata: https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/10?f=pjson
- Unified Florida Reef Tract Benthic Habitat service metadata: https://gis.myfwc.com/hosting/rest/services/Open_Data/Unified_Florida_Reef_Tract_Benthic_Habitat/MapServer/16?f=pjson

FWC's statewide artificial reef layer metadata reports more than 4,442 deployment locations across 34 of 35 coastal counties, through May 1, 2025. Each point represents a deployment event, so multiple points can refer to deployments at the same reef on different dates. The attributes include depth and relief, making this a potential structure-context source, but it is not equivalent to natural reef mapping and is not currently used by the named-site scorer.

- Artificial reef service metadata: https://gis.myfwc.com/mapping/rest/services/Open_Data/Artificial_Reef_Locations_in_Florida/MapServer/12?f=pjson

## Interpretation and next action

1. The FWC habitat output is already being calculated and displayed. We should not rebuild that functionality. The missing piece is a careful, coverage-aware scoring interface that consumes the existing summaries only when the evidence and site geometry justify it.
2. White Grunt's eight South Florida mapped buffers give us a useful pilot for testing habitat-factor diagnostics, but not yet a calibrated suitability score. Its current inlet sites are still proxies, not purpose-built reef and seagrass habitat locations.
3. Striped Bass outputs confirm that the current generic inlet catalog produces sites outside the FWC region and cannot express riverine spawning/nursery connectivity. Its model scope must be resolved before factor implementation.
4. The next technical step should be a testable site-layer sampling interface that returns value, source, resolution, valid coverage, and explicit unknown status. Start with the existing FWC habitat summary; do not activate it in scoring until the site definitions and validation target are approved.
5. Do not infer that `environmental_data_coverage: 1.0` means complete model coverage. It currently means the sole active SST factor was available.

No species factor, range, ideal, weight, gate, required/active flag, score, confidence, data ingestion, or production output was changed in this audit.
