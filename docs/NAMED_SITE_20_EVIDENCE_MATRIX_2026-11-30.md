# Named-site 20-species evidence matrix and data-layer audit

**Date:** 2026-11-30  
**Branch:** `main`  
**Status:** Research and architecture audit only. No species profile, factor, score, or production behavior changed.

## Scope

This first claim-level matrix pass completes two species that had been left for follow-up: Striped Bass and White Grunt. It also audits the current data path from environmental-layer loading to named-site scoring, with emphasis on whether a biological claim can actually be represented at the sites.

Evidence labels describe the source's support for the specific claim, not the overall quality of the species account:

- **Direct/strong:** species-specific observation or assessment in a compatible region/life stage.
- **Transferable/partial:** species-specific evidence exists, but differs in region, stock, life stage, or measured variable.
- **Context only:** useful ecological description, not a calibrated response curve.
- **Unsupported by current system:** the biology may be supported, but LUPITA lacks a compatible input or site geometry.

---

## 1. Striped Bass (*Morone saxatilis*)

### Claim-level evidence matrix

| Claim | Evidence and source | Evidence class | Modeling implication |
|---|---|---|---|
| Atlantic stocks north of Cape Hatteras are anadromous; mature adults ascend freshwater/brackish rivers to spawn in spring. | ASMFC's February 2026 supplemental material describes the regional migratory pattern and major spawning rivers (Chesapeake, Hudson, Delaware, and others). NOAA Fisheries also describes spring spawning migration into fresh/brackish water. https://asmfc.org/wp-content/uploads/2026/01/AtlStripedBassBoardSupplemental_Feb2026.pdf ; https://www.fisheries.noaa.gov/species/atlantic-striped-bass/resources | Direct/strong for the described Atlantic stocks | River access and spawning-tributary connectivity are more meaningful than proximity to a coastal inlet. Do not treat an inlet mouth as a spawning site. |
| Atlantic striped bass have distinct stock-specific movement patterns; resident and ocean-migratory contingents can coexist. | ASMFC 2026 supplemental describes Chesapeake and Hudson differences, age/sex-related migration differences, and resident contingents. https://asmfc.org/wp-content/uploads/2026/01/AtlStripedBassBoardSupplemental_Feb2026.pdf | Direct/strong | Stock/contingent and life stage must be explicit. One generic migration calendar is not defensible. |
| Populations south of Albemarle Sound, extending toward the St. Johns River in northern Florida, are primarily riverine/potamodromous and do not show the same consistent ocean migration as northern stocks. | ASMFC 2026 supplemental and ASMFC habitat fact sheet. https://asmfc.org/wp-content/uploads/2026/01/AtlStripedBassBoardSupplemental_Feb2026.pdf ; https://asmfc.org/files/Habitat/SpeciesFactsheets/AtlanticStripedBass.pdf | Direct/strong for the regional distinction | Do not apply the northern Atlantic coast's north-south ocean migration model to southern populations. |
| The Gulf population is genetically distinct; the only remnant population described in the 2026 ASMFC material is the Apalachicola–Chattahoochee–Flint (ACF) river system. Occasional coastal/Gulf excursions are reported, but no open-ocean Gulf population is described. | ASMFC 2026 supplemental. USFWS also distinguishes Atlantic and Gulf Coast populations. https://asmfc.org/wp-content/uploads/2026/01/AtlStripedBassBoardSupplemental_Feb2026.pdf ; https://www.fws.gov/species/striped-bass-morone-saxatilis | Direct/strong | Gulf records must not be pooled with Atlantic stocks. A South Florida inlet model is not supported by the remnant ACF population description. |
| Larvae drift downstream to estuarine nursery areas; juveniles remain in estuaries for multiple years before dispersing (timing varies by source/stock). | NOAA Fisheries describes 2–4 years; ASMFC materials describe roughly 1–3 years in different stock summaries. https://www.fisheries.noaa.gov/species/atlantic-striped-bass/resources ; https://asmfc.org/wp-content/uploads/2026/01/AtlStripedBassBoardSupplemental_Feb2026.pdf | Direct/strong, with source-specific age-duration variation | Nursery habitat should be estuary/river-delta and life-stage specific. Preserve differences in published duration rather than forcing one universal number. |
| Spawning requires moving water to keep eggs suspended; eggs/larvae develop in freshwater to brackish transition zones. | USFWS species account and NOAA climate vulnerability assessment. https://www.fws.gov/species/striped-bass-morone-saxatilis ; https://www.st.nmfs.noaa.gov/Assets/ecosystems/climate/images/species-results/pdfs/Striped_Bass.pdf | Direct/strong as a reproductive habitat requirement | Flow/river connectivity and salinity gradient could be relevant, but no compatible flow/salinity layer is currently wired into site scoring. |
| Spawning temperature is sometimes summarized as a broad range and a peak interval in profile notes, but this is a spawning condition, not a year-round adult habitat preference. | Existing profile cites NOAA report and USFWS; NOAA report needs page/table-level extraction before any numeric curve is calibrated. https://repository.library.noaa.gov/view/noaa/2955/noaa_2955_DS1.pdf | Context/partial until exact table/page and population are verified | Do not retain or reinterpret the current SST ideal as a year-round preference. The configured SST gate is not validated by the evidence reviewed here. |
| Dusk/night/tide preferences currently embedded in the profile timing block are marked `angler_lore` and cite a generic NOAA landing page rather than a claim-specific study. | Current `data/species/striped-bass.json` timing block. | Unsupported for scoring | Keep those weights/text out of a rebuilt evidence-based model unless claim-specific evidence is found. |

