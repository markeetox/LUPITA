# South Florida five-species evidence comparison

**Date:** 2026-12-09  
**Branch:** `main`  
**Status:** Initial source-backed comparison; research only  
**Species cohort:** Bonefish, Permit, Common Snook, Atlantic Tarpon, Yellowtail Snapper

## Purpose and scope

Expand the existing Bonefish–Permit South Florida pilot into a five-species comparison. The three added species were selected to represent different ecological strategies and habitat requirements:

- Common Snook: estuarine and riverine predator with seasonal movements to coastal spawning sites.
- Atlantic Tarpon: mobile coastal/estuarine predator with regional migration and offshore spawning.
- Yellowtail Snapper: reef-associated adult with shallow seagrass/mangrove juvenile nursery habitat.

This cohort is intended to test whether LUPITA's evidence and data architecture can distinguish habitat use, life stage, movement, spawning, environmental context, and observation coverage across different species. It is not a claim that all five can be predicted from the same site catalog.

No species profile, factor value, weight, range, gate, threshold, site eligibility, scoring formula, prediction, API output, source configuration, or data-branch export was changed.

## Existing South Florida site-set fit

The original Bonefish/Permit habitat audit covers 15 shared South Florida named-site buffers:

- 8 inlet-kind sites;
- 4 cuts;
- 3 flats.

The named locations are Government Cut, Haulover Inlet, Port Everglades, Hillsboro Inlet, Boca Raton Inlet, Boynton Inlet, Lake Worth Inlet, Bear Cut, Norris Cut, Biscayne Channel (Stiltsville), Safety Valve Flats, Soldier Key Flats, Featherbed Bank, Caesar Creek, and Broad Creek.

The underlying `config/places.json` also includes a separate Rickenbacker Causeway Bridge point and non-South-Florida locations. Its coordinates and radii are approximate orientation buffers, not surveyed habitat polygons or navigation-grade positions.

The prior FWC Unified Reef Map v2.2 audit found an average 76.7% mapped coverage across the 15 buffers. Nine buffers were at least 80% mapped and five were below 60%. Coverage gaps remain unknown, not absence. The map's Level 0 classes do not distinguish sand from mud, seagrass density/patch structure, or reef types at the resolution needed for all five species.

**Fit by species:**

| Species | Fit to existing 15-site set | Missing representation |
|---|---|---|
| Bonefish | Best fit among this cohort for adult shallow-flat foraging context, especially the three named flats and seagrass-rich cuts. | Juvenile sheltered nursery habitat; deeper pre-spawning aggregation sites; offshore spawning depth and migration connectivity. |
| Permit | Partial fit for nearshore flats and cuts. | Explicit Florida Reef Tract stations at the documented 15–40 m depth range; reef aggregation sites; flats-to-reef connectivity. |
| Common Snook | Partial fit for inlet and channel context, particularly spawning-site proximity as a broad hypothesis. | Shark River/estuary reaches, tidal creeks, mangrove nursery habitat, salinity and freshwater-flow gradients, and actual coastal spawning-site geometries. |
| Atlantic Tarpon | Partial fit for inlet/pass and coastal migration context. | Everglades estuary and freshwater/oligohaline habitats, offshore spawning context, and regional movement corridors. |
| Yellowtail Snapper | Poor fit for adult habitat; some shallow-flat buffers may describe adjacent nursery context only. | Reef/hardbottom sites and depth-stratified adult stations; juvenile seagrass/mangrove nursery samples kept separate. |

The 15-site set is therefore a useful common geographic comparison frame, not a universal species habitat sample. Do not treat all 15 buffers as equally relevant to every species.

## Species evidence summaries

### 1. Bonefish — *Albula vulpes*

