# Coastal structure bulk inventory validation: run 48358322238

**Date:** 2026-12-09  
**Workflow:** [Coastal access source audit #32](https://github.com/markeetox/LUPITA/actions/runs/48358322238)  
**Branch:** `main`  
**Commit:** `2a67be3935c7986416de5b2e6984fea211ce1029`  
**Artifact:** `coastal-access-research` (ID `16311417530`)  
**Artifact SHA-256:** `0d52872a566e05bb33e0d5ea9cc2783cc8d639d430affe29fc83df652290f061`  
**Generated:** `2026-12-09T17:11:16.457531+00:00`  
**Classification:** Research-only. No production export.

## Workflow result

The manual workflow completed successfully. All 22 job steps succeeded, including source extraction, crosswalk generation, verification matrix tests/build, bulk inventory tests/build, and artifact upload.

## Bulk inventory counts

The artifact contains `coastal-structure-bulk-inventory.json` with:

| Source | Record role | Records | Unique source IDs |
|---|---|---:|---:|
| FWC Fishing Pier Finder | Fishing-structure inventory | 133 | 133 |
| DEP Public Beach Access | Public-access reference | 644 | 644 |
| DEP Coastal Inlet Management | Inlet-management reference | 24 | 24 |
| **Total** | | **801** | **801** |

All 801 namespaced record IDs are unique. Each source's inventory ID set exactly matches the source GeoJSON ID set.

## Source preservation checks

The complete embedded `source_feature` for every inventory record was compared with its corresponding input GeoJSON feature. **All 801 source feature objects matched exactly**, including original geometry and every source property.

The source manifest records:
- Input filename and SHA-256.
- Publisher, source URL, source ID field and record role.
- Feature count and unique source ID count.
- FWC source audit metadata, including the extraction timestamp and source-layer identity.

Input hashes:
- FWC: `7a8d19545bcfe39ef0a9650628022e518ee1c26af2c09a89f357aabc7f8f5362`
- DEP public access: `2899093b479d6bd08e0f52978f9df13ba25fc96b911085ba7dd8b9ea30091819`
- DEP inlet management: `2781fbcb6a0edf643d004dceef0626bc329b533625e5977d6bf4fd64d4a4599b`

## Co-location handling

Two exact same-source FWC co-location groups were detected:
- FIDs 85 and 86: Channel Five Fishing Pier - East / West.
- FIDs 168 and 169: Ft. Pierce Fishing Jetty Park / Ft. Pierce Jetty Park.

Both pairs remain separate records. The inventory records the exact shared source coordinates and explicitly labels the relationship as point co-location only. No duplicate identity or same-structure conclusion is made.

## Verification and production-safety checks

All 801 records remain `production_eligible:false`.

- FWC records remain fishing-structure source listings, not verified current fishing opportunities.
- DEP beach-access records remain public-access references, not fishing-permission evidence.
- DEP inlet-management records remain management reference points, not access or fish-presence evidence.
- The verification matrix contains 133 FWC structures, 36 named candidates and 644 DEP public-access references. Every structure and named candidate remains production-ineligible.
- No species-site associations, habitat suitability, catch rates, scores, predictions, source configuration changes or `data` branch exports were created.

## Acceptance result

**Passed:** source counts, unique IDs, complete source-feature preservation, namespaced identity, input hashes, source-role separation, co-location preservation, research-only status, and production-ineligible defaults.

**Not established:** current access at each site, fishing permission for each site, current operating conditions, exact structure footprints/casting positions, species presence, catch probability or same-site identity across different sources.

## Next step

The first bulk ingestion milestone is validated. Next, add further authoritative structure datasets through separate source adapters with source-specific identifiers, schema validation, provenance and preservation tests. Keep research inventory and production fishing opportunities separate. Do not export this artifact to the `data` branch or promote records without a separate evidence review and approval.