### Current profile and site-fit finding

The current profile has `lat_range: [28, 48]`, `lon_range: [-100, -50]`, `site_kinds: ["inlet"]`, and a single active required/gating SST factor. That geographic envelope crosses distinct Atlantic and Gulf population contexts. The site catalog contains coastal inlet points, not the river reaches, spawning tributaries, freshwater/brackish gradients, or nursery reaches required to represent the life history described above.

**Disposition:** Striped Bass should not be rebuilt as a single generic coastal-inlet model. First define the intended stock/region and site geography. The northern migratory Atlantic population, southern riverine Atlantic populations, and ACF Gulf population are separate candidate model scopes. Until the user chooses the intended scope and the catalog includes the relevant river/estuary features, no new habitat factor or gate is approved.

---

## 2. White Grunt (*Haemulon plumierii*)

### Claim-level evidence matrix

| Claim | Evidence and source | Evidence class | Modeling implication |
|---|---|---|---|
| Adults occur from shore to the outer reef edge, commonly to about 24 m and occasionally over offshore hard bottom to about 35 m. | Florida Museum species profile; NC DEQ profile gives similar depth limits. https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-grunt/ ; https://www.deq.nc.gov/about/divisions/marine-fisheries/public-information-and-education/species-profiles/white-grunt | Direct/strong for described habitat distribution; not a preference curve | Depth is a candidate context/suitability variable, but current ETOPO sampling is too coarse for reef-edge or inlet-scale depth response. |
| Adults school over coral reefs, hard bottom, and sometimes sandy bottom during the day. | Florida Museum; NOAA South Atlantic EFH amendment describes reefs, hardbottom, grass flats, and mangroves for juveniles and adults. https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-grunt/ ; https://repository.library.noaa.gov/view/noaa/21149/noaa_21149_DS1.pdf | Direct/strong habitat association | Mapped hard-bottom/reef coverage is a candidate factor for adult habitat, but only within the FWC map's actual coverage and where site geometry intersects mapped features. |
| Juveniles use inshore seagrass beds; the Florida Museum also lists shallow seagrass, sand flats, rocky shorelines, and coral reefs. | Florida Museum; NOAA South Atlantic EFH amendment. https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-grunt/ ; https://repository.library.noaa.gov/view/noaa/21149/noaa_21149_DS1.pdf | Direct/strong habitat association | Juvenile model must be distinct from adult reef model. Seagrass/soft-bottom classes can be used only when mapped coverage is adequate; unmapped is unknown. |
| Adults move off reefs shortly after sunset to feed over open sandy, muddy, or grassy areas, returning before sunrise. | Florida Museum species profile. https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-grunt/ | Direct/strong behavioral description | Night/day is a feeding-location context or timing modifier, not proof that a reef site becomes unsuitable at night. A future model may distinguish daytime refuge/aggregation from nocturnal feeding habitat. |
| Florida spawning has peaks in May and June; spawning occurs offshore over hard bottoms or reefs. | Florida Museum species profile. NOAA South Atlantic EFH amendment describes spawning over much of the year with one or more warm-month peaks. https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-grunt/ ; https://repository.library.noaa.gov/view/noaa/21149/noaa_21149_DS1.pdf | Direct/strong for a Florida seasonal peak; broader regional evidence is less specific | A May–June Florida spawning context can be represented by calendar month, but must be labeled spawning, not general presence or universal peak abundance. |
| FWC species profile gives only broad coastal-to-offshore habitat and says juveniles occur inshore. | FWC White Grunt profile. https://myfwc.com/wildlifehabitats/profiles/saltwater/grunt/white-grunt/ | Context only | Useful corroboration of Florida agency identification/distribution, but not enough to set numeric habitat curves. |
| White grunts are abundant in South Florida turtlegrass beds. | Florida Museum South Florida Aquatic Environments seagrass account. https://www.floridamuseum.ufl.edu/southflorida/habitats/seagrasses/life/ | Direct/strong local habitat context, not a site-level abundance estimate | Supports local relevance of seagrass as habitat context. It does not quantify occupancy at any named inlet or establish a numeric seagrass-cover threshold. |
| The existing SST factor's range/ideal values are supported partly by a FishBase model-derived preferred-temperature estimate and a historical occurrence range, not a local field response curve. | Current `data/species/white-grunt.json` notes and sources; original cited sources include FishBase and the USFWS Mid-Atlantic Bight atlas. | Partial/context only | Do not interpret the SST ideal as a validated South Florida optimum or keep it as a hard exclusion without separate validation. |

