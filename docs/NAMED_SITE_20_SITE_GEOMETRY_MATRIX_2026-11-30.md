# Named-site 20-species geometry and site-eligibility matrix

**Audit date:** 2026-11-30  
**Scope:** Read-only review of the 20 named-site species profiles and `config/places.json`.  
**Purpose:** Define the physical site geometries needed before multi-factor models are designed. This is not a site-selection approval or a production configuration change.

## Current catalog reality

All 20 named-site profiles currently declare:
- `model: "sites"`
- `site_kinds: ["inlet"]`
- `lon_range: [-100, -50]`

The site catalog itself contains 26 approximate point locations:
- 8 South Florida inlet points
- 4 South Florida cuts
- 3 South Florida flats
- 1 South Florida channel/bridge point
- 10 non-South-Florida inlet points

The catalog note explicitly says these are approximate positions (about 1 km), intended for orientation and as snook sites, and **not for navigation**. Each location is represented for display/scoring as a circular radius around its point, not as a surveyed habitat polygon or a true channel/reef/flat boundary.

Because every species profile currently allows only `inlet`, the 4 cuts, 3 flats, and 1 channel/bridge point are not eligible for these 20 profiles, even where those geometries could be relevant to the species. The existing profiles also lack region-specific site kinds beyond this generic inlet filter.

The separate FWC Unified Reef Map layer can describe broad benthic composition for mapped South Florida buffers. It does not turn the approximate inlet point into a verified reef, grass flat, channel edge, nursery polygon, or river reach.

## Species geometry requirements

| Species | Ecologically relevant site geometry to represent | Current catalog fit | Missing geometry / evidence before a model |
|---|---|---|---|
| American Shad | Connected river mouths, tidal river reaches, freshwater migration corridors, spawning reaches | Inlet point is only a coastal-access proxy | Connected river/estuary network and spawning reach geometry; life-stage and river connectivity |
| Atlantic Croaker | Tidal creeks, estuary channels, mud/sand-mud flats, lower-estuary and coastal bottom | Inlet point is a partial estuary-mouth proxy | Verified soft-bottom/creek/estuary polygons and salinity/depth context |
| Blacktip Shark | Shallow coastal bays, estuarine nursery areas, beaches, coastal shelf | Inlet point is a partial coastal corridor proxy | Nursery-area polygons, life-stage separation, shallow-water bathymetry and estuary context |
| Bluefish | Open coast/shelf, estuary mouths, migration corridors, prey/current aggregation areas | Inlet point is a limited migration/access proxy | Coastal-pelagic spatial support and defensible prey/current aggregation context |
| Bull Shark | River mouths, estuarine salinity gradients, shallow bays, tidal rivers | Inlet point is a partial estuary-access proxy | River and estuary network geometry, salinity/freshwater inputs, life-stage context |
| False Albacore | Coastal pelagic shelf, nearshore fronts, bait aggregation and migration corridors | Inlet point is a poor proxy for pelagic habitat | Offshore/coastal grid cells and front/bait context; do not use inlet proximity as habitat |
| Ladyfish | Estuarine channels, river bends, bars/eddies, mangrove and marsh nursery edges | Inlet/cut points partially represent channel access; non-inlet sites are currently excluded | Creek/channel/river geometry, mapped mangrove/marsh edges, salinity gradient and age-0 nursery coverage |
| Lane Snapper | Juvenile seagrass/mangrove/shallow-reef nursery; adult natural/artificial reef and offshore hardbottom | Inlet point is a weak proxy; FWC benthic layer offers broad context at some South Florida buffers | Separate juvenile/adult site classes, verified reef/hardbottom/seagrass polygons, depth and bottom context |
| Scup | Northeast/Mid-Atlantic shelf, estuarine summer spawning/nursery, offshore winter shelf, mussel/reef/rock bottom | Current catalog has almost no appropriate northern shelf coverage | Regional northern shelf and estuary sites, seasonal offshore/inshore coverage, benthic structure |
| Spanish Mackerel | Coastal pelagic waters, reef/grass edges, inlet mouths, schooling and bait corridors | Inlet point is a partial nearshore corridor proxy | Nearshore/offshore habitat coverage and defensible prey/current context |
| Spinner Shark | Coastal shelf, shallow pupping/nursery habitat, migration corridors | Inlet point is a partial coastal access proxy | Verified nursery/pupping area geometry and life-stage-specific coverage |
| Spot | Tidal creeks, muddy upper/lower estuary, shallow coastal bottom, offshore spawning grounds | Inlet point is only a lower-estuary/coastal access proxy | Muddy creek/estuary geometry, salinity/depth, offshore spawning separation; local South Florida occurrence verification |
| Spotted Seatrout | Seagrass/sand flats, mangrove edges, channels, seasonal deeper refuges | Flats and cuts exist in catalog but are excluded by `site_kinds: ["inlet"]` | Site-kind eligibility review, seagrass/flat polygons, channel edges, regional/seasonal habitat |
| Striped Bass | Connected rivers, estuaries, spawning reaches, migration corridors; stock-specific coastal areas | Inlet point is not a riverine spawning or nursery site | Stock-specific river/estuary network, migration connectivity, spawning reach geometry |
| Summer Flounder | Sandy/muddy bottom, bays/estuaries, nearshore shelf and offshore winter habitat | Inlet point is a poor bottom-habitat proxy | Atlantic regional bottom substrate/depth and seasonal inshore/offshore site coverage |
| Tautog | Rocky reefs, boulders, wrecks, jetties, mussel/oyster beds; juvenile eelgrass/macroalgae cover | Inlet point is a poor structure proxy | Northern Atlantic reef/wreck/rock and juvenile vegetation site geometries; bottom relief |
| Tripletail | Floating buoys, weed lines, flotsam/Sargassum, nearshore/offshore surface corridors | Inlet point is not floating-object habitat | Time-varying floating-object/Sargassum geometry and surface-current context |
| Weakfish | Deep estuary channels, eelgrass edges, oyster/rock structure, nearshore Atlantic | Inlet point is a partial estuary-mouth proxy | Estuary/river channel and habitat-edge geometry; Florida species-ID/hybrid validation |
| White Grunt | Natural/artificial reef and hardbottom; juvenile seagrass nursery | Inlet point is a poor reef proxy; FWC mapped habitat summaries exist at 8 South Florida buffers | Purpose-built reef/grass site geometries, stage-specific habitat use, depth/relief validation |
| Winter Flounder | Northern shallow estuaries and soft-bottom spawning habitat; seasonal shelf movement | Current catalog provides no useful northern estuary/soft-bottom site set | Northern stock-specific estuary/shelf sites and soft-bottom habitat geometry |

