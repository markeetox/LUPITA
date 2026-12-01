# Named-site 20-species model rebuild plan

**Started:** 2026-11-30  
**Branch:** `main`  
**Scope:** rebuild the 20 existing named-site species profiles into evidence-backed, multi-factor habitat models before expanding this model family to additional species.  
**Implementation boundary:** this plan authorizes model-development work, but not unsupported biological values, speculative factors, production behavior changes, or publication of unvalidated scores.

## Goal

Replace the current temperature-only named-site pilots with 20 species-specific models that represent the ecological dimensions that actually govern where each species uses coastal sites. Models must be species-specific and, where evidence supports it, distinguish life stage, season, stock/region, and habitat type.

"More factors" is not the objective. The objective is better-supported and more useful predictions. A factor is added only when:
1. The source supports the biological relationship being modeled, not merely a species occurrence somewhere.
2. The source's life stage, season, stock, geography, and measured variable are compatible with the profile's intended use.
3. LUPITA has a real, documented input for the factor at the named site, with source timestamp/coverage/quality metadata where applicable.
4. Missing input can be handled without treating missing as absence.
5. The factor adds information beyond another factor already in the model.

No factor weight, threshold, range, ideal interval, gate, or activation state is to be inferred from a qualitative species page. Numeric calibration requires numeric evidence and a separate validation decision.

## Verified current state

All 20 profiles currently use `model: "sites"`, `site_kinds: ["inlet"]`, and exactly one active factor: `sst_c`. That factor has weight 0.35, `gate: true`, and `required: true` in every profile. The configured latitude ranges vary by species. The original 20-profile SST evidence review is in [NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md](NAMED_SITE_SST_EVIDENCE_REVIEW_2026-11-16.md).

The site scorer currently implements:
- `sst_c`: nearest eligible NDBC buoy within 40 km, otherwise nearest valid SST grid cell within 8 km.
- `tide_stage`: NOAA CO-OPS tide predictions within 120 km.
- `time_of_day`: astronomical sunrise/sunset calculation.
- `spawning_season` / `season_presence`: calendar month lookup.
- `structure_type`: currently returns the site's catalog `kind`, not measured substrate or benthic habitat.
- `distance_to_inlet`: currently returns a placeholder constant 0.0 and must not be used as a real measurement.

The site scorer does not yet sample the environmental grids already loaded by the broader pipeline, such as bathymetry/depth, bottom slope/curvature, mapped structure/habitat, chlorophyll, and currents. The registry lists additional factors, but registry presence does not mean the named-site scorer can evaluate them.

The current site catalog is dominated by inlet/cut/flat/bridge point features, each represented by an approximate point and radius. It is not a navigational chart or a complete habitat map. Most of the 20 profiles are currently restricted to inlet sites; site-kind expansion must be species- and evidence-driven.

## Model design rules

### Evidence levels
- **Direct/strong:** species-specific field study or validated assessment directly measures the factor in a relevant life stage, region, and habitat.
- **Transferable/partial:** species-specific evidence exists but differs in life stage, stock, geography, season, or measured depth layer.
- **Context only:** species account or ecological description supports a hypothesis but not a numeric response.
- **Unsupported:** no adequate evidence found. Do not activate as a scoring factor.

### Factor roles
- **Habitat eligibility:** hard exclusions only where a well-supported requirement makes the site biologically unsuitable (for example, incompatible habitat class or out-of-range geography). A hard gate must not be created from weak evidence.
- **Suitability:** continuous factors with evidence-supported response curves, such as depth or temperature. Use numeric response curves only where the source supports their shape and bounds.
- **Seasonality:** species- and life-stage-specific windows, distinguishing spawning, migration, nursery use, and general presence. Do not collapse them into one generic "best season".
- **Feeding opportunity / timing:** tide, light, currents, and prey-related proxies. Treat as context or timing modifiers unless direct evidence supports a habitat-suitability effect.
- **Context-only variables:** prey, turbidity, dissolved oxygen, salinity, and other variables stay out of scoring until the data layer is reliable and evidence supports the species relationship.

### Spatial sampling
When a named site is evaluated against gridded environmental layers, sample the site's actual geometry/radius rather than blindly taking one pixel at its center. Record valid-cell count, coverage, resolution, source timestamp, and a robust summary statistic. Do not let a coarse offshore grid masquerade as precise inlet-scale current or bathymetry data. A site factor should return unavailable when coverage or resolution is inadequate.

