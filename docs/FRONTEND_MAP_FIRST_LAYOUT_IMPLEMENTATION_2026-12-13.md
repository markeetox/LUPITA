# Frontend map-first layout implementation — 2026-12-13

## Why this change was made

The live visual experience did not match the requested map-first design. A green Playwright smoke test had established basic functional behavior, but it did not validate the requested visual layout. Inspection of `web/index.html` confirmed that the detail sheet was still full-width and that named habitat polygons were effectively invisible at a fill opacity of 0.01.

## Implemented on main

- Set a light neutral map-canvas background so a basemap load does not present as a black/empty canvas.
- Added a 12-second initial Positron-style load timeout. If the style has not loaded, the app switches to its existing OpenStreetMap raster fallback and logs the reason.
- Changed the top controls from a full-width panel to a centered, constrained panel with reduced header sizing and spacing. It remains collapsible.
- Changed desktop habitat details to a right-side drawer, constrained to 460 px wide, with the map receiving matching right-side camera padding.
- Changed mobile habitat details to a compact bottom drawer capped around 58 vh (with a 64 vh maximum), preserving scroll within the detail content.
- Changed habitat polygon fills from near-invisible 0.01 opacity to 0.10 and added species-colored dashed outlines.
- Changed the compact fish preview hint to explicitly prefix the named place with `AREA ·`.

## Commits

- `550df16bdfda811e408317a7af14de933d8ccb31` — responsive map-first layout and basemap fallback.
- `1884eca0ead228ef2ceede662630a8df24b5261c` — visible habitat areas and explicit area label.

## Scope and safeguards

No species profiles, model logic, scoring, weights, thresholds, source data, prediction eligibility, or `data` exports were changed. The changes are limited to frontend presentation and map rendering resilience.

## Verification status

The existing live smoke run #49158059161 passed its prior functional checks on desktop and mobile, but it predates these commits and does not validate the new visual changes. A fresh browser run and screenshot review are still required. Do not call the requested visual redesign fully verified until the updated live deployment has been inspected at desktop and mobile sizes.

## Next verification

1. Confirm the deployment includes commit `1884eca0ead228ef2ceede662630a8df24b5261c`.
2. Manually run the existing Frontend live smoke test after deployment; do not dispatch it automatically.
3. Review desktop and mobile screenshots specifically for light basemap rendering, visible habitat polygons, fish/area preview, desktop side drawer, mobile bottom drawer, and compact controls.
4. Fix any remaining visual defects based on screenshots before moving back to species evidence research.
