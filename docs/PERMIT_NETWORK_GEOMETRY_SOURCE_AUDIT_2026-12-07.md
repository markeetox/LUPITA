# Permit seasonal habitat-network geometry source audit

**Date:** 2026-12-07  
**Branch:** `main`  
**Scope:** Research-only source audit. No coordinates, site geometries, model inputs, or production behavior changed.

## Decision

**Do not add Permit reef-aggregation nodes or reef-to-flat edges yet.** The published 2026 Permit telemetry study is strong evidence for a seasonal, regionally structured habitat network, but its tracking/network data are available on request rather than as a public coordinate dataset. The named nodes in the paper are not sufficient to create defensible point geometries.

The current 15 South Florida pilot sites remain useful for broad inshore habitat context. They do not represent the offshore reef-tract dimension and must not be relabeled as a complete Permit habitat network.

## Sources reviewed

### 1. Robichaud et al. (2026): network evidence, but no public geometries

Robichaud et al., *Functional connectivity of habitat networks for Permit (Trachinotus falcatus) in the Florida Keys*, Estuarine, Coastal and Shelf Science 343, 110251. DOI: [10.1016/j.ecss.2026.110251](https://doi.org/10.1016/j.ecss.2026.110251). NOAA repository record: [NOAA Institutional Repository item 77968](https://repository.library.noaa.gov/view/noaa/77968).

The study used acoustic telemetry from 45 Permit across the Lower, Middle, and Upper Keys during 2017–2021. It reports regional structure, seasonal contraction in space use, and direct transitions between offshore aggregation sites and nearshore flats. The publisher record states that data will be made available on request.

**Disposition:** use the study to define the network architecture and seasonal interpretation. Do not digitize points from figures, infer coordinates from place names, or turn study-wide movement statistics into model weights or probabilities. Request the authors' approved site/receiver metadata and coordinate precision/usage conditions before adding nodes or edges.

### 2. NOAA InPort 26461 / NCEI accession 0161126: superficially relevant, wrong target dataset

NOAA's [Identification and assessment of reef fish spawning aggregation sites in the Florida Keys](https://www.fisheries.noaa.gov/inport/item/26461) record describes field notes from acoustic and diver surveys during 2009–2014. It links a site-name/coordinate CSV, a sampling map, sampling points, and scanned field notes.

The child table [FSA_Keys_Site_Names_And_Coordinates.csv](https://www.fisheries.noaa.gov/inport/item/24301) contains region, site name, species, latitude, longitude, and qualitative biomass fields. Crucially, NOAA's metadata defines the allowed species values as common names from the **snapper/grouper complex**. That is not a Permit dataset.

**Disposition:** exclude this CSV from Permit aggregation-node construction. Its coordinates may be valid for the species and survey purpose it documents, but using them as Permit nodes would be a category error. The broader NOAA record is not evidence that any named point is a Permit spawning site.

### 3. FWC Unified Reef Map v2.2: habitat geometry, not aggregation evidence

FWC describes the [Unified Reef Map](https://myfwc.com/research/gis/fisheries/unified-reef-map/) as a regional benthic habitat product spanning Martin County through the Florida Keys and Dry Tortugas. Its ArcGIS service exposes the Unified Florida Reef Tract Benthic Habitat layer and supports JSON/GeoJSON queries. The map integrates partner products and crosswalks them into hierarchical Unified Classification levels; Level 0 is broad, while more detailed classes retain provider-specific differences.

**Disposition:** suitable as a candidate source for reef/hardbottom habitat context and for constructing a separate habitat sampling frame after inspecting detailed classes, source-map provenance, spatial coverage, and geometry quality. It does not identify Permit aggregation sites, prove spawning use, or establish reef-to-flat connectivity.

A live inspection of the FWC ArcGIS layer metadata confirms this is a polygon feature layer (service layer 16), with query and GeoJSON support. The service exposes provider/source lineage fields (`Source`, `Zone`, `GeoForm`, `GeoformDetail`, `GeoformDetail2`), biological-cover fields, and hierarchical `ClassLv0` through `ClassLv4` fields. The Level 1 classification includes more informative reef-form labels such as Individual or Aggregated Patch Reef, Aggregate Reef, Pavement, Reef Rubble, Scattered Coral/Rock, and Ridge. The service also explicitly warns that Level 4 descriptions vary by map provider. This is a useful improvement over the broad Level 0-only summary, but still describes mapped benthic form, not Permit spawning occupancy. Preserve the source and provider fields with any extracted polygon; do not merge different source-map classes into one assumed reef type.

### 4. USGS / NOAA topobathy lidar: candidate depth support, not fish-use geometry

The USGS [2016–2019 Florida Reef Tract seafloor elevation release](https://doi.org/10.5066/P9CHC95D) describes NOAA lidar-derived DEMs, elevation-change products, and habitat polygons over approximately 939.4 km² from Miami to the Marquesas Keys. The earlier [1930s–2016 release](https://doi.org/10.5066/P9NXNX61) includes a merged 2016 lidar DEM and associated habitat products. USGS metadata describes the underlying 2016/2017 NOAA NGS topobathy lidar and its horizontal/vertical reference information.

**Disposition:** promising for a depth-support audit once the actual DEM tiles, coverage, vertical datum, acquisition dates, and resolution are inspected. Do not use projected seafloor products as current bathymetry. A bathymetric reef-tract sample is still not an observed Permit aggregation node.

## Geometry admission rules

A new Permit network node can be admitted only when its geometry is tied to one of the following:

1. Author-provided receiver/study metadata with documented location meaning and precision.
2. An authoritative public survey/receiver record that explicitly identifies the relevant site and observation purpose.
3. A named, authoritative habitat polygon used only as a habitat sampling unit, not mislabeled as a spawning aggregation.

For every admitted geometry, retain source identifier, source URL, original name, geometry type, coordinate reference system, datum where applicable, positional precision, temporal scope, habitat/observation meaning, and limitations. Keep aggregation nodes, reef habitat polygons, and flats as distinct entity types. Edges require evidence of observed movement or a clearly labeled research hypothesis; proximity alone is not a confirmed transition.

## Next actions

1. Request the 2026 study's site/receiver metadata from the corresponding author(s), including permitted coordinate precision and whether named Biscayne nodes are in the underlying data.
2. Inspect FWC URM detailed class and source-map layers for the candidate reef-tract sample frame. Preserve provider-specific classes and do not equate generic hardbottom with a spawning reef.
3. Inspect the actual USGS/NOAA lidar DEM tile inventory and metadata before using any depth values in the shadow model.
4. Keep the existing 15 inshore sites and any future offshore reef-tract sample units separate.
5. Only after geometry review, build the Permit seasonal network inventory. Keep raw observations unweighted and evidence-tagged; no suitability score, rank, probability, or production integration.

## Safeguards

- No Permit coordinates or site geometries were added in this audit.
- No site buffers, NOAA endpoints, data acquisition settings, species profiles, factor ranges, weights, gates, scores, or production predictions changed.
- Missing source data and unavailable geometry remain unknown, not absence.
- The Permit model remains a research-only seasonal habitat-network design.