### Missing data and uncertainty
- Missing data is unknown, never zero and never evidence of absence.
- Optional factors may be omitted with explicit coverage accounting.
- Required factors may only be required when the input is genuinely necessary and sufficiently available for the profile's intended geography.
- Provisional or partial evidence must remain visible in diagnostics.
- No score is to be presented as a probability of catching a fish.
- Validate with independent observations and holdout periods/sites before promoting a model.

## Species-specific model research queue

This is the initial ecological-factor hypothesis list, not an approved factor activation list. The sources are research starting points; numeric settings still require claim-level review.

| Species | Highest-priority ecological dimensions to investigate | Main caution |
|---|---|---|
| American shad | Anadromous migration timing; freshwater/estuary access; river/inlet connectivity; life-stage seasonality | Stock and river-specific behavior; coastal inlet presence is not equivalent to spawning habitat |
| Atlantic croaker | Bottom depth; mud/sand/detritus substrate; salinity; seasonal inshore/offshore movement; spawning season | Juvenile and adult habitat differ; some populations are regionally north of much of South Florida |
| Blacktip shark | Nursery vs adult habitat; shallow depth; salinity; season/migration; coastal/bay habitat | Do not apply juvenile nursery conditions to adult migration or vice versa |
| Bluefish | Seasonal migration; open-coast/estuary use; temperature; current/prey aggregation context; depth | Highly mobile schooling predator; prey concentration is not directly measured |
| Bull shark | Salinity/freshwater influence; shallow depth; estuarine habitat; season; dissolved oxygen if defensible data exist | Life stage and rainfall/freshwater regime strongly affect habitat use |
| False albacore | Coastal pelagic habitat; seasonal migration; SST; current fronts and bait availability | Distribution-derived thermal estimates are not physiological preference; inlets may be poor proxies |
| Ladyfish | Estuary/bay/mangrove habitat; salinity tolerance; channel current; shallow bars/eddies; season | Broad tolerance does not define a narrow optimum |
| Lane snapper | Reef/hard structure; seagrass nursery habitat; depth; life stage; spawning season | Juvenile inshore habitat differs from adult offshore structure use |
| Scup | Structured bottom/reef/mussel habitat; depth; seasonal migration; temperature | Northern distribution and offshore wintering make South Florida transfer inappropriate |
| Spanish mackerel | Seasonal migration; SST; open water/reef/grass habitat; schooling/prey/current context | Mobile schools and prey availability cause rapid local changes |
| Spinner shark | Seasonal migration; pupping/nursery habitat; shallow coastal depth; life stage | Existing Florida nursery temperature evidence is very small and stage-specific |
| Spot | Muddy substrate; estuarine salinity; channel depth; seasonal movement; life stage | Conflicting southern Florida distribution evidence; verify local occurrence before scoring |
| Spotted seatrout | Seagrass/sand habitat; shallow/deeper seasonal shifts; salinity; spawning season; tide/light context | Regional spawning windows vary; spawning behavior must not be treated as year-round presence |
| Striped bass | Anadromous migration; river/estuary connectivity; seasonal spawning; salinity and temperature | Distinct Atlantic/Gulf populations and life-history strategies |
| Summer flounder | Sandy/muddy bottom; depth; seasonal inshore/offshore migration; life stage | Primarily Mid-Atlantic; South Florida relevance is limited and must be checked |
| Tautog | Reef/wreck/rock structure; depth; seasonal movement; juvenile vegetation/nursery habitat | Northern abundance; southern populations can have shorter or different migrations |
| Tripletail | Floating structure/objects; seasonal Florida presence; nearshore/offshore habitat; life stage | Floating objects are not represented by current static site kinds; do not substitute generic reef structure |
| Weakfish | Eelgrass-edge habitat; estuary/bay depth; seasonal migration; spring spawning window | Species identity and southern range/hybridization caveats |
| White grunt | Reef/hardbottom and seagrass habitat; depth; seasonal/spawning context | Adult reef use and juvenile nursery habitat differ; modeled thermal estimates are not local response curves |
| Winter flounder | Soft sediment; shallow spawning habitat; seasonal inshore/offshore migration; daytime feeding; salinity/DO | Primarily northern; a broad range endpoint in Georgia does not imply common South Florida habitat |