### Current profile and site-fit finding

The current profile has `lat_range: [18, 33]`, `lon_range: [-100, -50]`, `site_kinds: ["inlet"]`, and one active required/gating SST factor. The biology is not inlet-specific: adult reef/hardbottom use, juvenile seagrass/shallow habitat, and nocturnal feeding migrations across nearby bottom types are distinct ecological states.

**Disposition:** White Grunt is a strong candidate for a habitat-aware South Florida model, but the model should separate adult reef/hardbottom association, juvenile inshore nursery use, and nocturnal feeding context. Do not map the catalog's `inlet` kind to reef or seagrass habitat. Do not activate a habitat score until site-level mapped coverage and suitable site geometry are checked.

---

## 3. American Shad (*Alosa sapidissima*)

### Claim-level evidence matrix

| Claim | Evidence and source | Evidence class | Modeling implication |
|---|---|---|---|
| American shad are anadromous: adults spend most of their lives at sea, then return to natal coastal rivers and tributaries to spawn. Adults can migrate hundreds of miles upstream where passage is available. | ASMFC habitat fact sheet. https://www.asmfc.org/files/Habitat/SpeciesFactsheets/AmericanShad.pdf | Direct/strong | River connectivity and upstream passage are core model dimensions. A generic coastal inlet point is only a possible access corridor, not a spawning habitat representation. |
| Florida American shad runs are associated with northeast Florida rivers, especially the St. Johns and St. Marys. FWC monitors adult runs in the St. Johns River and samples juvenile production downstream of spawning areas. | FWC American Shad Monitoring page. https://myfwc.com/research/freshwater/sportfish/american-shad/ | Direct/strong, local Florida | The current site catalog has no St. Johns or St. Marys river-reach sites. Those are the relevant Florida model geographies, not the existing generic South Florida inlet points. |
| Florida run timing differs across sources: USFWS says adults can return as early as November; FWC describes winter/spring entry and annual run monitoring January–March, sometimes into April; ASMFC assessment material reports Florida/Georgia entry in December–February. | USFWS 2023 fact sheet; FWC monitoring; ASMFC 2020 benchmark assessment. https://www.fws.gov/sites/default/files/documents/american-shad.pdf ; https://myfwc.com/research/freshwater/sportfish/american-shad/ ; https://www.asmfc.org/uploads/file/5f999ba1AmShadBenchmarkStockAssessment_PeerReviewReport_2020_web.pdf | Direct/strong, with source-specific timing differences | Keep each source's observation period visible. Do not compress November–April into a precise universal peak without river-specific data. |
| Spawning occurs in tidal and non-tidal freshwater river reaches, generally at 12–21°C and often in water shallower than 10 ft; flow/velocity, photoperiod, turbidity, and temperature also matter. | ASMFC habitat fact sheet. https://www.asmfc.org/files/Habitat/SpeciesFactsheets/AmericanShad.pdf | Direct/strong | These are river-water spawning conditions, not year-round coastal SST preferences. The current SST band cannot be calibrated from this evidence. |
| USFWS reports peak spawning near 65.3°F (about 18.5°C), usually from sundown to midnight. Southern populations (south of North Carolina) generally die after spawning; more northern populations may survive and repeat spawn. | USFWS American Shad fact sheet. https://www.fws.gov/sites/default/files/documents/american-shad.pdf | Direct/strong for described spawning biology | The diel window is a spawning behavior, not a general feeding-time preference. Florida life-history differs from northern repeat-spawning stocks. |
| Eggs/larvae occur at or downstream of spawning areas; juveniles use rivers, bays, and estuaries as nursery habitat and later emigrate to the ocean. Gravel/cobble/boulder/sand are reported in juvenile habitat; substrate type alone may not predict spawning locations. | ASMFC habitat fact sheet. https://www.asmfc.org/files/Habitat/SpeciesFactsheets/AmericanShad.pdf | Direct/strong habitat context | Model life stages separately. Do not create a hard substrate gate from the broad habitat description. |
| Coastwide abundance is depleted and river-specific abundance varies; recovery is constrained by access to spawning habitat. | ASMFC American Shad species page. https://asmfc.org/species/american-shad/ | Direct/strong management context | Do not infer that a species-wide range map implies a healthy or consistent run at every river. River-specific monitoring should be preferred for validation. |