**South Florida evidence**
- A 2026 acoustic-telemetry and stable-isotope study sampled western and eastern Biscayne National Park and the Upper Florida Keys. It found high regional site fidelity and limited inter-region movement outside spawning migrations. It also found regional differences in isotope signatures, including elevated δ15N in west Biscayne fish consistent with wastewater-derived nutrient exposure.
- Florida Keys research documents seasonal pre-spawning aggregations and offshore spawning movements. A 2023–24 BTT field update reports 44 fish tagged from the Marquesas to Sawyer Key, 37 reef-tract receivers, and seven detected spawning events. This is useful field-research context, but the public summary is not a reusable coordinate-level observation dataset.
- The existing northern Florida Keys telemetry source supports shallow-flat use and deeper-channel context, but it is not a South Florida-wide temperature-preference study.

**Evidence-supported dimensions**
- Adult shallow-flat foraging over sand/seagrass mosaics.
- Regional fidelity and inter-region connectivity, with spawning migration as an important exception.
- Seasonal pre-spawning aggregation and offshore spawning context.
- Juvenile shallow, sheltered sand/mud nursery habitats remain a distinct life stage.

**Not established**
- A validated adult South Florida SST preference curve.
- A universal rule that every mapped seagrass polygon is occupied or suitable.
- Exact PSA positions or routes from public narrative summaries.
- A general channel-depth threshold from the habitat-use evidence.

**Current profile state**
- One active factor: `sst_c`, weight 0.35, range 20–35 °C, ideal 25–31 °C, provisional, required and gating.
- Timing remains `angler_lore`.
- The current profile itself states that cited swimming-performance and thermal-tolerance results do not validate its configured suitability band.

**Comparison priority:** high. It is the clearest shallow-flats reference species, but the model must separate adult foraging, juvenile nursery, and spawning-migration contexts.

### 2. Permit — *Trachinotus falcatus*

**South Florida evidence**
- Lower Florida Keys acoustic telemetry followed 45 tagged fish from March 2017 to June 2018. Seventy-five percent were detected in both nearshore flats shallower than 3 m and Florida Reef Tract habitat around 15–40 m. Reef occupancy peaked March–September, with the highest detections in April and May.
- A four-year Florida Keys residency study examined 12 high-residency sites. Residency was highest at artificial reefs; seagrass flats and natural reefs were highly connected. Residency generally peaked in spring/summer and declined in late fall. One important site had high March residency, showing that a simple closed-season calendar does not describe all pre-season aggregation timing.
- A 2026 functional-connectivity study using 45 fish across the Lower, Middle and Upper Keys (2017–2021) further describes movement between offshore aggregation sites and nearshore flats. The Middle Keys sample was small (n=5), so its regional area estimate requires caution.

**Evidence-supported dimensions**
- Shallow-flat foraging.
- Deeper reef-tract occupancy and spawning context.
- Seasonal reef occupancy.
- Functional connectivity between flats and reef/aggregation habitat.

**Not established**
- A physiological adult Permit thermal-preference curve.
- Every hard-bottom polygon or artificial reef being a spawning site.
- A universal spawning calendar across all Keys regions.
- A single habitat class representing both foraging and spawning.

**Current profile state**
- One active factor: `sst_c`, weight 0.35, range 20–34 °C, ideal 24–30 °C, provisional, required and gating.
- Timing remains `angler_lore`.
- The separate thermal audit found no verified primary adult Permit thermal-performance curve and documented the mismatch between daily surface-foundation SST sampled at roughly 5 km spacing and fish using both shallow flats and 15–40 m reef habitat.

**Comparison priority:** high. The species is the strongest demonstration that habitat connectivity and depth-stratified sampling matter more than simply adding another environmental factor.

### 3. Common Snook — *Centropomus undecimalis*