## Implementation sequence

### Phase 1 — Evidence and data audit
1. Complete species-by-species evidence matrices for all 20, separating adult, juvenile, spawning, and nursery use.
2. Identify the exact response supported by each source: occurrence, abundance, preference, tolerance, migration cue, or spawning condition.
3. Audit the site catalog and available GIS/environmental layers for actual coverage at each named site.
4. Map every candidate biological dimension to an existing or missing data source and quantify spatial/temporal resolution.
5. Mark unsupported factors as research needs, not zeros.

### Phase 2 — Named-site data plumbing
1. Implement robust sampling of existing gridded layers at site geometries, with coverage and resolution diagnostics.
2. Wire only supported layers into the site scorer: depth, bottom slope/curvature, mapped habitat/structure, and usable currents where resolution supports the site scale.
3. Replace `structure_type`'s site-kind shortcut with actual mapped habitat semantics before using it biologically.
4. Keep `distance_to_inlet` out until it uses a real, validated geometry calculation.
5. Add salinity, dissolved oxygen, turbidity, or other new sources only after coverage and provenance audits.

### Phase 3 — Species model construction
1. Build each profile from its evidence matrix; do not use a universal factor template.
2. Keep spawning, migration, nursery, and general habitat use distinct.
3. Define evidence-backed factor curves and thresholds, with source-specific notes and status.
4. Choose weights only after considering evidence quality, biological importance, redundancy, and validation.
5. Keep hard gates rare and strongly justified.
6. Include explicit model-scope metadata and diagnostics.

### Phase 4 — Validation
1. Create a reproducible test set of confirmed positive observations and sampled non-detections where available.
2. Keep opportunistic catch reports separate from standardized survey data.
3. Use spatial and temporal holdouts to avoid training and testing on the same sites or seasons.
4. Evaluate ranking/ discrimination, calibration where possible, coverage, false exclusions, and performance by life stage/region.
5. Compare against the current SST-only baseline.
6. Do not promote any model based only on passing JSON validation.

### Phase 5 — Controlled release and expansion
1. Run all 20 in shadow/evaluation mode first.
2. Compare predictions with observations and document failure modes.
3. Promote only models that meet explicit validation criteria.
4. Expand to the next species cohort using the same evidence and validation standard.

## First source leads checked on 2026-11-30

These sources illustrate why the models need multiple ecological dimensions; they are not blanket approval to activate factors.