### Current profile and site-fit finding

The current profile has `lat_range: [28, 50]`, `lon_range: [-100, -50]`, `site_kinds: ["inlet"]`, and a provisional SST factor with `range: [8, 24]`, `ideal: [12, 19]`, `gate=true`, and `required=true`. The factor notes already acknowledge that the cited thermal evidence is from freshwater spawning conditions, not a year-round coastal SST band.

The current candidate sites do not include the St. Johns or St. Marys river reaches that FWC identifies as Florida spawning-run locations. The profile also had five western sites in the latest published snapshot that were outside its configured longitude range; see the longitude-filter defect section in the layer-coverage snapshot.

**Disposition:** American Shad should be treated as a river-connected anadromous model, with separate Florida and northern-stock seasonal/life-history scope. It is not ready for a generic inlet SST rebuild. Add appropriate river-mouth/reach geometry and river-flow/passage context before defining factors. No current SST settings or profile scope were changed.

---

## 4. Atlantic Croaker (*Micropogonias undulatus*)

### Claim-level evidence matrix

| Claim | Evidence and source | Evidence class | Modeling implication |
|---|---|---|---|
| Adults use mud and sandy bottoms, oyster reefs, and live bottoms, and tolerate a broad salinity range while often using moderate salinity. | SCDNR Atlantic Croaker account. https://dnr.sc.gov/marine/species/atlanticcroaker.html | Direct/strong for the described South Carolina population | Adult habitat is not a single substrate class. Soft sediment and structured bottom are both relevant, but their importance varies by region and season. |
| Juveniles use low-salinity upper estuaries, muddy/detritus-rich bottom, and tidal creeks; they shift toward higher salinity as they grow and use deeper channels/tidal rivers to overwinter. | SCDNR species account; NOAA Gulf biological profile. https://dnr.sc.gov/marine/species/atlanticcroaker.html ; https://repository.library.noaa.gov/view/noaa/39893/noaa_39893_DS1.pdf | Direct/strong, with regional transfer caveat for Gulf details | Separate juvenile nursery and older-fish models. Salinity, freshwater influence, channel depth, and mud/detritus are relevant, but salinity and freshwater-flow inputs are not currently available to the site scorer. |
| Adults spawn mainly over the continental shelf in fall/winter; ASMFC habitat synthesis reports spawning depths of 7–81 m and peak activity in late fall/winter, with regional timing differences. SCDNR reports fall/winter shelf spawning and larval migration into estuaries. | SCDNR; ASMFC Atlantic sciaenid habitat synthesis. https://dnr.sc.gov/marine/species/atlanticcroaker.html ; https://asmfc.org/wp-content/uploads/2024/12/HMS14_AtlanticSciaenidHabitats_Winter2017.pdf | Direct/strong for broad seasonal/spawning context; regional timing varies | Keep spawning season distinct from year-round presence. A seasonal month lookup is available, but must be specific to population and life stage. |
| Juveniles are commonly found in very shallow water (reported below 1.2 m in one study) and soft mud/detritus; adult depth increases with size, with seasonal movement to deeper 20–60 m areas as temperatures cool. | NOAA Gulf biological profile, pp. 4-6. https://repository.library.noaa.gov/view/noaa/39893/noaa_39893_DS1.pdf | Direct/strong within cited studies, but not a universal response curve | Depth is life-stage- and season-dependent. Current ETOPO grid spacing is roughly 6–7 km in South Florida and cannot resolve shallow nursery channels or small estuarine features. |
| Juvenile habitat is strongly associated with soft mud and organic detritus; adults use sand/mud but can also associate with oyster beds, sponge/coral reefs, and man-made structures. | NOAA Gulf biological profile, pp. 4-6; SCDNR account. https://repository.library.noaa.gov/view/noaa/39893/noaa_39893_DS1.pdf ; https://dnr.sc.gov/marine/species/atlanticcroaker.html | Direct/strong | The FWC Level 0 benthic map's broad `soft_bottom` and `hard_bottom` classes cannot distinguish mud from sand, detritus load, oyster reef, or specific live-bottom types. Do not overstate what the map measures. |
| Croaker tolerate broad salinity; juvenile/adult distributions are also influenced by temperature, salinity, freshwater influx, tides, and dissolved oxygen. Hypoxic-edge aggregation can occur, so low oxygen is not a simple monotonic exclusion. | NOAA Gulf biological profile. https://repository.library.noaa.gov/view/noaa/39893/noaa_39893_DS1.pdf | Direct/strong ecological context, but response is complex | Salinity/freshwater/DO are not currently sampled by the named-site scorer. Do not create a simple DO hard gate or equate hypoxia tolerance with preference. |
| Florida occurrence is geographically concentrated north of Tampa Bay on the Gulf coast and north of Cape Canaveral on the Atlantic coast according to FWC; UF/IFAS reports the species is seldom found south of Tampa Bay or the Indian River Lagoon. | FWC species profile; UF/IFAS Candidate Species for Florida Aquaculture. https://myfwc.com/wildlifehabitats/profiles/saltwater/drums/atlantic-croaker/ ; https://ask.ifas.ufl.edu/publication/FA148 | Direct Florida distribution guidance; not an absolute absence boundary | Current profile `lat_range: [24, 40]` includes many South Florida sites where typical occurrence is limited. Treat Miami-area croaker outputs as low-evidence until local records support them; do not draw a hard absence polygon from these summaries. |
| UF/IFAS reports bottom-water occurrence temperatures around 9–32°C and greatest abundance above 24°C; NOAA and other sources discuss bottom temperature and seasonal depth movement. | UF/IFAS FA148. https://ask.ifas.ufl.edu/publication/FA148 ; NOAA Gulf biological profile. https://repository.library.noaa.gov/view/noaa/39893/noaa_39893_DS1.pdf | Direct/strong for the reported bottom-temperature observations, not an SST optimum | The current profile's SST interval (10–30°C, ideal 16–26°C) is not validated by bottom-temperature occurrence data. SST and bottom temperature are different measurements. |

