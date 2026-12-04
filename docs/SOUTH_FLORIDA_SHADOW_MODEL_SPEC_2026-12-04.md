# South Florida first shadow-model specification

**Date:** 2026-12-04  
**Branch:** `main`  
**Status:** Design specification only. No production model or scoring behavior changed.  
**Pilot order:** Bonefish first; Permit second; White Grunt follows as a separate adult/juvenile habitat problem.

## Objective

Replace the current one-factor named-site outputs with transparent, species-specific research diagnostics that explain which ecological dimensions are supported by evidence and which can actually be measured at each site. The first shadow release is an evidence/measurement inventory, not a weighted suitability model.

A shadow result must not be described as a probability of presence, feeding, or catch. It must not be published as a replacement for production `fish.json`, used for ranking, or used to suppress sites.

## Shared South Florida inputs and their current limits

| Input | What LUPITA can currently measure | What it may support | Limitation / shadow disposition |
|---|---|---|---|
| FWC Unified Reef Map v2.2 | 250 m site-buffer summaries of broad Level 0 classes: seagrass, unconsolidated sediment (reported as soft bottom), coral reef/hardbottom, artificial, dredged | Descriptive habitat context | Use mapped coverage and category coverage; unmapped is unknown. Do not infer sand vs mud, seagrass density, patch structure, reef type, or spawning aggregation from Level 0 classes. |
| MUR SST / NDBC buoy | Surface temperature with timestamp and source distance | Current surface thermal context | Existing profile bands are provisional, not validated adult South Florida preferences. A buoy tens of km away is regional context, not a site measurement. |
| Chlorophyll | Satellite chlorophyll grid, with primary-source and gap-filled provenance | Broad productivity context | Not a direct prey measurement or a species-specific feeding response. Cloud gaps remain unknown. |
| ETOPO bathymetry | Static depth grid, where retrieval succeeds | Broad depth context and derived terrain descriptors | Current retrieval has been unreliable and the aligned grid may be too coarse for inlet/reef-scale habitat. Do not use fish vertical depth and seafloor depth interchangeably. |
| Bottom slope / curvature | Derived from the available bathymetry grid | Descriptive terrain context | Not independent evidence from depth; inherits all source resolution and vertical-datum limitations. |
| Surface currents / convergence | Selected modeled or satellite-derived surface-current product and derived convergence | Dynamic surface transport context | Not bottom current, not a direct prey-aggregation observation, and source freshness/coverage must be inspected per site. |
| Site kind / radius | Approximate catalog point and circular buffer | Sampling frame and coarse feature class | Not a measured habitat polygon, navigational boundary, or proof that the whole buffer is one habitat type. |

The diagnostic must retain dataset, timestamp, source type, grid role, configured stride, aligned grid spacing, valid-cell coverage, and missing-data status. Grid spacing must never be relabeled as native resolution.

## Bonefish (*Albula vulpes*)

### Distinct ecological dimensions

1. **Shallow-flat foraging context**
   - Evidence: FWC profile and northern Florida Keys telemetry support shallow flats as foraging habitat; the species profile describes benthic invertebrate feeding over seagrass and sand flats.
   - Measurable now: broad FWC seagrass and soft-bottom map coverage within the approximate site buffer; site kind (flat/cut/inlet) as a catalog descriptor.
   - Limitation: Level 0 soft bottom does not distinguish sand from mud; seagrass coverage does not measure density, patch structure, prey, or actual fish occupancy.
   - Shadow state: descriptive context only; no suitability curve or preference weight.

2. **Channel / deeper-refuge context**
   - Evidence: northern Florida Keys telemetry documents use of deeper channels that may provide refuge from rapid temperature changes.
   - Measurable now: only if bathymetry is available at adequate site scale; depth distribution and derived terrain descriptors can be reported with source/resolution metadata.
   - Limitation: the current 15-site catalog does not define channel cross-sections or connectivity, and ETOPO may be too coarse.
   - Shadow state: unavailable until depth coverage and scale are demonstrated. Do not infer refuge from a `cut` label.

