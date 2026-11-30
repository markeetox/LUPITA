# White Grunt South Florida pilot model design

**Design date:** 2026-11-30  
**Status:** Research/design only. Not activated.  
**Scope:** South Florida adult and juvenile habitat use; not a North America-wide model.

## Why White Grunt is the first pilot

White Grunt has unusually good alignment between the available South Florida habitat source and the species' documented local ecology:

- Florida Museum describes adults schooling over coral reefs and hardbottom, with juvenile use of inshore seagrass beds.
- NOAA's South Atlantic Essential Fish Habitat amendment describes reef/hardbottom, grass flats, and mangrove habitat for juveniles and adults.
- Florida Museum reports a Florida May–June spawning peak and nocturnal movement from reef refuge to nearby sandy, muddy, or grassy feeding areas.
- The FWC Unified Reef Map v2.2 covers the Florida reef tract from Martin County through the Florida Keys to the Dry Tortugas and maps broad benthic classes including Coral Reef and Hardbottom, Seagrass, Unconsolidated Sediment, Artificial, and Dredged/Excavated.

Sources:
- Florida Museum, White Grunt: https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-grunt/
- NOAA South Atlantic EFH amendment: https://repository.library.noaa.gov/view/noaa/21149/noaa_21149_DS1.pdf
- Florida Museum, South Florida seagrass habitat: https://www.floridamuseum.ufl.edu/southflorida/habitats/seagrasses/life/
- FWC Unified Reef Map v2.2 Level 0 service metadata: https://gis.myfwc.com/hosting/rest/services/Projects_FWC/UnifiedReefMapProject_v2_2/MapServer/10?f=pjson
- Existing LUPITA layer documentation: [benthic-habitat-data.md](benthic-habitat-data.md), [site-habitat-sampling.md](site-habitat-sampling.md)

## Model scope and ecological states

Do not collapse all life stages and behaviors into one habitat score.

| Ecological state | Evidence-backed habitat use | Candidate spatial representation | What it must not imply |
|---|---|---|---|
| Juvenile nursery | Inshore seagrass and shallow protected habitat | Verified seagrass polygons and adjacent shallow-water context | Seagrass mapped somewhere in a broad inlet buffer does not prove juvenile occupancy |
| Adult daytime refuge/aggregation | Coral reef and hardbottom; commonly shallow coastal reef habitat | Verified natural reef/hardbottom polygons; artificial reef features kept separately | A catalog point labelled `inlet` is not a reef |
| Adult nocturnal feeding | Adults leave reef areas after sunset and feed over nearby sand, mud, or grass | Adjacent soft-bottom/seagrass polygons linked spatially to a verified reef feature | Night feeding does not make reef habitat unsuitable or imply all nearby bottom is used |
| Florida spawning context | Florida Museum reports May–June peaks; broader South Atlantic evidence allows regional variation | Calendar context attached to region and life stage | Spawning month is not general presence, abundance, or catch probability |

## Candidate factor and data-readiness matrix

| Candidate input | Evidence status | Existing LUPITA data | Readiness | Decision |
|---|---|---|---|---|
| Adult hardbottom/reef cover | Direct/strong habitat association | FWC Unified Reef Map v2.2 Level 0; separate FWC artificial reef and reef/hardbottom layers | Broad habitat classes exist, but site geometry and per-polygon provenance/scale must be checked | First habitat diagnostic candidate; no score yet |
| Juvenile seagrass cover | Direct/strong habitat association | FWC Unified Reef Map v2.2 Level 0; other South Florida seagrass research layers may be available | Map coverage and classification scale vary; nursery use is not proven by polygon presence alone | Separate juvenile diagnostic; no score yet |
| Soft-bottom adjacency | Direct/strong nocturnal feeding context | FWC Unconsolidated Sediment class | Level 0 cannot distinguish sand from mud and cannot identify prey | Context only until finer substrate data exists |
| Depth / bottom relief | Direct/strong broad adult habitat depth context (commonly to about 24 m; occasional records deeper) | ETOPO 2022 decimated by stride 15 and resampled to SST grid | Too coarse for reef-scale depth, ledges, or relief | Do not use as a reef-scale factor; seek local high-resolution bathymetry |
| SST | Partial/context only | MUR SST plus NDBC buoy fallback | Source distance/freshness vary; surface SST is not bottom temperature | Preserve current factor only as a legacy baseline during shadow research; do not call the configured ideal a validated local optimum |
| Florida spawning season | Direct/strong seasonal context | Calendar month lookup is supported by site scorer | Month is available, but regional/life-stage semantics need explicit metadata | Diagnostic context only; no weight or gate |
| Diel behavior | Direct/strong behavioral description | Astronomical sunrise/sunset calculation exists | Can identify day/night phase, but not the movement between reef and feeding grounds | Context only; not a reef exclusion or universal bite-time score |
| Tide stage | No species-specific evidence sufficient for a factor in this review | NOAA CO-OPS tide prediction function exists | Data availability is not biological justification | Exclude from pilot model design |
| Generic front/light/tide weights | Unsupported in current profile | Existing timing block is labelled `angler_lore` | Generic NOAA homepage citation does not support the configured weights | Do not carry forward |

