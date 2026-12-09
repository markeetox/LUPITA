# Coastal structure bulk ingestion v1

**Date:** 2026-12-09  
**Branch:** `main`  
**Status:** Implementation and manual artifact validation passed in workflow [#32](https://github.com/markeetox/LUPITA/actions/runs/48358322238). See [run validation report](COASTAL_STRUCTURE_BULK_INGESTION_RUN_2026-12-09.md).  
**Classification:** Research-only. No production fishing locations are published.

## Purpose

Scale South Florida coastal structure/access discovery without collapsing distinct sources, discarding original attributes, or turning unverified points into recommended fishing opportunities.

The first version consumes the three audited GeoJSON outputs already produced by the coastal source-audit workflow:

| Input | Source identity | Record role |
|---|---|---|
| FWC Fishing Pier Finder | `FID` | Fishing-structure inventory |
| DEP Public Beach Access | `OBJECTID` | Public-access reference |
| DEP Coastal Inlet Management | `OBJECTID` | Inlet-management reference |

These roles are intentionally distinct. A DEP beach-access point is not automatically a fishing structure. A DEP inlet-management point is not an access point. Only the FWC source is treated as a fishing-structure inventory record.

## Output

The builder writes `artifacts/coastal-access-research/coastal-structure-bulk-inventory.json`.

Each record contains:

- A stable namespaced identity (`source_key:source_id`).
- A small normalized view of source name, county, structure type, address and WGS84 point.
- Publisher, source URL, source ID field/value and feature-collection identity.
- The complete original GeoJSON feature, including every source property and its original geometry.
- Review flags for missing source attributes.
- Independent verification fields for access, fishing permission, operating conditions and ecological evidence.
- An explicit `production_eligible: false`.

The source manifest records each input filename, SHA-256 of the exact input bytes, publisher, source URL, identity field, feature count, unique-ID count, and source metadata when supplied by the source artifact.

## Preservation and safety rules

1. Original source feature objects are copied into `source_feature`; normalized fields never replace or rewrite source attributes.
2. Blank source fields remain blank in the preserved feature and normalize to unknown (`null`) in the derived view.
3. Every source record retains its own namespaced identity. No cross-source deduplication or merging occurs.
4. Exact coordinate co-location is reported as a review group, not proof of duplicate identity.
5. Only GeoJSON Point features with finite WGS84 longitude/latitude and unique source IDs are accepted. Invalid or incomplete inputs fail closed.
6. Public access, fishing permission, operating status, restrictions, and species presence remain separate verification dimensions.
7. All records remain research-only and production-ineligible, including FWC fishing-structure records.
8. The builder does not change species profiles, habitat models, prediction scores, production source configuration, API behavior, or the `data` export branch.

## Current limits

- The first adapter set is limited to the three already audited South Florida FWC/DEP sources.
- Input freshness is inherited from the source audit artifacts and recorded in the source manifest when available; the builder does not claim that source attributes are current.
- Point geometry is a source reference point, not a surveyed structure footprint or exact casting position.
- Cross-source proximity remains a candidate relationship only and is handled by the existing FWC/DEP crosswalk.
- This is an ingestion artifact, not a map-serving or production publishing step.

## Validation

Focused tests cover:

- Preservation of all original source properties and feature identity.
- Separation of fishing structures, public access references and inlet-management references.
- Exact-coordinate co-location without merging.
- Rejection of invalid geometry, out-of-range coordinates, missing IDs and duplicate source IDs.
- Blank attributes remaining unknown.
- No path to automatic production promotion.

The push-triggered Coastal access source audit workflow run [#31](https://github.com/markeetox/LUPITA/actions/runs/48357640804) includes the focused tests. Its manual extraction/build/upload steps are reserved for workflow-dispatch runs. After CI passes, manually dispatch the workflow on `main`, then inspect the bulk inventory artifact against the previously verified source counts (133 FWC structures, 644 DEP public-access references, 24 DEP inlet-management references). Counts are expectations to verify, not hard-coded assumptions.

## Next acceptance gate

A successful manual artifact must demonstrate:

- All source records and IDs retained, with no missing or duplicate IDs.
- Exact source properties preserved.
- Source file hashes and audit metadata present.
- Separate record roles.
- Co-location flagged without merging.
- All records production-ineligible.
- No fish presence, permission, catch-rate, score or prediction claims inferred by ingestion.