**South Florida evidence**
- FWC's Florida life-history synthesis identifies spawning from April/May through September/October, with coastal river mouths and major inlets as spawning locations. Juveniles use sheltered mangrove-lined swamps, bayous, rivers and creeks; adults use broad estuarine habitat and move between upper-estuary overwintering areas and higher-salinity spawning sites.
- An eight-year acoustic-telemetry study in Everglades National Park followed 173 tagged Snook (2012–2019). It examined freshwater flow, water level, water-level change, temperature, salinity, fish size, photoperiod and lunar cycle as potential migration primers/cues. The authors found that hydrologic conditions matter; the specific environmental cues and their relative roles are not reducible to one universal temperature or tide rule.
- A 17-year Shark River electrofishing analysis (2004–2021) found a positive relationship between Snook relative abundance and temperature and a negative relationship with water level in that study system. These are system-specific associations, not a transferable adult coastal-site response curve.
- A 2025 Everglades movement-strategy study analyzed Snook and Tarpon across two estuarine systems. It identified three movement strategies and found that dissolved-oxygen, salinity and turbidity predictability were important drivers of strategy selection.

**Evidence-supported dimensions**
- Juvenile mangrove/creek/river nursery habitat.
- Adult estuarine and coastal habitat use.
- Seasonal movement between upper estuary and coastal spawning sites.
- Hydrology, salinity, dissolved oxygen and turbidity as relevant environmental context.
- Spawning-season timing and known regional spawning locations.

**Not established**
- A universal outgoing-tide feeding score.
- A general dawn/night feeding curve from the spawning evidence.
- The current active `structure_type` category preferences as measured habitat.
- A one-size-fits-all salinity or temperature suitability curve for all life stages and estuary zones.

**Current profile state**
- Five active factors: SST (partly sourced), structure type (marked sourced), tide stage (provisional), time of day (provisional), and spawning season (sourced).
- Inactive dimensions include depth, salinity, cold-front context, bridge lights and distance to inlet.
- The profile's structure preferences include mangrove edge, seagrass, artificial reef and natural reef, but the current site scorer's `structure_type` value is the catalog site kind. The active factor therefore does not measure those benthic habitat classes.
- The current site scorer does not expose a salinity, dissolved-oxygen, turbidity or water-level input for this named-site model.

**Comparison priority:** high. Snook is a strong test of estuary and hydrology dimensions, but current named inlet/flat buffers do not represent its full nursery-to-spawning life cycle.

### 4. Atlantic Tarpon — *Megalops atlanticus*

**South Florida evidence**
- A two-decade satellite-tagging synthesis deployed 292 tags from 2001–2018 across coastal regions on three continents. It documents broad seasonal migration, regional connectivity, estuarine/freshwater use and offshore spawning, but the global sample must not be mistaken for 292 South Florida fish.
- A Florida Keys seasonal phenology study (2015–2017 receiver network; 79 of 92 receivers in the Keys) tracked 22 Tarpon from several regional capture areas, including 15 from the Keys. It provides direct support for seasonal occupancy and movement, while sample sizes by capture region remain limited.
- The 2025 Everglades movement-strategy study includes 23 Tarpon and 69 Snook in its 92-fish analysis and documents distinct movement strategies across two estuarine systems. Dissolved-oxygen, salinity and turbidity predictability were key environmental drivers of movement strategy selection.
- FWC identifies May–September as Florida spawning season; the Florida Keys spring run and statewide spawning period are related but not identical concepts.

**Evidence-supported dimensions**
- Seasonal South Florida/Keys presence and regional movement.
- Estuarine and freshwater habitat use, especially for juveniles.
- Coastal inlet/pass movement corridors.
- Offshore spawning migration.
- Estuarine environmental heterogeneity and predictability.

**Not established**
- A universal Keys migration calendar for every South Florida inlet.
- Current tide-stage score values as measured feeding probabilities.
- Adult feeding-time preferences inferred from juvenile telemetry.
- SST as a stand-in for the temperature or habitat conditions experienced throughout the estuary and offshore migration.

**Current profile state**
- Five active factors: SST, season presence, tide stage, structure type and time of day.
- SST and season are partly sourced; tide and time are provisional; structure is partly sourced.
- The profile's `structure_type` mapping only defines an inlet value, while the catalog includes other site kinds. Estuary freshwater gradients and dissolved oxygen/turbidity are not currently evaluated by the named-site scorer.

