# Bonefish shadow observations: first implementation

**Date:** 2026-12-04  
**Branch:** `main`  
**Status:** Research-only implementation; awaiting CI and first live data refresh  
**Species:** Bonefish (*Albula vulpes*)

## Purpose

Publish the first species-specific South Florida shadow observations from the existing 15-site environmental and FWC habitat diagnostics. The output is a raw evidence/measurement inventory, not a suitability model.

The new object is published only at:

`data/live/latest.json → research_diagnostics.bonefish_shadow_observations`

It is not consumed by production scoring, `fish.json`, API v1, heat layers, confidence, eligibility, or rankings.

## Regional context sampling

The earlier local sampler correctly returned unknown when no cell center fell inside a 1.5 km site buffer. The new sampler does not widen that buffer or substitute a distant value into the local measurement.

For SST, primary chlorophyll, and surface-current speed it records the nearest finite grid cell as **regional context**, with:
- observed value and cell-center coordinates;
- distance from the named site;
- supplied/aligned grid spacing on both axes and the derived cell diagonal;
- source dataset, timestamp and layer freshness/status when available;
- a sensitivity comparison at 0.5x, 1.0x and 1.5x the grid-cell diagonal.

The three windows are reported as sensitivity diagnostics only. No one window is selected as a scientific inclusion threshold. Grid spacing is explicitly not called native source resolution. The nearest cell remains regional context even when it is too far away to support a site-scale inference; distance and sensitivity flags expose that limitation.

Chlorophyll uses the primary source grid before alignment when present. Gap-filled/aligned data are identified separately.

## Bonefish dimensions

Each pilot site receives these separate dimensions:

1. **Shallow-flat foraging:** FWC mapped coverage, seagrass coverage and soft-bottom coverage. This is broad descriptive habitat context only. Level 0 soft bottom does not distinguish sand from mud; seagrass coverage does not establish density, patch structure, prey or fish occupancy. Unmapped remains unknown.
2. **Channel/deeper refuge:** raw local depth diagnostic is retained, but the dimension remains `not_established`. A depth summary alone does not demonstrate a connected channel, refuge or fish use. ETOPO resolution and geometry must be validated first.
3. **Spawning movement:** November–May remains a life-history note only. The pilot does not infer a South Florida route, spawning location or offshore connectivity.
4. **Thermal context:** nearest SST is regional context only. It is not a validated South Florida adult preference curve or water-column temperature.
5. **Productivity context:** nearest chlorophyll is regional context only, not a direct prey measurement.
6. **Surface transport context:** nearest surface-current speed is regional context only, not bottom current or a prey-aggregation observation.

## Interpretation safeguards

- No weights, scores, suitability labels, probabilities, rankings, or production consumption.
- No local site buffer expansion.
- No interpolation or nearest-cell substitution into local site summaries.
- Missing or invalid cells remain unknown, never zero or absence.
- Surface SST is not water-column temperature.
- Surface currents are not bottom currents.
- Chlorophyll is not a prey sensor.
- Habitat association, occupancy, feeding, and catch are different targets.

## Next acceptance steps

1. Confirm focused tests and full Python CI.
2. Inspect the next existing Pull Ocean Data publication and verify the new object contains all 15 sites and provenance for each available regional layer.
3. Review distance/window sensitivity by layer and site before interpreting any environmental value.
4. Keep bathymetry/channel refuge unestablished until spatial support is demonstrated.
5. Validate habitat observations against independent, effort-aware observations or telemetry before any calibration discussion.
6. Proceed to Permit only after Bonefish output is reviewed; do not add speculative Permit reef coordinates.

No NOAA endpoint, acquisition setting, production score, factor, weight, gate, threshold, species profile or prediction output was changed.