3. **Spawning movement**
   - Evidence: FWC reports a November–May spawning period, probably in deep/offshore water; Bahamas home-range/spawning-linkage findings are not automatically transferable to South Florida.
   - Measurable now: calendar month only.
   - Limitation: no validated South Florida routes, spawning-site geometries, or offshore connectivity observations in this pilot.
   - Shadow state: life-history note only; no migration route or seasonal presence score.

4. **Thermal context**
   - Evidence: cited Bahamian adult studies report performance optima and thermal tolerance observations, not a South Florida preferred-SST curve.
   - Measurable now: SST with source distance and freshness.
   - Shadow state: expose the observed value and caveat only. Do not use the legacy 20–35 / 25–31 °C band as a validated preference or hard exclusion in shadow analysis.

### Required shadow output

For each of the 15 sites: FWC mapped coverage; seagrass and soft-bottom buffer coverage; SST value/source/distance/freshness; chlorophyll coverage/value if available; depth and terrain summaries only when supported; explicit unknowns; evidence class and limitation for every dimension.

## Permit (*Trachinotus falcatus*)

### Distinct ecological dimensions

1. **Shallow-flat foraging context**
   - Evidence: lower Florida Keys telemetry documents use of shallow flats below 3 m; the species profile describes benthic foraging on sand and seagrass flats.
   - Measurable now: FWC seagrass and soft-bottom coverage; site-kind descriptor; depth only if source quality and scale are adequate.
   - Limitation: the existing sites are approximate points, and broad FWC classes do not establish substrate detail or depth. A site label of `flat` does not prove the entire buffer is shallower than 3 m.
   - Shadow state: descriptive context only.

2. **Deeper reef-tract occupancy / spawning context**
   - Evidence: lower Florida Keys telemetry of 45 Permit documented both shallow-flat and deeper Florida Reef Tract use, including reef habitat around 15–40 m; reef occupancy peaked March–September, especially April–May, during the study.
   - Measurable now: broad hardbottom class at some existing buffers, but the current 15-site set has no dedicated offshore reef-tract stations.
   - Limitation: hardbottom is not equivalent to mapped spawning reef or a spawning aggregation; ETOPO retrieval and resolution are not yet demonstrated for this purpose.
   - Shadow state: not measurable with the current site set. Add a separate reef-tract sample set before attempting this dimension; do not replace the shallow-flat sites.

3. **Seasonal reef occupancy**
   - Evidence: the March–September pattern, with April–May peak, is specific to the lower-Keys telemetry study and its observation period.
   - Measurable now: calendar month.
   - Limitation: it is not a statewide presence or feeding probability and must be linked to the reef-occupancy dimension, not general site suitability.
   - Shadow state: display as study-specific seasonal context only.

4. **Thermal context**
   - Evidence: current profile sources include modeled preferred-temperature estimates and juvenile occurrence studies, not a validated adult South Florida response curve.
   - Measurable now: SST with source distance and freshness.
   - Shadow state: observed context only; do not treat legacy 20–34 / 24–30 °C values as validated adult thresholds.

### Required shadow output

For the existing 15 sites: flat-foraging context and data support. For reef occupancy: explicit `not_represented_by_current_site_set` status until dedicated reef-tract sample sites and defensible depth/habitat sources are added. Never allow abundant inshore site rows to masquerade as complete Permit habitat representation.

## White Grunt (*Haemulon plumierii*) follow-on

White Grunt should be modeled as at least two distinct habitat/life-stage contexts:
- Adult reef/hardbottom and adjacent feeding habitat.
- Juvenile inshore seagrass and shallow nursery habitat.

The Florida Museum and NOAA South Atlantic EFH sources support these broad habitat associations. The current Level 0 FWC map can provide descriptive coverage, but it cannot resolve fine reef types or prove spawning use. The NOAA RVC data can contribute survey observations, but disputed 2021 zero-only labels remain excluded from absence calibration. The current inlet-only profile is not sufficient to represent both life stages. Do not combine adult and juvenile responses into one curve.

## Implementation and acceptance gates