**Comparison priority:** high. Tarpon adds a mobile, seasonally structured predator and a valuable comparison with Snook in the same Everglades telemetry dataset.

### 5. Yellowtail Snapper — *Ocyurus chrysurus*

**South Florida evidence**
- NOAA Fisheries describes Yellowtail Snapper as predominantly common off southeastern Florida, the Bahamas and the Caribbean. Juveniles use mangroves, seagrass beds and back reefs; adults generally occupy sandy areas near offshore reefs at 10–70 m.
- The Florida Museum describes adult use of sandy areas near deep reefs and juvenile use of seagrass nursery beds. FWC describes coastal waters mainly near coral reefs.
- Florida Bay/Florida Keys fisheries-independent juvenile surveys from 1994–2003 are documented in SEDAR 64-DW-03. The paper reports 55 Yellowtail in Florida Bay fixed-station samples (1994–1997) and 142 in Florida Keys samples (1999–2003). Sampling used daytime seines in shallow water (≤1.5 m) and trawls in approximately 1.0–7.6 m; sample-level records included depth, bottom type/vegetation, vegetation cover, dissolved oxygen, temperature and salinity. These are useful stage-specific observations, but the authors explicitly note low counts and insufficient numbers for relative-abundance trends. Unknown habitat observations and omitted fields must remain distinct.
- The SEFCRI 2012–2016 reef-fish assessment covers 1,360 sampling units from Martin County through Government Cut and recorded more than 1.2 million fish across 305 species. For Yellowtail Snapper it reports average occurrence of 27.9% and density of 1.04 fish/SSU in southeast Florida, compared with 64.6% / 4.87 fish/SSU in the Florida Keys and 80.5% / 8.80 fish/SSU in the Dry Tortugas. The assessment also notes that very small newly settled/early juvenile sizes were poorly represented by the reef point-count method. These regional summaries are not site-level predictions or interchangeable with the juvenile seagrass survey.
- SEDAR and South Atlantic fisheries sources describe seasonal spawning, commonly April–August in Florida, while FWC's concise species page summarizes spawning as mid-summer. These should be retained as source-specific windows rather than collapsed prematurely.

**Evidence-supported dimensions**
- Adult reef/hardbottom association and depth context.
- Juvenile seagrass/mangrove/back-reef nursery habitat.
- Ontogenetic shift from shallow nursery habitat toward reef-associated habitat.
- Regional reef-fishery-independent survey evidence in southeast Florida.
- Seasonal spawning context, with source-specific geographic scope.

**Not established**
- A single model that treats juvenile nursery habitat and adult reef fishing habitat as interchangeable.
- A current speed preference curve.
- The configured SST range as a calibrated adult thermal response curve.
- The configured 5 m lower depth gate as a published biological cutoff.

**Current profile state**
- Three active factors: structure type (partly sourced), depth (partly sourced and gating), and SST (partly sourced).
- Spawning season and life stage are present but inactive.
- The current site catalog is dominated by approximate inlet/cut/flat/bridge points, not adult reef stations. The current site scorer does not expose `depth_m` in its registered value functions, so the active depth factor is not presently a supported named-site input.
- The profile's reef category preferences cannot be inferred from a site's generic catalog kind.

**Comparison priority:** high for a separate reef/nursery model architecture test; low for applying the current 15 shared inlet/flat buffers as adult Yellowtail sites.

## Cross-species comparison