## Existing profile hazards to resolve before any activation

The current `data/species/white-grunt.json` has one active required/gating factor:
- `sst_c` range [18, 31] °C
- ideal [22, 29] °C
- weight 0.35
- `value_status: partly_sourced`

The notes explicitly say the ideal is partly based on a FishBase distribution-model association and is not a local South Florida catch-response or controlled physiological preference curve. However, the current `reason_template` calls it the “preferred thermal range.” That wording overstates the evidence and must be corrected before any future user-facing activation; it is not changed in this design-only step.

The current timing block is `angler_lore`, with generic light/tide/front weights and a generic NOAA homepage citation. These weights are not supported by the species-specific evidence reviewed here and must not be carried into the rebuilt model.

The site scorer's `structure_type` value is the configured site's `kind` (for example, `inlet`), not measured reef or substrate. `distance_to_inlet` in the site scorer is a placeholder constant. Neither is a usable White Grunt habitat factor.

## Geometry requirements

The existing catalog's approximate point/radius buffers are not sufficient. The pilot geometry set must be built from independently sourced features and retain:
- stable source feature ID;
- source organization, layer/service, URL, and retrieval date;
- original classification and classification level;
- source map date/scale or explicit unknown;
- geometry type and CRS;
- whether the feature is natural reef, artificial reef, seagrass, unconsolidated sediment, or another class;
- mapped coverage and unknown areas;
- spatial relationship to nearby features (for example, reef adjacent to feeding habitat) without inferring fish movement from proximity alone.

Do not dissolve unlike habitat classes into one “good habitat” polygon. Keep natural and artificial reef separate. Keep continuous and patchy seagrass distinctions where the source supports them. The FWC Level 0 map is intentionally broad and its component maps have different source dates, mapping scales, and survey methods.

## Validation requirements

Habitat mapping is not species occurrence data. Before a factor can be activated:
1. Identify independent, georeferenced White Grunt observations with date, method, life stage/size where possible, and source/ID confidence.
2. Separate presence records from survey effort and non-detections. Positive-only records cannot establish absence.
3. Avoid training and validating on the same habitat polygons or source dataset.
4. Hold out sites, dates, or survey campaigns for independent evaluation.
5. Compare adult reef association and juvenile seagrass association separately.
6. Report sample size, spatial/temporal coverage, uncertainty, and missing-data coverage.
7. Do not label any score as probability of catch.

No numeric weights, suitability curves, thresholds, gates, active flags, or scoring logic are proposed in this document.

## Next implementation steps

1. Build a research-only inventory of FWC natural reef/hardbottom, artificial reef, seagrass, and sediment features inside the South Florida pilot region. Preserve source IDs and original attributes.
2. Audit source map scale/date and geometry quality; identify overlap, gaps, and mixed-source uncertainty.
3. Define a small adult reef/hardbottom feature set and a separate juvenile seagrass feature set. Do not use inlet circles as substitutes.
4. Run the non-scoring site sampler and current FWC polygon summaries against these geometries.
5. Locate an independent occurrence/effort dataset for White Grunt before proposing a score.
6. Only after validation design is reviewed should factor configuration changes be considered.

No production profile, site catalog, score, gate, weight, ingestion, or published output was changed.


## Validation-source refinement | 2026-11-30

The separate [White Grunt validation-data audit](WHITE_GRUNT_VALIDATION_DATA_AUDIT_2026-11-30.md) identified a strong fishery-independent reef-survey source:
- SEFCRI 2012–2016: 1,360 PSUs across the five-year survey, >1.2 million fish, and White Grunt regional mean occurrence of 43.8% and density of 1.89 fish/SSU in southeast Florida.
- NOAA NCEI provides a public 2016 SEFCRI analysis-ready CSV (18 MB) and a 2021 SEFCRI analysis-ready CSV (17 MB). Both include sample coordinates, depth, habitat, subregion/stratum, species, length, and counts; survey method is a 7.5 m radius stationary point count.
- The survey data include zeros at surveyed SSUs in the analysis-ready products. A zero can be used as a non-detection only after the SSU join and data semantics are verified; a missing row is never a zero.
- The 2012–2016 report says 0–5 cm early juveniles are poorly represented by point-count methods and may reflect unsampled nursery areas or detection limitations.
- The currently exposed SECOORA FWC FIM subset includes White Grunt but is restricted to Sarasota Bay in its current subset, so it does not solve South Florida juvenile validation.