### Current profile and site-fit finding

The current profile has `lat_range: [24, 40]`, `lon_range: [-100, -50]`, `site_kinds: ["inlet"]`, and one active required/gating SST factor (`range: [10, 30]`, `ideal: [16, 26]`). Its current notes already caution that bottom temperature is not interchangeable with SST.

The Florida-specific FWC range description places typical occurrence north of Tampa Bay and north of Cape Canaveral, while the current site catalog includes multiple South Florida inlets. This is not a proof of absence south of those lines, but it makes the current broad South Florida model scope poorly supported. The current site catalog also lacks upper-estuary tidal creeks, mud/detritus nursery reaches, and mapped oyster-reef detail.

**Disposition:** Atlantic Croaker needs a region- and life-stage-aware model. Separate juvenile upper-estuary nursery use, adult estuarine/benthic use, and fall/winter offshore spawning/migration. South Florida occurrence must be verified before retaining Miami-area sites as valid candidates. No new factor, gate, threshold, or numeric curve is approved from these descriptive sources.

## 5. Actual data-layer and scorer compatibility audit

This section distinguishes data being loaded or displayed from data being evaluated by the named-site score.

| Data / code path | Current source and resolution | Existing use | Named-site scorer status | Model implication |
|---|---|---|---|---|
| SST | NOAA MUR `jplMURSST41`; configured stride 5 in latitude/longitude. Site scorer uses nearest NDBC buoy within 40 km, otherwise nearest valid grid cell within 8 km. | Current required factor in all 20 profiles. | Implemented, but point-nearest input rather than site-buffer sampling. | SST is the only factor currently contributing to these 20 site scores. Source variable/depth layer and distance must remain explicit. |
| Bathymetry / depth | NOAA ETOPO 2022 15-arc-second source, requested at stride 15 (~3.75 arc-minute source spacing, roughly 6–7 km at South Florida latitudes), resampled onto the MUR SST grid. | Produces `depth_m`, `bottom_slope`, `bottom_curvature`, and marine mask. | Not sampled by `pipeline/sites.py`. | Too coarse for reef ledges, small channels, shallow flats, and inlet-scale depth preference. May be broad offshore/depth context only; do not present as fine bathymetry. |
| Bottom slope / curvature | Derived from the resampled ETOPO depth grid. | Available in the general layer dictionary. | Not sampled by `pipeline/sites.py`. | Derivatives inherit the coarse input resolution and must not be treated as measured microstructure or reef relief. |
| FWC reef/structure | FWC artificial reef locations and Unified Reef Map natural reef/hardbottom features. | Builds `structure_type`, `structure_info`, and `structure_cover` grids. | Not sampled by the named-site scorer. The current `structure_value` function returns `site["kind"]`, not the mapped layer. | Do not use the current `structure_type` factor shortcut as substrate/reef evidence. |
| FWC Unified Benthic Habitat | FWC Unified Reef Map v2.2 Level 0, release January 2025; source component dates vary. Query region is lat 24–28, lon -83 to -79. Broad classes: hard bottom, seagrass, soft bottom, artificial, dredged. Site summaries use 0.25 km (250 m) cells. | `pipeline/predict.py` calls `habitat.sample_sites` and attaches summaries to site output for display. The summary reports mapped coverage and composition. | Not included in `score_site`; it is explanatory output only. Areas outside mapped coverage remain unknown. | Best current candidate for a South Florida habitat factor after coverage auditing. Not a North America-wide source; does not cover the full 20-profile geography. A 250 m sampling grid is a summary resolution, not a claim of 250 m source positional accuracy. |
| HF Radar currents | NOAA `ucsdHfrE2`, nominal 2 km hourly surface-current vectors; request window lat 24–28.5, lon -83.5 to -78. | Loaded as `current_speed`, `current_dir`, and `current_convergence` when quality/coverage allow. | Not sampled by `pipeline/sites.py`. | South Florida-only, near-surface, approximately 2 km. Not a full-depth flow field and not suitable as a generic current factor for all 20 species/sites. |
| Satellite altimetry currents | NOAA `nesdisSSH1day`, nominal 25 km daily geostrophic grid; current-vector fallback age-gated at 72 h. | Broad current/Gulf Stream context and conditional fallback. | Not sampled by `pipeline/sites.py`. | Too coarse for inlet/channel-scale tidal flow. Do not use as a substitute for local tidal current measurements. |
| Chlorophyll | NOAA-20 VIIRS daily, nominal 4 km; cloud gaps expected. Gap-filled product disabled. | Loaded/resampled and gradient derived when available. | Not sampled by `pipeline/sites.py`. | Potential broad productivity/front context only; not direct prey or baitfish measurement. |
| Tide | NOAA CO-OPS station predictions, nearest eligible station within 120 km. | `tide_stage` supported by site scorer. | Implemented, but only if configured as a factor. | May be a timing/context factor where species-specific evidence supports it; station distance and prediction quality matter. Not equivalent to local current velocity. |
| Time of day | Astronomical sunrise/sunset at site coordinates. | `time_of_day` supported by site scorer. | Implemented, but only if configured as a factor. | Can represent light phase; biological use must be evidence-backed and should usually be a timing modifier rather than habitat suitability. |
| Calendar season | Local calendar month lookup. | `spawning_season` and `season_presence` are supported by site scorer. | Implemented, but only as month lookup. | Can represent sourced seasonal windows. Spawning, migration, nursery, and general presence must be separate labels/curves. |
| Salinity, dissolved oxygen, freshwater flow, river connectivity, prey, floating objects | No compatible, validated site-scorer inputs identified in the current configuration. | Some registry entries are planned or context-only; no general local layer is wired. | Unsupported in named-site scoring. | Do not create factors until a real source, spatial/temporal coverage, and sampling method are established. |