## Geometry classes needed

The 20 species imply at least these distinct geometry families:

1. **River connectivity:** river mouth, tidal river reach, freshwater corridor, spawning reach.
2. **Estuarine nursery:** bay/estuary polygon, tidal creek, salinity zone, mangrove/marsh edge.
3. **Shallow benthic flats:** seagrass, sand, mud, oyster, channel edge and depth strata.
4. **Reef and hardbottom:** natural reef, artificial reef, wreck, hardbottom, relief and adjacent soft bottom.
5. **Coastal pelagic and shelf:** nearshore/offshore cells, shelf depth bands, migration corridors, front/bait context.
6. **Floating surface structure:** buoys, weed lines, Sargassum and flotsam, with timestamped geometry.
7. **Northern regional habitats:** stock-specific estuary and shelf sites outside the South Florida FWC habitat-map footprint.

These families are not interchangeable. A point classified as an inlet cannot stand in for a river reach, reef polygon, seagrass nursery, or pelagic water mass merely because it is nearby.

## Required handling before model construction

- Keep `config/places.json`'s current point locations as orientation proxies only unless their geometry is independently verified for a specific use.
- Define site geometry and species eligibility separately. A site may be relevant to one life stage and not another.
- Do not broaden every profile to include all existing `cut`, `flat`, or `channel_bridge` points. First validate what each point actually represents and whether the species uses that habitat.
- Use the FWC benthic layer only within its mapped footprint. Unmapped coverage is unknown, not absence.
- Use high-resolution local habitat geometry for reef/grass/soft-bottom models; ETOPO's configured decimated bathymetry is regional context, not reef-scale relief.
- Do not use the current `structure_type` site-scorer shortcut as a substrate factor: it returns the site's catalog kind, not mapped structure.
- Do not use `distance_to_inlet` in site scoring: the current site function returns a placeholder constant.
- Preserve stock/region, life stage, season, and vertical layer in each site's metadata and any later validation set.
- The longitude filter defect remains a separate production eligibility issue. The 52 out-of-range published rows remain excluded from calibration until corrected with approval.

## Recommended implementation order

1. Fix/approve the longitude eligibility behavior separately from geometry work.
2. Select one South Florida pilot species with the strongest local evidence and mapped habitat support; White Grunt and Lane Snapper are candidate habitat pilots, but current inlet points are not sufficient habitat definitions.
3. Define a small, verified site geometry set for that pilot (reef/hardbottom and seagrass as distinct features).
4. Run the non-scoring site-layer sampler and FWC polygon summaries on those geometries.
5. Compare diagnostics with independent occurrence/habitat observations before factor design.
6. Repeat for the remaining South Florida estuary and coastal species, then northern/Atlantic species with appropriate regional data.

No site catalog, profile, factor, scoring, ingestion, or production output was changed by this audit.