| Species | Main ecological contrast | Best-supported local evidence type | Main data gap for LUPITA |
|---|---|---|---|
| Bonefish | Adult flats foraging plus long-distance spawning migration | South Florida acoustic telemetry; stable isotopes; field spawning observations | Fine-scale habitat and independent, effort-aware site observations; validated thermal response |
| Permit | Flats-to-reef connectivity and seasonal spawning-site residency | Lower/Middle/Upper Keys acoustic telemetry | Reef-tract site geometry/depth and connectivity representation |
| Common Snook | Estuary/river hydrology and coastal spawning movement | Everglades telemetry and long-term fishery-independent electrofishing | Water level/flow, salinity, DO/turbidity, juvenile nursery geometry |
| Atlantic Tarpon | Mobile seasonal predator spanning estuary, coast and offshore | Florida Keys satellite/acoustic telemetry; Everglades acoustic telemetry | Region-specific migration and estuary/offshore context; observation effort |
| Yellowtail Snapper | Adult reef association and juvenile seagrass/mangrove nursery shift | SEFCRI reef surveys; Florida Bay/Keys juvenile FIM; SEDAR/NOAA synthesis | Adult reef stations and stage-separated nursery records; depth-compatible observations |

## Current implementation compatibility findings

The five profiles do not represent five equally implemented multi-factor models.

- Bonefish and Permit remain SST-only pilots. Their only active factor is required and gating, despite the evidence limitations documented in the profile notes.
- Snook and Tarpon have multiple active factors, but several are provisional or only partly sourced. Their active structure factors currently receive the site's catalog kind, not measured habitat class.
- Yellowtail Snapper has an active depth gate, but `depth_m` is not registered in the current `pipeline/sites.py` site-value function map. Its reef structure preferences also cannot be evaluated from generic inlet/cut/flat labels.
- The named-site scorer currently exposes SST, tide, time of day, calendar season, site kind and a placeholder distance-to-inlet function. It does not currently sample site-local bathymetry, mapped benthic habitat, salinity, dissolved oxygen, turbidity, or freshwater flow.
- The current SST source is surface-foundation temperature with kilometre-scale sampling and temporal compositing. It is not bottom temperature, shallow-flat microclimate, or fish-depth temperature.
- The 15-site geometry set is a common comparison frame only. Species-specific site families are needed before interpreting candidate habitat fit.

The current `pipeline/sites.py` source now applies both latitude and longitude profile ranges. This report does not reopen or change that separate geographic-filter work.

## Recommended research sequence

1. **Bonefish + Permit:** preserve the original 15-site audit as a shared flat/inlet comparison baseline. Build separate evidence rows for adult flat foraging, juvenile nursery, Permit reef occupancy, Bonefish spawning migration, and Permit flats-to-reef connectivity.
2. **Snook + Tarpon:** investigate the shared 2012–2021 Everglades acoustic telemetry dataset and its published data package. Determine whether the raw movement/environment records can be accessed and reused, what the detection/effort denominator is, and which variables are measured at compatible time and spatial scales.
3. **Yellowtail Snapper:** inspect SEDAR 64 juvenile Florida Bay/Keys survey tables and SEFCRI/NCRMP reef survey rows. Keep juvenile nursery and adult reef evidence in separate cohorts.
4. Build a claim-level evidence table with source, exact claim, region, life stage, season, method, sample size, response type (presence, abundance, movement, preference, tolerance, spawning), spatial/temporal support, uncertainty and LUPITA data availability.
5. Compare evidence with actual source data and geometry coverage. Do not create site coordinates from generalized habitat descriptions.
6. Only after source/data review, propose profile changes in a separate review. Any numerical values, active flags, gates, weights, scoring or prediction changes require explicit approval and independent validation.

## Primary and agency references

### Bonefish
- Boucek et al. 2026, Biscayne National Park and Upper Keys acoustic telemetry/stable isotopes: https://doi.org/10.1007/s12237-026-01769-4
- BTT Florida Keys spawning research update (May 28, 2024): https://www.bonefishtarpontrust.org/blog/2024-05-28-btt-advances-bonefish-spawning-research-in-the-florida-keys/
- FWC Bonefish profile and spawning summary: https://myfwc.com/fishing/saltwater/recreational/bonefish/
- Northern Florida Keys habitat telemetry cited in the existing profile: https://doi.org/10.3354/meps291237