### Important code-path facts

- `pipeline/layers.py` loads/resamples the environmental layers described above.
- `pipeline/predict.py` computes `site_habitat` with `habitat.sample_sites(...)` and passes it into the site context.
- `pipeline/sites.py` does not read `ctx["site_habitat"]` when calculating factor scores. It appends mapped habitat summaries to output rows after a site has already been scored.
- `structure_value()` returns the catalog `site["kind"]`; it does not read `ctx["layers"]["structure_type"]`.
- `distance_to_inlet_value()` returns a constant 0.0 placeholder and must not be used as a biological measurement.
- `habitat.sample_site_habitat()` explicitly treats unmapped portions as unknown, not absent. Preserve this behavior in any future factor sampler.

## 6. Implementation decisions from this audit

1. **Do not add factors yet.** The two completed matrices clarify biology, but the site scorer and current site catalog still impose major compatibility limits.
2. **White Grunt is a plausible South Florida habitat-model candidate** once the intended site geometries include reef/hardbottom and seagrass/nursery areas and the existing FWC map coverage is measured per site.
3. **Striped Bass requires a stock/region decision and river/estuary site catalog work** before a valid site model can be defined. A single broad Atlantic/Gulf profile should not receive one generic migration or inlet factor.
4. **The next technical task is a reproducible per-site coverage report** for the FWC benthic habitat, reef/structure, ETOPO depth, MUR SST, and HF Radar layers. Report source footprint, effective grid spacing, site-buffer overlap, valid cells, mapped coverage, and unavailable/unknown reasons. Do not infer a layer's coverage from its configuration alone.
5. Keep the existing 20-profile factor settings and production behavior unchanged until the coverage report and independent validation plan are reviewed.

