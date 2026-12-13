# Frontend live smoke validation — 2026-12-13

## Run and artifact

- Manual workflow: [Frontend live smoke test #49158059161](https://github.com/markeetox/LUPITA/actions/runs/49158059161)
- Artifact: [lupita-frontend-live-smoke](https://github.com/markeetox/LUPITA/actions/runs/49158059161/artifacts/16694538209)
- Deployed target: https://lupita.fuglymon.com
- Branch / tested commit: `main` / `091f2fb8861f53ace905e900afce9c4990021703`
- Conclusion: **success**
- Job: `browser-smoke`, all steps completed
- Artifact SHA-256: `411e7f24ab3b16950e46eb87eaa5c309cea71d45aec8341cb1eaedf9c3631799`

## Automated results

The artifact's `results.json` reports two successful viewport runs and an empty failures array.

| Check | Desktop | Mobile |
|---|---:|---:|
| Species loaded | 130 | 130 |
| Initial region | South Florida | South Florida |
| Spanish mackerel opportunity cards reported by test | 3 | 3 |
| Prediction-time measured context shown | Pass | Pass |
| Map pan refreshes distances | Pass | Pass |
| Opportunity card opens detail sheet | Pass | Pass |
| Gopher rockfish one-area assertion | Pass | Pass |
| Browser test failures | 0 | 0 |

Layout measurements recorded:
- Desktop viewport: 1000 px high; detail sheet max-height 880 px with vertical scrolling.
- Mobile viewport: 844 px high; detail sheet max-height approximately 742.72 px with vertical scrolling.

This verifies the tested browser interactions and responsive overflow behavior. It does not constitute a complete visual, accessibility, ecological-validity, or device/browser compatibility audit.

## Screenshot review and follow-up observations

The screenshots show the species selector, opportunity panel, map, and expanded detail sheet rendering on both viewport classes. The compact map attribution/info control remains visible.

Two content/UI consistency items should be investigated separately before calling the presentation fully polished:

1. **Gopher rockfish status vs opportunity panel:** the desktop screenshot shows the species summary as “1 area today,” while the modeled-opportunities panel says “No modeled areas for the selected species in this region.” The smoke assertion now correctly reflects the one-area summary shown by the live UI, but the two UI statements appear inconsistent. Determine whether they represent different filters/definitions or whether one display is stale. Do not alter ecological model output or scoring just to make the labels agree.
2. **Match percentage vs model confidence wording:** the Spanish mackerel detail screenshot displays “100%” beside “MODEL CONFIDENCE: LOW,” while the explanatory text identifies the percentage as a factor/habitat match rather than catch probability. The detailed input panel says the factor match is 100% and the overall confidence is limited by the number of active model inputs. The underlying distinction is present, but the compact badge may be easy to misread. Consider a presentation-only wording clarification after tracing the exact fields feeding the badge.

These are screenshot-review observations, not automated test failures and not evidence that the ecological model is wrong. No application code, model/scoring, species profiles, source data, or Data exports were changed as part of this validation run.

## Outcome and next work

The corrected Gopher rockfish assertion from the prior failed run is now validated on desktop and mobile. The frontend live smoke workflow is green.

Next: inspect the two presentation/data-label consistency items above in the frontend code and trace their source fields. Keep any proposed correction presentation-only unless separate scientific evidence and explicit approval support a model/data change. After that, resume the planned South Florida species-evidence work; do not restart NOAA acquisition or repeat the completed archive/denominator inventory without a specific new evidence question.
