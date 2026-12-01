# Longitude eligibility fix: published-output verification

**Date:** 2026-12-01  
**Workflow:** [Pull ocean data run 46715081697](https://github.com/markeetox/LUPITA/actions/runs/46715081697)  
**Published data commit:** `7dcdd8f` on `data`  
**Code revision used:** `88b63d0979e6acc1685720489eefd882201f55c0` on `main`

## Result

**The longitude eligibility fix is confirmed in the published predictions.** The refreshed `fish.json` contains zero spots outside their species' configured latitude or longitude ranges.

The comparison used the previous `data` branch snapshot at commit `144ced2` (generated 2026-11-30 21:16:06 UTC) and the new snapshot (generated 2026-12-01 18:29:10 UTC). Each published spot's `coords` was checked against the corresponding species entry's `lat_range` and `lon_range`.

| Measure | Previous snapshot | New snapshot |
|---|---:|---:|
| Total published spots | 942 | 870 |
| Named-site spots | 254 | 199 |
| Grid spots | 688 | 671 |
| Spots outside configured latitude range | 0 | 0 |
| Spots outside configured longitude range | **52** | **0** |
| Species with out-of-range spots | 18 | **0** |

All 52 invalid records were longitude violations; none violated latitude bounds. They affected 18 species:

| Species | Out-of-range rows removed |
|---|---:|
| American shad | 5 |
| Atlantic croaker | 3 |
| Blacktip shark | 2 |
| Bluefish | 4 |
| Bull shark | 2 |
| False albacore | 3 |
| Scup | 2 |
| Spanish mackerel | 2 |
| Spinner shark | 2 |
| Spot | 3 |
| Spotted seatrout | 3 |
| Striped bass | 5 |
| Summer flounder | 4 |
| Tautog | 2 |
| Tripletail | 2 |
| Weakfish | 4 |
| White grunt | 1 |
| Winter flounder | 3 |
| **Total** | **52** |

## Interpreting the spot-count change

The total decreased by 72 spots, but the longitude correction accounts for 52 of those removals, not all 72.

- The previous snapshot had 202 named-site spots that were already within the configured ranges. The new snapshot has 199.
- The remaining three-site difference is Bluefish: three previously in-range Bluefish sites did not appear in the new snapshot. This is separate from the longitude filter and should be treated as a prediction/eligibility change between refreshes, not as three additional longitude exclusions.
- Grid spots decreased from 688 to 671. The longitude filter applies to named-site eligibility, not the grid model. Those 17 grid-spot changes are therefore separate between-refresh scoring changes.

Do not attribute every count change to the code fix. Environmental inputs and model outputs can change between snapshots.

## Workflow health

Run 46715081697 completed successfully. Tests, catalog generation, prediction generation, publication, and post-publish health evaluation all completed.

The refresh was **degraded**, not fully healthy: the pipeline reported chlorophyll as stale by 342.5 hours. It reported no critical issues, no recorded errors, and confirmed `prediction_refreshed: true`. The chlorophyll freshness issue remains separate from the longitude fix.

## Scope and safeguards

- Confirmed the production export only; no further scoring changes were made.
- No species ranges, factors, weights, thresholds, habitat rules, NOAA endpoints, or source configurations were changed in this verification.
- The result validates geographic eligibility, not biological suitability or catch probability.
- Low-confidence named-site results remain low confidence. The next model work should continue through the South Florida White Grunt habitat pilot and independent validation, not by turning on unvalidated factors.

## Next step

Treat the longitude filter as verified and move to the planned White Grunt South Florida pilot: audit actual FWC natural reef/hardbottom, artificial reef, seagrass, and sediment geometries; keep adult reef/hardbottom and juvenile nursery use separate; then identify independent occurrence/effort data. Keep the current production factors unchanged until that evidence is reviewed.