- **Atlantic croaker:** SCDNR species account describes adult mud/sand/oyster/live-bottom habitat, moderate salinity, juvenile low-salinity muddy upper estuaries, deeper overwintering channels, and fall/winter offshore spawning: https://dnr.sc.gov/marine/species/atlanticcroaker.html. NOAA Gulf profile also discusses depth and soft substrate, with life-stage differences: https://repository.library.noaa.gov/view/noaa/39893/noaa_39893_DS1.pdf. ASMFC habitat synthesis discusses salinity and substrate: https://asmfc.org/wp-content/uploads/2024/12/HMS14_AtlanticSciaenidHabitats_Winter2017.pdf.
- **Blacktip shark:** FWC describes spring/early-summer shallow-bay pupping, juvenile use of barrier-island/marsh/estuarine habitat, and seasonal migration: https://myfwc.com/research/saltwater/sharks-rays/shark-species/blacktip/. NOAA Florida nursery table reports temperature, salinity, depth, clarity, dissolved oxygen, and bottom type by life stage: https://repository.library.noaa.gov/view/noaa/56522/noaa_56522_DS1.pdf.
- **Bull shark:** A Florida nursery acoustic study reports tracked habitat use across depth, temperature, salinity, dissolved oxygen, and habitat types, and found salinity notably associated with space use: https://onlinelibrary.wiley.com/doi/10.1080/19425120.2012.756438. A Caloosahatchee telemetry study found salinity and freshwater inflow strongly influenced young-shark distribution: https://doi.org/10.3354/ab00030.
- **Ladyfish:** Florida Museum describes brackish lagoons/bays, mangroves, channel currents, shallow bars/eddies, depth, and broad temperature tolerance: https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/ladyfish/.
- **Lane snapper:** FWC describes coastal structure, juvenile grass beds/shallow reefs, South Florida prevalence, and March–September spawning: https://myfwc.com/wildlifehabitats/profiles/saltwater/snapper/lane-snapper/. Gulf EFH assessment distinguishes juvenile grass/reef/soft-bottom use from adult offshore sand/channel/bank/structure habitat: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P101FZA4.TXT.
- **Scup:** NOAA describes seasonal migration and use of rocky ledges, artificial reefs, mussel beds, sand, mud, and eelgrass: https://www.fisheries.noaa.gov/species/scup/science.
- **Spanish mackerel:** FWC describes grass/reef habitat, Florida seasonal migration, and spring–summer offshore spawning: https://myfwc.com/wildlifehabitats/profiles/saltwater/mackerel/spanish-mackerel/. ASMFC documents schooling, open-water/reef/estuary use, and seasonal migration: https://asmfc.org/species/spanish-mackerel/.
- **Spotted seatrout:** FWC describes sand/seagrass, inshore spawning March–November, and movement to deeper still water in colder months: https://myfwc.com/wildlifehabitats/profiles/saltwater/drums/spotted-seatrout/. Florida Museum describes shallow estuarine habitats, seagrass, deeper seasonal pockets, spawning at night, and tidal associations: https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/spotted-seatrout/.
- **Summer flounder:** FWC and NOAA describe a bottom-dwelling fish using sandy substrates and seasonal inshore/offshore movement: https://myfwc.com/wildlifehabitats/profiles/saltwater/flounder/summer-flounder/ and https://www.fisheries.noaa.gov/species/summer-flounder/science.
- **Tautog:** ASMFC and Massachusetts DMF describe structured habitat, seasonal movement, juvenile vegetated nursery use, adult reef/wreck/rock use, and spring/summer spawning: https://asmfc.org/species/tautog/ and https://www.mass.gov/info-details/learn-about-tautog.
- **Tripletail:** FWC describes association with floating objects such as buoys and channel markers, use of bays/estuaries/offshore waters, and Florida spring–fall presence: https://myfwc.com/wildlifehabitats/profiles/saltwater/tripletail/.
- **Weakfish:** ASMFC describes spring inshore/northward migration, April–June spawning, fall offshore/southward migration, and adult association with eelgrass-bed edges: https://asmfc.org/species/weakfish/.
- **Winter flounder:** NOAA describes winter/spring inshore spawning, eggs on sand/algal mats, daytime feeding, soft-bottom habitat, and a range concentrated north of Delaware Bay: https://www.fisheries.noaa.gov/species/winter-flounder.

## Current disposition

- No profile factor values or runtime behavior changed as part of this planning pass.
- No new factors have been activated.
- No production outputs or published data were changed.
- Next task: finish the remaining species source matrices, then audit actual layer/site coverage before implementation.


## Follow-up source findings | 2026-11-30

Additional public sources clarify several of the remaining species' ecological dimensions:

- **American shad:** USFWS describes anadromous migration from the ocean into natal freshwater rivers, with Florida adults returning as early as November; peak spawning is around 18.5°C and commonly occurs from sundown to midnight. This supports river-connectivity and migration/spawning timing concepts, not a generic inlet temperature preference. https://www.fws.gov/sites/default/files/documents/american-shad.pdf
- **Bluefish:** NOAA describes seasonal north/south migration, large schools, adults using inshore and offshore waters, and juvenile habitat progression from continental-shelf surface waters to estuarine/nearshore habitat. Potential model dimensions include season, life stage, coastal/open-water context, and prey/current context. https://www.fisheries.noaa.gov/species/bluefish
- **False albacore:** NC DEQ describes size-based schools migrating north through coastal waters in spring and south in fall/winter, with offshore spawning in water deeper than 100 ft. This supports seasonal migration and offshore habitat context, not inlet suitability or a validated thermal optimum. https://www.deq.nc.gov/about/divisions/marine-fisheries/public-information-and-education/species-profiles/false-albacore
- **Spinner shark:** FWC describes a migratory species in inshore/offshore waters, higher-salinity preference, juveniles following tides into lower portions of bays, and nearshore pupping. Florida Museum describes spring/summer inshore movement for reproduction/feeding and juvenile tide-following while avoiding low salinity. This is a strong reason to distinguish juvenile nursery use from adult movement. https://myfwc.com/wildlifehabitats/profiles/saltwater/sharks/spinner-shark/ and https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/spinner-shark/
- **Spot:** SCDNR describes adult estuary/tidal creek/shallow-coast use over mud or sand-mud, with juveniles using lower-salinity tidal creeks, mud/detritus, and seagrass; yearlings move toward deeper lower-estuary/inlet water. VIMS notes estuarine feeding/nursery use and limited fishery off southern Florida. Florida Museum has a South Florida distribution record, so local presence should be evaluated from records rather than inferred from broad range statements. https://www.dnr.sc.gov/marine/species/spot.html; https://www.vims.edu/research/units/programs/multispecies_fisheries_research/speciesofinterest/spot.php; https://www.floridamuseum.ufl.edu/discover-fish/florida-fishes-gallery/spot/
- **Striped bass:** the existing SST review's spawning-temperature evidence is not enough for a coastal site model. The next source pass must separate riverine spawning runs, estuarine staging, resident coastal stocks, and migratory Atlantic stocks. Do not treat all populations as one model without stock/region scope.
- **White grunt:** the source review supports broad adult occurrence and model-derived temperature context, but the habitat-factor matrix still needs a stronger life-stage-specific reef/vegetation and depth source before factor selection. Keep as a research item, not an assumed reef-only score.
- **Winter flounder:** NOAA describes shallow inshore winter/spring spawning, eggs on sand/algal mats, daytime feeding, and use of mud/sand/clay/gravel bottoms; its range is concentrated north of Delaware Bay. This supports season, substrate, and day/night context, but not a South Florida deployment. https://www.fisheries.noaa.gov/species/winter-flounder