1. Populate `latest.json` with the all-site FWC + nine-layer diagnostic inventory. Review one actual scheduled Pull Ocean Data publication before drawing site-level conclusions.
2. Build a research-only species/site dimension matrix from those measured diagnostics. Each dimension must carry: evidence class, life-stage/season/geographic scope, source, input status, source quality, and explicit unknown reason.
3. Add a separate Permit reef-tract site sample set and validate its geometry and depth/habitat source before reef dimension analysis.
4. Build raw, unweighted shadow observations first. No weighted total, rank, threshold, gate, or suitability label in this phase.
5. Validate with independent, effort-aware observations or telemetry and holdout sites/periods before any calibration discussion.
6. Only after review and explicit approval may a separate proposal address production model changes.

## Non-negotiable safeguards

- No changes to production `fish.json`, API v1, profile factors, weights, ranges, ideals, gates, required flags, confidence, or ranking.
- Missing and unmapped data remain unknown; never coerce to zero or absence.
- SST is surface temperature; ETOPO is seafloor depth; neither substitutes for the other.
- FWC Level 0 classes are broad map labels, not species-specific habitat suitability.
- Current convergence is not a prey sensor; chlorophyll is not a prey sensor.
- Habitat suitability, occupancy, feeding activity, and catch probability are different targets.

## New Permit evidence incorporated: 2026 functional habitat-network study

A newer peer-reviewed study materially strengthens the Permit model design and should supersede any assumption that Permit can be represented as a list of independent reef/flat scores:

Robichaud et al. (2026), *Functional connectivity of habitat networks for Permit (Trachinotus falcatus) in the Florida Keys*, Estuarine, Coastal and Shelf Science 343, 110251. DOI: https://doi.org/10.1016/j.ecss.2026.110251

The study analyzed 45 Permit tracked across the Lower, Middle, and Upper Keys during 2017–2021. It links offshore aggregation sites to nearby flats, finds spawning-season functional habitat networks average 4.8 times smaller than non-spawning-season networks, and documents direct reef-to-flat transitions concentrated in May. The study's figure identifies aggregation-site nodes including Western Dry Rocks, Marquesas Reef, Key West Reef Tract, Marathon Reef, Islamorada Reef, and Biscayne Reef, among others. It also identifies associated flats nodes including Lower Keys Lakes East/West, Lower Keys Atlantic Flats, Bahia Honda, Marquesas Flats, Middle Keys Flats, Islamorada Flats, Biscayne Flats, and Everglades.

**Model-design consequence:** Permit should be treated as a seasonal, regionally structured habitat-network problem, not as independent flat and reef suitability scores. A reef node's relevance depends partly on its connected flats and the seasonal movement network. The Upper Keys network includes Biscayne Flats and Everglades connections in the study's reported network, making the Biscayne/Upper Keys interface particularly relevant to LUPITA's South Florida-first scope.

The article states that the telemetry data will be made available on request because disclosure could compromise ongoing conservation efforts. Therefore the paper is evidence for the named habitat-network structure, but it is not a public receiver-coordinate download. Any request for underlying data must follow the authors' stated access process; meanwhile, use independently public, authoritative spatial layers for candidate geometry and preserve the distinction between a mapped reef feature and a telemetry-confirmed aggregation node.\n\n**Do not yet add these nodes to `config/places.json`.** The article figure and text provide names and network relationships, but the coordinates and exact geometries must be sourced from receiver metadata, the study's supplementary data, or authoritative spatial layers. Do not estimate point coordinates from a figure. The current 15 inshore sites remain a flats/inlet context set and do not become reef-tract sample sites merely because the paper names a reef node.

New evidence to retain for a future shadow network:
- Seasonal contrast: spawning-season network area was smaller; non-spawning functional habitat area averaged 4.8x the spawning-season area.
- Direct transitions: 26 fish made 66 consecutive reef-to-flat transitions; 65 occurred in May.
- Fourteen-day association analysis identified 23 fish connected to 22 unique reef-site/flat pairs.
- Six network communities reflected regional structure; proximity and local flats availability mattered.
- Regional results differ; small Middle Keys sample size and uneven receiver coverage must remain explicit caveats.

These are study-specific movement/connectivity results, not catch probabilities or universal seasonal multipliers. Do not use 4.8x as a suitability weight or 65/66 as a general May probability.

Source: https://www.sciencedirect.com/science/article/pii/S0272771426005512