### Permit
- Brownscombe et al. 2020, lower Florida Keys flats/reef telemetry: https://doi.org/10.1111/jfb.14227
- Brownscombe et al. 2023, Florida Keys residency: https://doi.org/10.1007/s10641-022-01332-7
- Robichaud et al. 2026, Florida Keys functional connectivity: https://doi.org/10.1016/j.ecss.2026.110251
- Existing LUPITA thermal-scale audit: `docs/permit-thermal-evidence-and-sst-scale-audit-2026-11.md`

### Common Snook
- FWC common Snook spawning and habitat synthesis: https://myfwc.com/research/saltwater/fish/snook/sketch-common-snook/
- Everglades acoustic telemetry spawning migration (2012–2019): https://doi.org/10.1186/s40462-022-00350-5
- Shark River 17-year environmental/abundance analysis (2025): https://doi.org/10.1093/mcfafs/vtaf026
- Everglades Snook/Tarpon movement strategy study (2025): https://doi.org/10.1111/1365-2656.70164

### Atlantic Tarpon
- Griffin et al. 2022, Florida Keys seasonal phenology: https://doi.org/10.3354/meps13972
- Luo et al. 2020, two decades of satellite tagging: https://doi.org/10.1111/faf.12430
- Everglades Snook/Tarpon movement strategy study and data package (2025): https://doi.org/10.1111/1365-2656.70164 ; https://doi.org/10.6073/pasta/35d9bfabce02883a40744b4f04abdb6e
- FWC Tarpon regulations and spawning summary: https://myfwc.com/fishing/saltwater/recreational/tarpon/

### Yellowtail Snapper
- NOAA Fisheries species science: https://www.fisheries.noaa.gov/species/yellowtail-snapper/science
- FWC Yellowtail Snapper profile: https://myfwc.com/wildlifehabitats/profiles/saltwater/snapper/yellowtail-snapper/
- SEDAR 64 assessment and supporting documents: https://sedarweb.org/assessments/sedar-64/
- SEDAR 64 juvenile Florida Bay/Keys survey paper: https://sedarweb.org/documents/sedar-64-dw-03-juvenile-yellowtail-snapper-ocyurus-chrysurus-collected-from-short-term-fisheries-independent-surveys-in-florida-bay-and-the-florida-keys-from-1994-2003/
- SEFCRI southeast Florida reef-fish baseline report: https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf

## Audit limitations

This is an initial evidence comparison, not a complete systematic review. Search coverage is bounded; absence of a source in this report does not establish that no source exists. Agency species pages are used for regional natural-history context, while primary telemetry and fisheries-independent studies carry more weight for the specific measured claims. Catch reports, guide knowledge, fishery-independent survey catches, telemetry detections, abundance estimates and physiological tolerance experiments are different evidence types and must not be pooled as though they measured the same outcome.

No profile or production behavior was changed.


## Data-access follow-up | 2026-12-09

The initial comparison has been followed by a metadata/source-access review in [South Florida Species Data-Access Audit](SOUTH_FLORIDA_SPECIES_DATA_ACCESS_AUDIT_2026-12-09.md). This identified a public NOAA NCEI 2014 SEFCRI analysis-ready CSV with sample coordinates, depth, habitat, visibility, species, length, count, and associated code dictionaries. NOAA parent metadata states analysis-ready RVC files average replicate observations at SSU and add zeros, but the actual file's row-level encoding still must be verified. The 2014 archive is one year only, not the complete 2012–2016 SEFCRI series.

The Snook/Tarpon 2025 Everglades telemetry paper also identifies an EDI data package (92 tagged fish: 69 Snook, 23 Tarpon; 326 seasonal movements). Its DOI is verified, but package metadata, entities, spatial precision, and row-level files remain uninspected. SEDAR 64-DW-03 methods distinguish attempted-but-unknown values from fields not taken; these states must not be collapsed into zero or absence.

**Next:** implement a research-only NOAA 2014 archive validator and inspect the raw CSV/code dictionaries; separately inspect the EDI telemetry package metadata. No raw observations have been ingested and no species profiles or model behavior changed.