## Site catalog compatibility issue

All 20 profiles currently restrict `site_kinds` to `["inlet"]`, while the catalog contains inlet, cut, flat, and channel-bridge points. Several species' documented core habitats are not inlet habitats: tautog need rocky/reef/wreck/shell structure; tripletail associate with floating objects; scup use reefs/mussel beds/structured bottoms; flounders depend on bottom substrate and depth; shad require river connectivity. This mismatch must be addressed before factor scoring. Do not solve it by broadening `site_kinds` to every point type. Add a site class only when its geometry and biological meaning are documented, and keep unsupported site types out of the model.

## Evidence matrix completion status

The first public-source pass now identifies candidate dimensions for most species, but it is not yet a completed claim-level evidence matrix. Still required before factor activation:
- exact life-stage and geographic applicability for each source;
- whether the observation is occurrence, abundance, preference, tolerance, or movement;
- the actual variable and vertical layer measured (surface vs bottom);
- whether the current named-site dataset can measure the variable at adequate resolution;
- the validation dataset and holdout strategy for each model.

No factor was activated or numerically calibrated by these literature leads.


## Evidence phase completion update | 2026-11-30

The claim-level evidence matrix phase is complete for all 20 named-site species. See [NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md](NAMED_SITE_20_EVIDENCE_MATRIX_2026-11-30.md). The matrix separates direct/strong, transferable/partial, context-only, and unsupported-by-current-system claims; it also records life stage, region/stock, season, and model implications.

The latest published data snapshot audit is in [NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md](NAMED_SITE_20_LAYER_COVERAGE_SNAPSHOT_2026-11-30.md). A blocking production issue was found: `score_sites()` filters `lat_range` but not `lon_range`. Across the 20 published outputs, 52 of 185 species-site rows fall outside configured longitude ranges, affecting 18 profiles. Do not use those rows for calibration or validation. The minimal correction requires explicit approval because it changes site eligibility.

Other evidence-phase findings:
- The FWC Unified Benthic Habitat summaries are already sampled/displayed for 8 South Florida site buffers, but are not consumed by `score_site`.
- Every one of the 20 profiles still has only one active factor (`sst_c`) and Low confidence in the latest published snapshot. `environmental_data_coverage: 1.0` reflects availability of that sole factor, not full habitat/environment coverage.
- FWC habitat coverage is unknown for unmapped buffers; it is not evidence of habitat absence.
- Several species require site geometries absent from the current inlet-only catalog: river reaches/flow corridors (American Shad, Striped Bass), reef/hardbottom and seagrass (White Grunt, Lane Snapper, Tautog), floating Sargassum/buoys (Tripletail), and northern shelf/estuary habitat (Scup, Flounders).