## Sources

- ASMFC, *Atlantic Striped Bass Board Supplemental Material*, February 2026: https://asmfc.org/wp-content/uploads/2026/01/AtlStripedBassBoardSupplemental_Feb2026.pdf
- NOAA Fisheries, Atlantic Striped Bass resources: https://www.fisheries.noaa.gov/species/atlantic-striped-bass/resources
- ASMFC, Atlantic Striped Bass habitat fact sheet: https://asmfc.org/files/Habitat/SpeciesFactsheets/AtlanticStripedBass.pdf
- USFWS, Striped Bass species account: https://www.fws.gov/species/striped-bass-morone-saxatilis
- NOAA South Atlantic EFH amendment, White Grunt section: https://repository.library.noaa.gov/view/noaa/21149/noaa_21149_DS1.pdf
- Florida Museum, White Grunt species profile: https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-grunt/
- FWC, White Grunt species profile: https://myfwc.com/wildlifehabitats/profiles/saltwater/grunt/white-grunt/
- Florida Museum, South Florida seagrass-associated fish: https://www.floridamuseum.ufl.edu/southflorida/habitats/seagrasses/life/
- ASMFC, American Shad habitat fact sheet: https://www.asmfc.org/files/Habitat/SpeciesFactsheets/AmericanShad.pdf
- FWC, American Shad monitoring and St. Johns River research: https://myfwc.com/research/freshwater/sportfish/american-shad/
- USFWS, American Shad fact sheet (2023): https://www.fws.gov/sites/default/files/documents/american-shad.pdf
- ASMFC, American Shad 2020 benchmark assessment peer review: https://www.asmfc.org/uploads/file/5f999ba1AmShadBenchmarkStockAssessment_PeerReviewReport_2020_web.pdf
- SCDNR, Atlantic Croaker species account: https://dnr.sc.gov/marine/species/atlanticcroaker.html
- NOAA/Gulf States Marine Fisheries Commission, *Biological Profile for the Atlantic Croaker Fishery in the Gulf of Mexico* (2017): https://repository.library.noaa.gov/view/noaa/39893/noaa_39893_DS1.pdf
- FWC, Atlantic Croaker species profile: https://myfwc.com/wildlifehabitats/profiles/saltwater/drums/atlantic-croaker/
- UF/IFAS, Candidate Species for Florida Aquaculture: Atlantic Croaker: https://ask.ifas.ufl.edu/publication/FA148
- ASMFC, Atlantic Sciaenid Habitat Synthesis: https://asmfc.org/wp-content/uploads/2024/12/HMS14_AtlanticSciaenidHabitats_Winter2017.pdf