**Pilot scope is now explicitly adult reef/hardbottom first.** The juvenile seagrass nursery model remains a separate future state and is not eligible for factor activation until suitable South Florida nursery observations are found. The 2021 dataset is a promising temporal holdout if earlier observations are used for development, but it shares the NCRMP/RVC survey family and is not a fully independent survey method.

The 2016/2021 CSVs were identified but not downloaded or ingested in this environment. Row-level sample counts, species-code values, zero records, and coordinates remain unverified. No production files or settings changed.


### Preferred row-level validation source

NOAA NCEI's consolidated `CRCP_Reef_Fish_Surveys_Florida` ERDDAP table covers 2014-2024 and exposes actual station coordinates, survey date, depth, habitat, rugosity, subregion, species name/code, length, counts, time seen, and region. It is the preferred candidate for adult reef model validation and for joining observed fish to contemporaneous habitat. Its metadata is accessible, but constrained data extraction is still pending; no White Grunt row-level counts or coordinates have been inspected.

The 2016 and 2021 NCEI files remain alternate/archival sources. Do not treat them as independent of the consolidated ERDDAP dataset if they overlap in source records.


## Juvenile-stage evidence and data limits | 2026-11-30

The NOAA 2007 *Juvenile and Small Resident Fishes of Florida Bay* report adds a more detailed ontogenetic split from Lindeman (1997) Biscayne Bay research:
- Recently settled fish: attached/detached seagrass and macroalgae, invertebrate assemblages, and sedimentary habitats.
- 15–50 mm SL juveniles: similar habitats plus exposed hardbottom and red mangrove prop roots.
- Larger than 50 mm SL: mangrove prop roots and invertebrate assemblages; the cited Biscayne study did not collect them from attached seagrass/macroalgae.
- The same report records 1,606 White Grunt in Florida Bay otter-trawl collections from 1984–2001, mostly juvenile stages, but the report's spatial summaries are basin/stratum-level and cannot validate present-day Biscayne site polygons.

This changes the juvenile design: “juvenile seagrass” is too broad. The model must preserve at least recently settled, 15–50 mm SL, and >50 mm SL habitat states, with bay-specific caveats. Do not assume a single seagrass factor represents the whole juvenile life stage.

FWC's public statewide seagrass polygon service (layer 15) provides continuous/patchy categories and source date/metadata attributes. Source dates vary from 1987–2025; the compilation is complete from data available to FWRI in August 2026. Not all areas are mapped, not all polygons come from imagery, and the dataset is explicitly unsuitable for statewide time-series comparisons. Use as broad current habitat geometry only, preserve each polygon's source date, and treat unmapped areas as unknown.

FWC FIM could provide the missing estuarine juvenile survey data: monthly stratified-random estuary sampling, roughly 10,000 net deployments/year, with species, length/count, coordinates, salinity, temperature, depth, bottom type, SAV, and shore type. But SEACAR Program 69 says data access is by request and requires a valid email/organization/purpose. The exposed SECOORA subset is Sarasota Bay only. No request was initiated, consistent with the no-outreach preference.

**Pilot boundary remains:** adult reef/hardbottom model first using NOAA RVC/NCRMP data; juvenile model remains separate and deferred until suitable South Florida survey data are accessible and its stage-specific habitat states can be validated.


## Research-only RVC extraction utility added | 2026-11-30

Added `scripts/audit_white_grunt_rvc.py` with regression tests in `tests/test_white_grunt_rvc.py`. It queries NOAA NCEI's `CRCP_Reef_Fish_Surveys_Florida` table by scientific name, region, and year, then writes a local raw subset CSV and a JSON audit summary. It is not connected to production scoring and does not commit raw observations.

The script defaults to `Haemulon plumierii`, SEFCRI, 2014–2024; an alternate scientific-name argument supports the older `Haemulon plumieri` spelling if needed. It summarizes station counts, zero-only station groups, positive station groups, habitat types, depth, lengths, and coordinates. Zero-only groups remain candidate non-detections until the full station universe and source zero semantics are verified. The `-9` length sentinel is excluded from length ranges and counted separately.

Validation: full Python suite and species audit passed in [workflow run 46422372523](https://github.com/markeetox/LUPITA/actions/runs/46422372523), **346 passed, 115 warnings**.

To run when network access is available:
```bash
python scripts/audit_white_grunt_rvc.py --region SEFCRI --start-year 2014 --end-year 2024
```

The actual NOAA rows have not yet been downloaded or analyzed. This is an extraction utility, not a claim that White Grunt row counts or station coverage are already known.