Next phase:
1. Resolve the longitude filter defect with approval and regression tests.
2. Define stock/region/life-stage scopes and candidate site geometry for each species.
3. Implement a reusable, non-scoring site-layer sampling diagnostic with provenance, timestamp, resolution, vertical layer, valid-cell coverage, and explicit unknown status.
4. Audit coverage for relevant existing layers by site; use FWC summaries as shadow diagnostics only.
5. Design factors and validate against independent observations/holdouts before any activation or numeric calibration.

No species settings or production behavior changed during the evidence phase.


## Non-scoring sampler implementation update | 2026-11-30

Implemented `pipeline/site_sampling.py` with unit coverage in `tests/test_site_sampling.py`. The helper samples grid-cell centers within a site's circular buffer and reports counts, valid coverage, min/p10/median/p90/max, nearest valid-cell distance, aligned-grid spacing, and caller-provided source provenance (dataset, timestamp, native resolution, vertical layer). It never substitutes a nearest cell, imputes missing data, or scores suitability. Unknown remains unknown.

Full Python suite and species audit passed in [workflow run 46420320681](https://github.com/markeetox/LUPITA/actions/runs/46420320681): 341 passed, 115 warnings.

Important resolution distinction for future adapters:
- The environmental pipeline resamples several source products to the SST common grid. The resulting coordinate spacing is not the source's native resolution.
- Configured NOAA HF Radar is described as 2 km, but its current vectors are resampled to the SST grid before downstream use.
- The altimetry fallback is described as 25 km.
- Chlorophyll is described as 4 km before its configured stride-5 request; the aligned grid does not restore the original detail.
- ETOPO 2022 15-arc-second data is requested at stride 15, approximately 3.75 arc-minutes, and the configuration explicitly warns that it is not reef-scale or shallow-flat bathymetry.
- FWC Unified Reef Map site summaries are separately sampled at 250 m with 4x sub-sampling, and its January 2025 release contains component datasets with varying source dates.

These source-resolution notes come from `config/sources.json`. The diagnostic adapter must report native source resolution and aligned-grid spacing as separate fields; never claim that resampling created finer environmental information.

The sampler is not yet wired to scoring or production outputs. Next: build source-specific adapters and a reproducible site-by-layer diagnostic report; then resolve candidate site geometries and validation. The longitude filter defect remains untouched pending explicit approval.


## Named-site geometry audit update | 2026-11-30

Added [NAMED_SITE_20_SITE_GEOMETRY_MATRIX_2026-11-30.md](NAMED_SITE_20_SITE_GEOMETRY_MATRIX_2026-11-30.md). All 20 profiles currently allow only `inlet`, but the 26-point catalog includes 8 South Florida inlet-kind points, 4 cuts, 3 flats, 1 channel/bridge point, and 10 non-South-Florida inlet points. Catalog positions are approximate orientation/snook-site buffers, not surveyed habitat polygons.

The species require distinct geometry families: river connectivity, estuarine nursery, shallow benthic flats, reef/hardbottom, coastal pelagic/shelf, floating surface structure, and northern regional habitats. Do not treat all catalog points or kinds as interchangeable. The 4 cuts, 3 flats, and bridge point are currently excluded from the 20 profiles because their `site_kinds` only include `inlet`.

A South Florida habitat pilot should begin with purpose-defined reef/hardbottom and seagrass geometries for a selected species (White Grunt or Lane Snapper are candidates), not with generic inlet buffers. The FWC map can inform broad mapped coverage but does not itself validate each point as a reef or grass habitat site.

No site or profile changes made. The longitude filter correction remains separate and pending explicit approval.


## First pilot selection | White Grunt | 2026-11-30

Selected White Grunt as the first South Florida habitat-model pilot. Design: [WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md](WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md).

Rationale: direct Florida habitat evidence for adult reef/hardbottom use, juvenile inshore seagrass use, daytime reef aggregation, nocturnal feeding movements over adjacent soft bottom, and a Florida May–June spawning peak aligns with the existing FWC Unified Reef Map v2.2 footprint. The design keeps life-stage and behavioral states separate and treats the map as broad habitat context, not species occupancy.

No factor values or settings are proposed. A misleading current SST reason template (“preferred thermal range”) is flagged because the profile's own notes say the ideal interval is not a locally validated optimum. Existing generic timing weights and placeholder site factors are excluded.

Next: inventory actual FWC habitat/reef feature geometries and metadata, then find independent occurrence/effort data for validation. No production behavior changed.


## White Grunt validation data identified | 2026-11-30

See [WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md](WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md) and [WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md](WHITE_GRUNT_SOUTH_FLORIDA_PILOT_DESIGN_2026-11-30.md).

The SEFCRI 2012–2016 fishery-independent reef assessment provides a strong regional adult-reef baseline: 1,360 PSUs, >1.2 million fish, 177 m² SSUs, Martin County to Government Cut, and White Grunt mean occurrence 43.8% / density 1.89 fish per SSU in southeast Florida. NOAA NCEI also publishes 2016 and 2021 SEFCRI analysis-ready CSVs with survey coordinates, depth, habitat, rugosity/habitat class, species, length, and counts.

The data can support an adult reef/hardbottom pilot and a temporal holdout, subject to row-level ingestion and validation. Early juveniles (0–5 cm) are poorly represented in the reef point-count method, so the juvenile seagrass state remains separate and deferred until South Florida nursery observations are found. The exposed SECOORA FIM subset is Sarasota Bay only and does not fill that local nursery gap.

The 2016/2021 files were identified but not downloaded in this environment; no raw data have been ingested. Before factor activation, verify species code, zero-row semantics, survey effort/SSU joins, and coordinates. No production settings changed.


## NOAA RVC consolidated ERDDAP source identified | 2026-11-30

The validation-data audit now identifies NOAA NCEI's `CRCP_Reef_Fish_Surveys_Florida` ERDDAP table as the preferred candidate for the adult reef pilot. It covers 2014-2024 and exposes station-level coordinates/date, depth, habitat, rugosity, subregion, species, length, count, time seen, and region. Row-level White Grunt extraction is still pending because the constrained query could not be retrieved in this environment. Do not count the 2016/2021 archive files as independent if they overlap the consolidated table.


## White Grunt juvenile model scope refinement | 2026-11-30

The 2007 NOAA Florida Bay juvenile fish report and Lindeman (1997) Biscayne Bay evidence require at least three separate juvenile habitat states: recently settled, 15–50 mm SL, and >50 mm SL. Habitat use changes by stage, including attached/detached seagrass and macroalgae, invertebrate assemblages, sediment, exposed hardbottom, and mangrove prop roots. A single generic seagrass factor is not defensible.

FWC Statewide Seagrass layer 15 offers public polygon geometry with source date/metadata and continuous/patchy classes, but source dates vary (1987–2025), not all areas are mapped, and the compilation is not appropriate for statewide time-series comparisons. FWC FIM Program 69 could supply fish length/count/location and habitat observations across estuaries, but data access is request-based and requires email/organization/purpose; no outreach was initiated. The currently exposed SECOORA subset is Sarasota Bay only.

Adult reef/hardbottom remains the first pilot using NOAA RVC/NCRMP observations. Juvenile model work remains a separate deferred stage until suitable local survey data are accessible and validated. No production factor changes.


## White Grunt RVC extraction utility | 2026-11-30

Added `scripts/audit_white_grunt_rvc.py` and `tests/test_white_grunt_rvc.py`. This research-only tool queries NOAA NCEI's consolidated RVC ERDDAP table by scientific name, region, and year; saves local CSV/JSON audit outputs; and does not connect to scoring or publish raw observations. It defaults to White Grunt (`Haemulon plumierii`), SEFCRI, 2014–2024. Zero-only station groups are explicitly provisional until the complete station universe is verified; missing rows are not absences. The `-9` length sentinel is excluded from length ranges.

Full tests and species audit passed in [workflow run 46422372523](https://github.com/markeetox/LUPITA/actions/runs/46422372523): 346 passed, 115 warnings.

Actual NOAA row-level data has not yet been downloaded. Next: execute this extractor in a network-enabled environment, verify species spelling, station universe, zero semantics, habitat codes, and survey-year coverage, then construct a holdout validation table. No production profile or score changes.


### Extraction implementation update | 2026-12-01

The research-only extractor now correctly skips and validates the units row in NOAA ERDDAP `.csv` responses. A manual workflow is available at `.github/workflows/white-grunt-rvc-audit.yml`; it accepts region, exact/alternate scientific name, and year range, then uploads CSV/JSON outputs as a 14-day artifact. Python CI validation is tracked in [run 46670083298](https://github.com/markeetox/LUPITA/actions/runs/46670083298). Actual row-level extraction remains pending. No profile, scoring, or published data changes.
