# South Florida Coastal Access Verification Matrix Run #30

**Date:** 2026-12-09  
**Workflow:** [Coastal access source audit, run #30](https://github.com/markeetox/LUPITA/actions/runs/48343301463)  
**Commit:** `51b345d3fd6da100c211a932376276f825124e37`  
**Artifact:** `coastal-access-research`, ID `16305081169`  
**Generated:** 2026-12-09T16:00:23.408744Z  
**Matrix status:** `research_only`

## Execution result

The manual workflow-dispatch run completed successfully. All 17 substantive workflow steps passed, including dependency installation, focused tests, DEP extraction tests, FWC service discovery and extraction tests, FWC/DEP crosswalk tests, matrix tests, all three source extractions, crosswalk generation, matrix generation and artifact upload.

The artifact ZIP was downloaded and the generated JSON was inspected directly.

## Matrix inventory

| Record class | Count |
|---|---:|
| FWC fishing-structure records | 133 |
| FWC named destination candidates | 36 |
| DEP public beach-access references | 644 |

The artifact also includes 24 DEP Coastal Inlet Management reference points, FWC service metadata, source summaries, source GeoJSON and the FWC/DEP proximity crosswalk.

## Verification contract validated

For all 133 FWC structure records:
- Public access: `unknown`.
- Fishing permission: `unknown_pending_current_authority_check`.
- Current operating status: `unverified_current_conditions`.
- Restrictions and closures: `not_reviewed`.
- Species presence and catch evidence: `not_assessed`.
- Production eligibility: `false`.

For all 36 named destination candidates:
- Public access: `unknown`.
- Fishing permission: `not_verified`.
- Current operating status: `not_verified`.
- Restrictions and closures: `not_reviewed`.
- Production eligibility: `false`.

The matrix contract explicitly preserves these distinctions:
- Public access is not fishing permission.
- Proximity is not same-site identity.
- A source listing is not current operating verification.
- Habitat is not species presence.
- Missing values remain unknown.
- Production eligibility defaults to false.

All 133 FWC structure records and all 36 named candidates have `production_eligible=false`; none is eligible. No score, probability, prediction, catch-rate, or species-profile association fields were introduced in the site records.

## Interpretation and limits

The FWC geometry represents source point locations, not surveyed structure footprints or exact casting positions. DEP records are public beach-access references and amenities, not fishing-permission determinations. The regional FWC named destinations are discovery candidates, not site-specific access, permission or species evidence. Nearest-point relationships remain proximity-screening candidates only.

The matrix does not establish fishing permission, current access conditions, operating hours, fees, closures, species presence, abundance, catch probability or safety. The DEP query is a rectangular geographic envelope and includes adjacent counties returned by the source query; it is not a strict county-boundary filter.

## Disposition

**Accepted as a successful research-only matrix build.** Keep the artifact out of production inputs and the `data` branch. Continue authority-by-authority verification and record evidence, source date and limitations separately for access, permission, operations, restrictions and ecology.

No source geometries or attributes were corrected, merged or deleted. No species profiles, production scoring, weights, thresholds, gates, predictions, API behavior or production eligibility were changed.
