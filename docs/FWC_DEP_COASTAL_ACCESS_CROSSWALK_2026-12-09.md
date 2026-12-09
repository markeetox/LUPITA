# FWC and DEP coastal access spatial crosswalk | 2026-12-09

## Scope and inputs

Reviewed the corrected research artifact from [Coastal access source audit workflow #48328657124](https://github.com/markeetox/LUPITA/actions/runs/48328657124), artifact ID `16295249026`:

- FWC Florida Fishing Pier Finder South Florida subset: 133 point features.
- DEP Public Beach Access Sites: 644 point features.
- Existing FWC named-destination candidate inventory: 36 records, of which 20 Monroe County records have FWC Map It locator coordinates.

All calculations below are spatial proximity checks on source points. They are candidate crosswalks, not proof that two records describe the same structure, access parcel, shoreline, or fishing location.

## Geometry and identity validation

- All 133 FWC features have GeoJSON `Point` geometry with two finite WGS84 coordinates in valid longitude/latitude bounds.
- All 133 source FIDs are present and unique; all 133 names are populated.
- County counts: Broward 19, Collier 6, Lee 23, Martin 12, Miami-Dade 10, Monroe 21, Palm Beach 27, source spelling `Palm beach` 1, St. Lucie 14.
- Structure types: Fishing Pier 106, Fishing Bridge 16, Fishing Jetty 10, Fishing Fingers 1.
- Two exact coordinate pairs are shared by separate records: FIDs 85/86 (Channel Five Fishing Pier - East/West) and 168/169 (Ft. Pierce Fishing Jetty Park/Ft. Pierce Jetty Park). Keep both records; exact co-location does not prove duplication.
- Three records have geometry coordinates that differ from the separate `LonDD`/`LatDD` attributes:
  - FID 709, C. B. Smith Park - West Pier: geometry (-80.318069947, 26.011353764); attributes (-80.315447, 26.010072).
  - FID 714, John Prince Park, South - Square Lake: geometry (-80.081342002, 26.602677421); attributes (-80.0753443711, 26.6163046465).
  - FID 715, John Prince Park, North - PAvillion 3: geometry (-80.080467745, 26.614462119); attributes (-80.0753443711, 26.6163046465).
- Both representations are retained in the artifact. The discrepancy is unresolved; do not choose one representation without a source-level determination.

## FWC points near DEP beach-access points

Using haversine distance between FWC source geometry and the nearest DEP beach-access source geometry:

| Distance threshold | FWC records with a DEP point inside threshold |
|---|---:|
| Under 25 m | 4 |
| Under 50 m | 9 |
| Under 100 m | 15 |
| Under 250 m | 23 |
| Under 500 m | 30 |
| Under 1,000 m | 41 |

Examples of close spatial pairs include Naples Pier / 12th Ave. South-Naples City Pier (about 2 m), South Beach / South Beach access (about 8 m), Deerfield Beach International Pier / International Fishing Pier access (about 8 m), and Anglins Fishing Pier / East Inlet Dr. Public Dock (about 32 m).

These are proximity candidates only. DEP points represent public beach-access references, not surveyed pier footprints or fishing permission. A close pair may be related, nearby but distinct, or simply share a broad access area. Do not merge records or infer legal access from distance.

## Crosswalk against the 20 Monroe FWC named-destination locators

The existing Monroe destination inventory uses FWC detail-page Map It link coordinates, explicitly classified as locator points rather than surveyed structure positions. Comparing those 20 locators with the 21 Monroe County FWC Pier Finder records yielded:

- 8 candidate pairs within 50 m.
- 11 within 100 m.
- 13 within 250 m.
- 15 within 500 m.

Close examples include Park Channel (about 12 m), Ohio-Bahia Honda Channel (about 12 m), Bow Channel (about 35 m), Little Duck-Missouri Channel (about 35 m), and Shark Key (about 47 m).

Several candidate locators do not have a nearby FWC Pier Finder point: Niles Channel and Pine Channel locators are several kilometres from their nearest extracted Monroe record; Sombrero Beach is also several kilometres away. White Street and Spanish Harbor are hundreds of metres from the nearest point. These differences may reflect different feature definitions, source positioning, coverage, or stale locators. They are not grounds to alter either source.

## Source attribute completeness and freshness

Selected FWC fields are sparse: `Pier_Condi` is populated on 10/133 records, `Restrooms` on 34/133, `Fish_Table` on 33/133, and `Handicap_A` on 33/133. Blank values remain unknown, not No. The `Status` field says `Open` on all 133 records, but that does not verify current operating conditions or fishing permission. The source layer description refers to a 2020 dataset; update cadence remains unverified.

## Decision and next gate

1. Preserve the corrected FWC GeoJSON and all original source attributes as a research artifact; do not export it to the `data` branch or production.
2. Resolve the three geometry/attribute discrepancies against the live source and, if possible, the managing authority.
3. Investigate the two co-located record pairs and the Monroe candidate mismatches without deleting or moving records.
4. Verify current public access, fishing permission, hours, fees, closures, accessibility and site-specific restrictions with the managing authority before promoting any record.
5. Keep access evidence separate from species occurrence, habitat suitability, catch evidence and prediction logic.

No species profiles, model weights, scoring gates, predictions, NOAA/source configuration, production APIs or `data` exports were changed.


## Reproducibility

Added `scripts/crosswalk_fwc_dep_coastal_access.py` with focused tests in `tests/test_fwc_dep_coastal_access_crosswalk.py`. The manual Coastal access source audit workflow now runs the crosswalk after the FWC and DEP extractions and includes `fwc-dep-coastal-access-crosswalk.json` in the combined research artifact. The script reports nearest-point distances, threshold counts, Monroe locator comparisons, geometry/attribute discrepancies and exact co-located coordinate groups. It does not merge or modify source records and is explicitly research-only.


## Automated artifact verification | 2026-12-09

The crosswalk was regenerated by manual workflow [#48331788013](https://github.com/markeetox/LUPITA/actions/runs/48331788013), artifact ID `16300550523`, and the generated `fwc-dep-coastal-access-crosswalk.json` was inspected. All 15 workflow steps completed successfully. The generated report contains 133 FWC features and 644 DEP beach-access features. FWC-to-DEP nearest-point counts under 25/50/100/250/500/1,000 m are 4/9/15/23/30/41. The Monroe locator comparison contains 20 candidate locators and 21 Monroe FWC features; counts under 100/250/500 m are 11/13/15. The report preserves the same three geometry-vs-coordinate-attribute discrepancies (FIDs 709, 714, 715) and two exact co-located FID pairs (85/86, 168/169). These results reproduce the prior review. They remain proximity screening only, not same-site, permission, access, or ecological evidence.


## Source-attribute review of unresolved FWC records | 2026-12-09

The downloaded FWC extraction was reviewed at the full-attribute level for FIDs 709, 714, 715, 85, 86, 168 and 169. This is a review of the downloaded source artifact, not a successful live-service re-query; direct access to the ArcGIS query endpoint was unavailable during this pass.

### Geometry versus LonDD/LatDD

| FID | Name | Geometry-to-attribute separation | Additional source context |
|---:|---|---:|---|
| 709 | C. B. Smith Park - West Pier | 298.4 m | Broward County; 900 N Flamingo Rd.; geometry and LonDD/LatDD point to different nearby positions. |
| 714 | John Prince Park, South - Square Lake | 1,628.4 m | Palm Beach County; 4759 South Congress Ave.; geometry is about 1.63 km from the shared LonDD/LatDD position. |
| 715 | John Prince Park, North - PAvillion 3 | 549.0 m | Palm Beach County; 2520 Lake Worth Road; shares the same LonDD/LatDD position as FID 714, while its geometry is elsewhere. |

FID 714 and 715 have different names, addresses and water-body values (Square Lake vs Lake Osborne), but identical LonDD/LatDD attributes. Their geometry points are also distinct. This pattern is consistent with a possible attribute-coordinate copy/reuse issue, but does not establish which coordinate is authoritative. Keep both representations and both records unchanged pending source-owner verification.

### Exact co-location review

- **FIDs 85/86:** “Channel Five Fishing Pier - East” and “Channel Five Fishing Pier - West”. They share the exact same point, address (MM 71 Overseas Hwy), water body, structure type, managing entity (Florida Department of Transportation), and nearly all populated amenity/access attributes. They have distinct FIDs and GlobalIDs. This may represent two sides/segments of one bridge structure represented by one generalized point, or a duplicated point record. Do not merge them without FWC confirmation.
- **FIDs 168/169:** “Ft. Pierce Fishing Jetty Park” and “Ft. Pierce Jetty Park”. They share the exact point, address (Seaway Dr and Ocean Dr.), city, ZIP, county, structure type, management area, hours and most populated attributes. However, FID 168 lists “City of Fort Pierce” as managing entity, while FID 169 lists “City of Fort Worth”. FID 169 also describes the water body as “Fort Pierce Inlet/Atlantic Ocean” while FID 168 says “Fort Pierce Inlet”. The “City of Fort Worth” value looks anomalous in context, but must remain source-preserved and uncorrected until verified. Distinct FIDs/GlobalIDs do not by themselves prove distinct physical facilities.

### Decision

These are now prioritized source-quality review cases, not confirmed duplicate or coordinate-error resolutions. Preserve original values. Do not substitute LonDD/LatDD for GeoJSON geometry or vice versa, and do not merge co-located records. A live source-owner response or independently authoritative site mapping is needed before correction.


## Independent authority cross-check | 2026-12-09

Public-source review was performed for the seven flagged FWC records. This review adds independent context but does not resolve any coordinate or duplicate question strongly enough to edit source records.

### FID 709 | C.B. Smith Park - West Pier

Broward County's official fishing guidance confirms that fishing is permitted from shorelines and piers at C.B. Smith Park, and identifies the park's 80-acre lake as a fishing area: https://www.broward.org/Parks/ThingsToDo. This corroborates the existence of fishing access at the park, but the public guidance does not identify the specific West Pier footprint or publish a pier-level coordinate. It therefore cannot determine whether the FWC GeoJSON geometry or the separate `LonDD`/`LatDD` pair is the better point. The 298.4 m discrepancy remains unresolved.

### FIDs 714 and 715 | John Prince Park

Palm Beach County's official park page confirms four fishing piers at John Prince Park, freshwater fishing, and four designated canoe/kayak access areas on Square Lake: https://discover.pbc.gov/parks/locations/John-Prince.aspx. The county's December 2022 park map identifies Square Lake and Lake Osborne and marks fishing piers as park amenities: https://discover.pbc.gov/parks/Publications/JohnPrinceParkMap.pdf. These official sources confirm the relevant park water bodies and fishing infrastructure, but the accessible map does not provide surveyed coordinates or an unambiguous label-to-coordinate crosswalk for the two named FWC records. A separate non-governmental directory reproduces the FWC names for the four John Prince piers, but says its locations have not been checked on site: https://pierfishingflorida.com/county/palm-beach/.

The identical FWC `LonDD`/`LatDD` pair across two differently named records remains suspicious, but the official material reviewed does not establish which geometry is correct. FID 714's 1,628.4 m and FID 715's 549.0 m geometry/attribute separations remain unresolved. Do not move either point or copy one representation over the other.

### FIDs 85 and 86 | Channel Five Fishing Pier - East/West

FWC's official Florida Keys pier directory lists **Channel Five - West** at US-1 mile marker 71, and its official detail page describes the West fishing pier as adjacent to the US-1 traffic bridge: https://gis.myfwc.com/boating_guides/florida_keys/pages/fishing_piers.html and https://gis.myfwc.com/boating_guides/Florida_Keys/pages/fishing_piers/channel_five_west/index.html. The directory does not list a corresponding East entry. A non-governmental directory does list an East record and explicitly states that its location has not been verified on site: https://pierfishingflorida.com/pier/channel-five-fishing-pier-east/.

The independent official evidence verifies the West feature, but does not independently establish a separate East fishing structure. The FWC Pier Finder's East/West records share one exact point and near-identical attributes. They may describe two sides/segments generalized to one point, or one may be a duplicate/mislabelled feature. This remains unresolved; preserve both FIDs and their original attributes pending FWC confirmation.

### FIDs 168 and 169 | Fort Pierce Jetty Park

The City of Fort Pierce's official community snapshot describes the revitalized Jetty Park as having a fishing jetty popular with local anglers and visitors: https://cityoffortpierce.com/DocumentCenter/View/5881/Fort-Pierce-Community-Snapshot. The City also issued an official 2025 release referring to both Jetty Linear Park and the Jetty Fishing Pier, stating that the City leases the areas and that the U.S. Army Corps of Engineers has jurisdiction under the lease: https://www.cityoffortpierce.com/CivicSend/ViewMessage/Message/265401. A 2025 City Manager report includes a Jetty Park sign bearing the City of Fort Pierce name: https://public.destinyhosted.com/fortpdocs/2025/CCREG/20250707_4229/26090_July_2025_City_Manager%27s_Report_spread.pdf.

This establishes that the named Jetty Park/fishing jetty is a real City-associated fishing destination, while also clarifying that the City leases the area and the Corps retains jurisdiction under the agreement. It does not prove that FIDs 168 and 169 are two separate facilities. Their exact co-location and otherwise similar attributes make a duplicated or alternate-label representation plausible. The FID 169 value `City of Fort Worth` conflicts with the City of Fort Pierce's official materials and appears anomalous, but it remains an uncorrected source attribute until FWC confirms the intended value. Preserve both records and the original manager fields.

### Evidence disposition

| Record group | Independently supported | Still unresolved |
|---|---|---|
| 709 | C.B. Smith Park has fishing piers and shoreline fishing | Exact West Pier point; geometry vs `LonDD`/`LatDD` |
| 714/715 | John Prince Park has four fishing piers; Square Lake and Lake Osborne are park water bodies | Exact pier-to-point mapping; which coordinate representation is authoritative |
| 85/86 | FWC officially documents Channel Five West at MM 71 | Separate East structure; reason for identical coordinates |
| 168/169 | City-associated Jetty Park fishing jetty exists; City leases the area subject to USACE jurisdiction | Whether records are duplicates or alternate facility labels; FID 169 manager value |

No FWC record was changed, merged, deleted, re-geocoded, or promoted. This was a public-source cross-check, not a live ArcGIS feature-service re-query or source-owner confirmation. All coastal access records remain research-only.
