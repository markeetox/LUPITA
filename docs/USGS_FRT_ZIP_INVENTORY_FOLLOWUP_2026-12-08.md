# USGS Florida Reef Tract ZIP Inventory Follow-up

**Date:** 2026-12-08  
**Repository:** `markeetox/LUPITA`  
**GIS audit:** [Run #47999624399](https://github.com/markeetox/LUPITA/actions/runs/47999624399)  
**Artifact:** `biscayne-bay-gis-review`, ID `16140709043`

## Verified inventory results

The workflow completed successfully. Its ZIP inventory used read-only HTTP Range requests to inspect central directories. The configured limits were 64 MiB per request and 128 MiB cumulative transfer per archive. No large archive member payload was downloaded or extracted during this inventory.

| Archive | Size | Result | Members | Range transfer |
|---|---:|---|---:|---:|
| `HabitatClips.zip` | 22,778,994 bytes | Complete | 43 | 4,677 bytes / 3 requests |
| `2016_2019_LidarFiles.zip` | 3,454,578,636 bytes | Failed at final range | Unknown | 0 bytes / 0 completed requests |
| `2016_2019_ProcessedTINs.zip` | 5,294,985,171 bytes | Complete | 67 | 7,876 bytes / 4 requests |

### LidarFiles failure diagnosis

The improved error reporting exposed the actual failure:

`RangeRequestError: range request bytes 3454578614-3454578635 failed: TimeoutError: The read operation timed out`

The request is for the final 22 bytes of the 3.45 GB archive, where the ZIP end-of-central-directory record is expected. This is an upstream range-request timeout. It is not evidence that the archive is corrupt. The archive's member list remains unknown.

### ProcessedTIN contents discovered

The 67-member central directory describes five block folders:

- `Block01_ProcessedTIN`
- `Block02_ProcessedTIN`
- `Block03_ProcessedTIN`
- `Block04_ProcessedTIN`
- `Block05_ProcessedTIN`

Each block includes small `metadata.xml` and `prj.adf` sidecars, plus large TIN structures such as `tedg.adf`, `tnod.adf`, `tnxy.adf`, and `tnz.adf`. The inventory reports large `tnz.adf` members ranging from roughly 135 MB to 236 MB uncompressed. Their contents have not been downloaded or interpreted.

The central directory confirms that the ProcessedTIN archive is readable through bounded ranges. It does not establish raster pixel size, raster nodata, vertical uncertainty, or that TIN elevations can be used as a current-condition depth surface.

## Next diagnostic: sidecar-only extraction

Added `scripts/extract_usgs_frt_tin_sidecars.py` to read only the five `metadata.xml` and five `prj.adf` sidecars through the existing range reader. The script is restricted to those ten exact paths, refuses sidecars larger than 64 KiB, and caps cumulative transfer at 2 MiB. It does not read the large TIN/elevation members.

Added focused tests in `tests/test_usgs_tin_sidecars.py` and wired the diagnostic into the existing GIS audit workflow. Commits:

- Script: `1b9fc9cebf9a41fd7ef385cc943046667a1055c5`
- Tests: `46c4a2851e37ccd9e1904c856253352e05ddbc78`
- Workflow: `18e92d57972c600556775e0adaf8cbc57566f24c`

At report time, Python CI #700 was still running and GIS audit #148 was queued behind the preceding GIS audit run. Treat sidecar extraction as pending until those checks and the resulting artifact are inspected.

## Research boundaries

- No full archive downloads or large TIN/elevation member extraction.
- No depth values, bathymetric surfaces, or tile footprints admitted to LUPITA.
- No Permit aggregation nodes, network edges, occupancy claims, scores, probabilities, rankings, or production inputs.
- FWC mapped habitat remains habitat context, not proof of Permit use.
- Historical USGS measurements remain historical and spatially partial.
- Production prediction behavior, scoring, thresholds, NOAA endpoints, and acquisition settings remain unchanged.


## Superseding verification: all three ZIP inventories now complete

A subsequent GIS audit, [run #47999628547](https://github.com/markeetox/LUPITA/actions/runs/47999628547), completed successfully and uploaded artifact [16141034105](https://github.com/markeetox/LUPITA/actions/runs/47999628547/artifacts/16141034105). Its inventory JSON was downloaded and inspected.

The earlier LidarFiles final-range timeout was transient. In this later run, **all three central-directory inventories completed**:

| Archive | Members | Range requests | Transferred bytes | Status |
|---|---:|---:|---:|---|
| `HabitatClips.zip` | 43 | 3 | 4,677 | Complete |
| `2016_2019_LidarFiles.zip` | 60 | 3 | 5,390 | Complete |
| `2016_2019_ProcessedTINs.zip` | 67 | 4 | 7,876 | Complete |

The LidarFiles archive contains two very large GeoTIFF elevation surfaces:
- `2016_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif`: 2,871,219,393 uncompressed bytes.
- `2019_GM_NAD83_NSRS2011_clipped_to_2016_2019_intersect.tif`: 2,824,722,299 uncompressed bytes.

Each has small associated `.tfw`, `.aux.xml`, and `.xml` sidecars, plus overview files. The archive also contains an edited lidar footprint shapefile and removed-polygon shapefiles. ProcessedTIN has 67 members across five block folders, with five each of `metadata.xml` and `prj.adf`, plus large TIN data structures.

The inventory remains metadata-only: no member contents were downloaded or extracted. Therefore, filenames and archive sizes do not establish actual raster CRS, geotransform, nodata, vertical uncertainty, or usable elevation coverage. The previous section's LidarFiles timeout describes an earlier run and is superseded by this successful inventory.

The next controlled inspection should extract only small sidecars from both archives:
1. ProcessedTIN: the ten `metadata.xml` and `prj.adf` files (already implemented and awaiting live workflow artifact).
2. LidarFiles: two `.tfw`, two `.aux.xml`, and two `.xml` sidecars, subject to strict per-file and total byte limits. Do not extract the multi-gigabyte GeoTIFFs or overview payloads.


## 2026-12-08 live sidecar workflow correction

GIS audit [#149](https://github.com/markeetox/LUPITA/actions/runs/48001834068) reported an overall successful conclusion, but inspection of its job log showed that both sidecar extraction commands actually exited with code 1: direct script execution could not resolve the package-qualified import `scripts.inventory_usgs_frt_zip_members`. The workflow had `continue-on-error: true` on these extraction steps, so the overall job continued and uploaded an artifact without either sidecar output directory. **No TIN or lidar sidecar content was extracted in run #149.** The artifact must not be treated as a successful metadata inspection.

Corrective commits on `main`:
- `658d376896a347c1e2ff3c45690e590098528620`: make the TIN extractor import the shared module correctly when run directly or imported in tests.
- `14e2bd836011fd62368157c1f68c328cb06fe821`: same direct-execution/import fix for the lidar extractor.
- `7044b02dc9b945a58c77c62cbc1570db1e7cf01d`: remove `continue-on-error` from ZIP inventory and both sidecar extraction steps, so a failure blocks the GIS audit rather than producing a misleading green result.

Corrective GIS audit [#152](https://github.com/markeetox/LUPITA/actions/runs/48003436517) was triggered from the workflow fix and is pending at this report update. Its artifact must be inspected for both `tin-sidecar-metadata.json` and `lidar-sidecar-metadata.json` before claiming extraction success. The successful geometry/candidate portions of run #149 remain valid; only its two sidecar extraction steps failed. No raster or TIN payload was downloaded, and no elevation data is admitted for model use.


## 2026-12-08 GIS audit #157: Deflate64 sidecars verified

GIS audit [#157](https://github.com/markeetox/LUPITA/actions/runs/48006502356), artifact [16142729446](https://github.com/markeetox/LUPITA/actions/runs/48006502356/artifacts/16142729446), completed successfully. The artifact was downloaded and inspected, not accepted from the green workflow status alone.

- All six exact LidarFiles sidecars were extracted from ZIP compression method 9 (Deflate64).
- All six payloads passed CRC32 validation.
- Transfer: 13,855 bytes across 21 HTTP range requests; no GeoTIFF or .ovr member payload was downloaded.
- Both .tfw world files report 1 m square pixels, no rotation, upper-left pixel center X=403914.5 m / Y=2853442.5 m.
- Both XML metadata files report NAD83(2011) / UTM Zone 17N, 32-bit floating-point single-band continuous TIFF, LZW internal compression, 1 m grid spacing, common native extent X=403914–591579 m / Y=2703580–2853443 m, 187,665 columns by 149,863 rows.
- The 2016 XML reports NoData=-32767 and elevation range -22.26 to -0.03 m, but its embedded vertical coordinate WKT says vertical datum unknown and has no VCS WKID.
- The 2019 XML reports NoData=-3.4028231e+38, elevation range -22.02 to -0.01 m, and NAVD88 height (VCS WKID 5703).
- The 2016 vertical-CRS metadata conflicts with the USGS dataset-level processing record, which says both 2016 and 2019 lidar were kept in NAVD88 with GEOID12B after horizontal transformation to NAD83(NSRS2011). Preserve this as an unresolved file-level metadata discrepancy; do not silently infer or normalize it.
- The .aux.xml histograms/statistics are descriptive metadata, not validation of per-cell values, vertical accuracy, or suitability for Permit reef-tract connectivity.

The GIS candidate builder and validation also passed in #157 (3 subregions, 14 named chart contexts, 219 tidal-flat source patches; 13 candidate/spatial tests passed). The push-triggered run correctly skipped its manual-dispatch/PR-only rebase and persistence steps; it uploaded the generated research outputs in the artifact but did not create a new commit from that run. No production inputs or model behavior changed.

Runs #154–#156 were cancelled while pending because this workflow shares one concurrency group; newer pending pushes replaced older queued runs. This was queue coalescing, not three additional extraction failures. Keep the concurrency guard to avoid redundant simultaneous 284 MB GIS audits; batch related commits before triggering the workflow.

### Remaining raster-header gate

The .tif members themselves are also ZIP method 9 (Deflate64), not stored members. Their compressed sizes are approximately 1.38 GB and 1.33 GB. A random HTTP range into the outer ZIP member does not map to a random byte range in the decompressed TIFF. The current inflate64 API is whole-buffer, not a documented incremental streaming interface. Do not download/decompress either multi-gigabyte TIFF merely to inspect its IFD. The sidecar evidence is useful but is not a substitute for a verified TIFF-header read. Next investigate a genuinely bounded streaming Deflate64 reader or an authoritative separately hosted equivalent; until then, retain the 2016 vertical-CRS discrepancy and keep these rasters out of model inputs.


## GIS audit #163: bounded GeoTIFF header inspection completed

GIS audit [#163](https://github.com/markeetox/LUPITA/actions/runs/48055365157) on `main` commit `6570a1862bf61a4b5d5d00ddaa2dc25e5295c0b8` completed successfully. Unlike #161, this run included the actual header-inspection step; unlike #162, it completed the sidecar extraction without the earlier transient range timeout. The uploaded artifact [16164034872](https://github.com/markeetox/LUPITA/actions/runs/48055365157/artifacts/16164034872) was downloaded and inspected.

The inspector read only 38,332 bytes across 9 HTTP range requests. For each raster it consumed 16,384 compressed bytes and produced a bounded decompressed prefix (1,878,184 bytes for 2016; 1,854,553 bytes for 2019). Both TIFF headers identify little-endian BigTIFF. The first IFD offsets are 2,843,731,386 bytes (2016; 99.042636% into the 2,871,219,393-byte member) and 2,797,234,134 bytes (2019; 99.026872% into the 2,824,722,299-byte member). Both IFDs are beyond the 4 MiB decompressed-prefix limit.

**Interpretation:** this is a successful bounded header-only inspection, not an IFD inspection. No raster samples were read; neither full GeoTIFF nor overview was downloaded; the Deflate64 stream was not completed and whole-member CRCs were not verified. The IFD tag directory, tile/strip offsets and counts, and actual raster sample access remain unverified. Do not claim the TIFF internals are fully validated or use these rasters as model inputs.

The sidecar evidence remains as previously recorded: 1 m grid/world files; 2016 XML vertical CRS unresolved versus dataset-level NAVD88/GEOID12B processing record; 2019 XML explicitly NAVD88 (VCS WKID 5703). Preserve the 2016 discrepancy.

The same artifact confirms all five ProcessedTIN metadata/projection sidecars were extracted and CRC-verified. Their projection sidecars specify NAD83(2011) / UTM Zone 17N; metadata records ArcGIS CreateTin lineage in March 2021. This does not validate the large TIN elevation structures or establish their vertical reference, point spacing, coverage, or suitability for current-condition depth.

The workflow's extraction, geometry audits, candidate validation and artifact upload passed. The push-triggered candidate persistence step was skipped, so this run did not create a new candidate-data commit. No production model, score, source endpoint, prediction, or data export changed.

### Next gate

Do not increase the TIFF prefix/decompression budget to chase the IFD: its location is about 99% through each multi-gigabyte uncompressed member, so reaching it would require effectively processing the full stream. Next, assess whether the smaller HabitatClips data or the ProcessedTIN structures provide a separately inspectable, documented route to authoritative depth/elevation metadata. Before any elevation values are used, establish horizontal and vertical reference, source epoch, spatial extent, nodata, resolution/point spacing, and uncertainty from the actual data structures or authoritative metadata. Keep all results research-only.


## HabitatClips source lineage and TIN interpretation (2026-12-08)

The official USGS catalog metadata describes the HabitatClips product as a derivative of the original Unified Florida Reef Tract Map v2.0. The source map was clipped to the intersection footprint of the 2016 and 2019 DEMs using the edited lidar-footprint intersection shapefile. The workflow also added unclassified polygons where the DEM analysis footprint extended beyond the original reef-map coverage. Source: [USGS catalog metadata](https://cmgds.marine.usgs.gov/catalog/spcmsc/Seafloor_Elevation_Change_Analysis_from_2016_to_2019_along_the_Florida_Reef_Tract_USA.html).

Consequently, HabitatClips should be treated as a historical analysis mask/habitat-context layer with explicit lineage to FWC Unified Reef Map v2.0, not as a new independent habitat survey or a current habitat map. Its five block shapefiles must retain their original attributes, CRS and provenance; unclassified polygons represent map/DEM coverage mismatch, not a biological habitat class.

The five ProcessedTIN metadata files report ArcGIS Delaunay CreateTin lineage from inputs named `Block##_Extension Diff_m Mass_Points`, created in March 2021. In the context of this release's 2016–2019 seafloor elevation-change analysis, this strongly indicates that these TINs represent elevation-difference values rather than absolute seafloor depth. Until the TIN data structures and associated field semantics are verified, **do not treat their Z values as bathymetric depth**. They may be relevant to historical elevation-change research only. No TIN elevation structures have been extracted or interpreted.

Implementation: added `scripts/extract_usgs_frt_habitat_clips.py`, a fixed 43-member allowlist extractor using bounded HTTP Range requests, 32 MiB compressed-transfer cap, 20 MiB per-member cap and 64 MiB total uncompressed cap. It verifies ZIP CRCs and reports shapefile headers, extents, DBF field schemas, projection WKT and metadata. No other USGS archive is accessed by this extractor. Focused tests are in `tests/test_usgs_habitat_clips.py`.

Python CI #718 ([run 48058110837](https://github.com/markeetox/LUPITA/actions/runs/48058110837)) passed: 420 tests, 0 failures, 115 warnings. GIS audit #169 ([run 48058110885](https://github.com/markeetox/LUPITA/actions/runs/48058110885)) is running the integrated extraction; inspect its final artifact before treating HabitatClips contents as verified. No production model, scoring, source endpoint, prediction or export changed.


## HabitatClips artifact inspection (GIS audit #169, 2026-12-08)

Run #169 completed successfully on main commit `408832dc86cd642c35a4fb74bc9184f6617a79b6`. Artifact `biscayne-bay-gis-review` (ID `16167455643`, 308,398,840 bytes) was downloaded and inspected. The bounded HabitatClips extraction completed with status `complete`: all 43 allowlisted members extracted; 42,928,572 uncompressed bytes; 132 HTTP range requests; 22,779,014 range bytes transferred. ZIP CRC verification passed for every extracted member.

All five shapefiles are polygon geometry in NAD83(2011) / UTM zone 17N (WKT identifies the coordinate reference system; EPSG:6346). Their bounds tile the northern-to-southern USGS lidar coverage envelope. Shapefile header lengths match payload sizes. Each block contains one DBF field, `ClassLv2`, and the five DBFs contain 15, 14, 16, 15 and 13 records respectively: 73 records total.

These 73 records are **not 73 individual habitat patches**. The block metadata documents Merge, Clip and Dissolve processing by `ClassLv2` with multipart output. The shapefiles contain 31,871 multipart geometry parts and 2,663,207 vertices in total. The records are class-level multipart aggregates; do not treat record count as patch count, site count, or independent habitat observation count.

The USGS data dictionary states the habitat definitions derive from FWC-FWRI Unified Florida Reef Tract Map v2.0, Unified Classification (UC) Class Level 2; it separately defines `Unclassified` as a USGS habitat type meaning benthic area not covered by the Unified Florida Reef Tract Map v2.0. The XML processing history shows the source `UR_HabMap_2011_GM_Export`, a merge with a footprint-derived unclassified layer, clipping to the 2016/2019 lidar footprint intersection, dissolving by `ClassLv2`, and clipping into five analysis blocks. Therefore this is a historical, derived analysis layer, not an independent habitat survey or current habitat map.

Class lists vary by block. The source includes reef geomorphology classes (e.g. Aggregate Reef, Individual or Aggregated Patch Reef, Ridge, Spur and Groove), pavement/rubble classes, seagrass classes, unconsolidated sediment, dredged/excavated, `Not Classified`, and USGS `Unclassified`. Preserve exact source labels and block lineage. Do not collapse `Not Classified` and `Unclassified`: the data dictionary defines the latter specifically as outside v2.0 map coverage.

Implications: HabitatClips can serve as a historical, block-structured habitat context/mask for the 2016–2019 elevation-change analysis and as a source-version comparison target against the separately inventoried FWC v2.2 map. It cannot establish current habitat, Permit occupancy, aggregation sites, fish movement, bathymetric depth, or independent patch counts. No spatial overlay/difference against v2.2 has been performed yet. The 2016 vertical CRS discrepancy remains unresolved; this habitat extraction does not resolve it.

GIS audit #169: https://github.com/markeetox/LUPITA/actions/runs/48058110885. Artifact ID `16167455643`. All steps passed, including HabitatClips extraction, candidate validation and artifact upload. Research candidate persistence was skipped for this run; no new candidate data were committed. No production model, score, source endpoint, prediction, or export changed.
