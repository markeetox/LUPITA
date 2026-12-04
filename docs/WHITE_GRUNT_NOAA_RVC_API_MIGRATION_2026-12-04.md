# NOAA RVC API server migration discovery

Date: 2026-12-04  
Scope: Research-only source discovery for White Grunt parent SSU validation

## Finding

The NOAA-SEFSC maintained RVC R package documents a server migration in February 2026. Its current README (package version 2.0.0) tells users to reinstall the package if they encounter a server-not-found error and identifies the updated repository as the installation source:

- Repository: https://github.com/jeremiaheb/rvc
- README: https://github.com/jeremiaheb/rvc/blob/master/README.md
- API implementation: https://github.com/jeremiaheb/rvc/blob/master/R/api.R

The current `R/api.R` implementation sets the default server to:

`https://ncrmp-data-entry.fisheries.noaa.gov/rvc_analysis20/`

This differs from the older portal host `grunt.sefsc.noaa.gov` previously recorded in the RVC InPort landing-page metadata.

## Documented API routes

The maintained R package documents these data routes:

- Analysis-ready sample data: `/samples/index.zip?year={YEAR}&region={REGION}`
- Stratum data: `/strata/index.csv?year={YEAR}&region={REGION}`
- Benthic data: `/benthic/index.csv?year={YEAR}&region={REGION}`
- Taxonomic/life-history data: `/taxa/index.csv`

For this audit, the candidate sample-data requests are the individual year/region combinations 2014/SEFCRI, 2016/SEFCRI, and 2021/SEFCRI. The package constructs these requests from its default server and the route above. Its source concatenates a trailing-slash server value with a leading-slash path; the exact redirect/canonical URL behavior should be observed during a bounded probe rather than assumed.

The package documentation describes the sample data as analysis-ready and lists fields including `PRIMARY_SAMPLE_UNIT`, `YEAR`, `MONTH`, `DAY` (documented as EST), `STATION_NR`, `SPECIES_CD`, `NUM`, and `REGION`. It also documents `LAT_DEGREES`, `LON_DEGREES`, depth, habitat, protection, and other survey fields.

## Relevance to the current validator

This is a stronger candidate route than repeatedly retrying the same older NCEI archive URLs because it is the current server configured in the NOAA data manager's maintained RVC package.

It is not yet a validated replacement source:

1. The existing LUPITA parent validator currently expects `PRIMARY_SAMPLE_UNIT`, `STATION_NR`, `Year`, `Month`, `DAY`, `SPECIES_CD`, `NUM`, and `REGION`. The package documentation uses uppercase `YEAR` and `MONTH`; exact downloaded headers must be inspected before any normalization.
2. The package documents `DAY` as EST. The ERDDAP extraction's date key is based on its own `YEAR`/`MONTH`/`DAY` fields derived from `Date_UTC`. Date equivalence must be checked, not assumed.
3. The parent file must contain the full matching SEFCRI SSU universe and explicit White Grunt zero rows. The existence of an analysis-ready download route alone does not prove those semantics for each year.
4. The package documentation is evidence for the route and documented schema, not evidence that the endpoint was reachable during this investigation or that its current payload has been inspected.

## Retrieval test status

The portal and new host could not be fetched from the current web/container execution environment. The container's DNS lookup for the new NOAA host failed before an HTTP request could be made; this is an environment limitation and does not establish that NOAA's server is down. The prior GitHub Actions run #15 tested the older NCEI CSV/TAR routes only and did not test this migrated host.

No new endpoint has been added to the LUPITA validator or production pipeline. No source URL, retry policy, matching rule, date handling, species profile, habitat factor, score, weight, gate, threshold, or prediction behavior was changed.

## Next step

With approval, add a non-blocking, bounded diagnostic to the existing White Grunt RVC audit workflow for the documented NOAA API base and the three year-specific SEFCRI sample ZIP requests. If reachable, download each ZIP as a research artifact and inspect archive contents, exact CSV headers, row counts, date semantics, SSU key coverage, region/species codes, and `NUM` behavior. Only after those checks should the existing validator be adapted to a documented schema mapping and run against the new source.

Until then, all 1,122 zero-only White Grunt candidate SSUs remain provisional. Missing rows and unavailable years remain unknown, never inferred absences.
