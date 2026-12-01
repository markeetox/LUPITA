

## Existing Actions runner test: run 46737132153 (2026-12-01)

The existing `White Grunt RVC audit` workflow was manually dispatched on `main` at commit `15b7544698d6c9c96d0833253a2b094b52490530`. GitHub marked the workflow/job as `success`, because the workflow completed and uploaded its research artifact; the parent validation report itself is `overall_status: failed`.

The ERDDAP extraction succeeded and reproduced 5,250 rows, 2,066 SSUs, 944 positive SSUs, and 1,122 zero-only candidates. The validator attempted all three official parent CSVs (2014, 2016, 2021), each three times, and each failed with a read timeout. The report recorded `successful_year_count: 0`, `failed_year_count: 3`, and no validated results. The optional 2021 legacy archive probe was skipped as configured.

Artifact: [white-grunt-rvc-audit, artifact 15535368837](https://github.com/markeetox/LUPITA/actions/runs/46737132153/artifacts/15535368837). Job log: [run 46737132153](https://github.com/markeetox/LUPITA/actions/runs/46737132153).

Interpretation: this is a clean reproduction of the NOAA retrieval blocker from the GitHub-hosted runner, not a successful zero-semantics validation. Do not change the three source URLs based on timeouts alone; do not treat any of the 1,122 zero-only SSUs as validated absences. The ERDDAP observation extraction remains usable for positive-only descriptive overlay work, subject to its existing limitations.
# White Grunt parent SSU validation: source and retrieval audit

**Date:** 2026-12-01  
**Status:** Research-only source audit. No parent-file download or SSU validation completed in this step.

## Purpose

Identify an authoritative source for validating the 1,122 zero-only candidate White Grunt SSUs from the NOAA ERDDAP extract. The validation must distinguish:
- an SSU inside the actual surveyed-unit universe with an explicit White Grunt `NUM = 0` row;
- an SSU inside the universe with no White Grunt row;
- an SSU not present in the parent survey universe;
- a positive White Grunt SSU.

Only the first category supports a non-detection. Missing rows and out-of-universe points remain unknown.

## Authoritative NOAA source findings

### 2021 Florida SEFCRI parent analysis-ready table

NOAA InPort item 69165 identifies the official file `NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv`, 17 MB, at NCEI accession 0253454. Its documented fields include:
- `PRIMARY_SAMPLE_UNIT` and `STATION_NR` (secondary sampling unit within a PSU);
- `Year`, `Month`, and `DAY`;
- `LAT_DEGREES`, `LON_DEGREES`, and `DEPTH`;
- `HABITAT_CD`, `ZONE_NR`, `SUBREGION_NR`, and `STRAT`;
- `SPECIES_CD` and `NUM`;
- `REGION`.

The parent file is therefore structurally suitable for matching the White Grunt ERDDAP extract at the SSU/date/region level. Its official distribution URL is the same NCEI URL already configured in `scripts/validate_white_grunt_parent_rvc.py`.

NOAA's parent dataset metadata (InPort item 69160) states that analysis-ready datasets are generated after QA/QC, replicate samples are averaged at the Second Stage Unit, and zeros are added for appropriate calculations. This supports using the analysis-ready file as the primary zero/non-detection validation source, but it does not replace row-level matching. LUPITA must still require the same SSU key and an explicit target-species zero row; a missing White Grunt row remains unknown.

### Supporting survey-universe materials

The same accession includes:
- `0253454_lonlat.txt`, described by NOAA as one sampling point per line, longitude first;
- a sampling map and journal file;
- SEFCRI shape files;
- NTOT data and raw data table descriptions;
- raw survey and verification-related materials.

The sampling-points text file is an accession-level sampling-point reference. Its metadata does not establish that each listed point is an SSU, so it must not be substituted for the SSU/date-level universe. The analysis-ready table remains the primary source for exact SSU matching; supporting GIS/raw tables may help resolve discrepancies.

### Official RVC portal

NOAA's published RVC data documentation identifies the SEFSC RVC analysis portal at `https://grunt.sefsc.noaa.gov/rvc_analysis20/` as a distribution route for analysis-ready, stratum, and taxonomic datasets. The documentation says South Florida data are available as CSVs, with data collected the previous year generally released after annual QA/QC. The portal timed out during this research session, so its current operational status and exact direct-download URLs remain unverified. A timeout is not evidence that the portal or dataset is unavailable.

## Existing LUPITA validation implementation

`scripts/validate_white_grunt_parent_rvc.py` already:
- downloads the year-specific 2014, 2016, and 2021 analysis-ready parent CSVs;
- forms an SSU key from year, month, day, PSU, station, and normalized region;
- compares ERDDAP positive/zero-only SSUs against the parent universe;
- separates explicit parent target-species zeros from absent target rows and out-of-universe SSUs;
- isolates source failures by year and fails closed.

The implementation's validation logic is appropriately conservative. The blocker is data retrieval: previous GitHub-runner attempts against the three NCEI CSV URLs timed out. The 2021 legacy NODC URL probe also timed out. The current official NCEI URL remains catalog-confirmed, but runner download access is not yet verified.

## Decision and next action

1. Do not weaken SSU matching, infer zero from a missing row, or increase retries without a new source route.
2. Continue investigating the documented SEFSC RVC portal as an alternate distribution route for the exact 2014/2016/2021 analysis-ready files.
3. If the portal exposes no usable route, use the NCEI accession's documented alternate materials only after identifying the exact file and verifying its schema. Do not substitute PSU-only sampling points for SSU records.
4. Once a parent file is retrieved, run the existing validator and inspect per-year matches, explicit zeros, missing target rows, and out-of-universe SSUs.
5. Keep all zero-only candidates provisional until the corresponding parent comparison succeeds.

No source endpoint, workflow, validator logic, species profile, model factor, score, threshold, or production output was changed during this source audit.

## Official references

- NOAA InPort item 69165, Analysis Ready Data Florida SEFCRI 2021: https://www.fisheries.noaa.gov/inport/item/69165/full-list
- NOAA InPort item 69160, NCRMP Florida Fish Point Count 2020-2021: https://www.fisheries.noaa.gov/inport/item/69160
- NOAA InPort item 69163, accession 0253454 sampling points: https://www.fisheries.noaa.gov/inport/item/69163
- NOAA InPort item 8585, RVC data portal distribution: https://www.fisheries.noaa.gov/inport/item/8585/full-list
- NOAA/NPS SOP RF05, analysis and reporting: https://irma.nps.gov/DataStore/FileSource/Get/2309701?filename=SOP+RF05+Analyses+Reporting_v1.1_Final_508.pdf


## Follow-up: portal route and year-specific catalog records (2026-12-01)

A second source pass identified the portal's more specific public analysis-ready route: `https://grunt.sefsc.noaa.gov/rvc_analysis20/samples/index`. A 2025 research report describes that route as the public analysis-ready dataset location, while NOAA InPort item 8585 continues to identify the portal homepage as the SEFSC RVC data-download program. Both the portal homepage and the `/samples/index` route timed out when opened during this session. The route is therefore documented, but not verified as currently operational and no direct portal download URL or API endpoint has been established.

The individual NOAA InPort catalog records were also checked for the three exact parent CSVs already configured in the validator:

| Year | NOAA InPort record | Official file | Catalogued size |
|---|---|---|---:|
| 2014 | [66420](https://www.fisheries.noaa.gov/inport/item/66420) | `sefcri2014_dat2.csv` | 27 MB |
| 2016 | [66430](https://www.fisheries.noaa.gov/inport/item/66430) | `SEFCRI_2016_AnalysisReady.csv` | 18 MB |
| 2021 | [69165](https://www.fisheries.noaa.gov/inport/item/69165) | `NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv` | 17 MB |

The 2014 and 2016 records explicitly describe the file as Southeast Florida analysis-ready data and document the same core SSU/date/species/count fields. The 2021 record documents the corresponding SEFCRI data fields and official NCEI distribution. The 2016 accession's parent record also lists a 127.988 MB TAR archive containing the accession package; this is a possible alternate packaging route, not yet tested as a usable source for the 2016 CSV.

The NCEI file links remain the official, catalogued URLs already present in `SOURCES`. Opening those direct file links through the web research interface returned cache-miss errors, and this session's container has no working DNS resolution for NOAA hosts. These are retrieval-environment limitations, not evidence that NOAA has withdrawn the files. No alternate hostname, API, archive path, or file URL has been guessed or added to the validator.

### Current retrieval decision

- The portal's `/samples/index` path is now identified, but still inaccessible from this session.
- All three exact NCEI parent CSV records and their catalogued sizes are verified.
- The 2016 accession TAR archive is documented as an alternate packaging candidate; its contents and direct retrieval remain untested.
- Keep the existing validator and source URLs unchanged until a runner can successfully retrieve a verified file or an exact alternate route is confirmed.
- The next practical test is the existing GitHub Actions runner against the catalogued NCEI URLs with transfer diagnostics; if that continues to fail, inspect the official 2016 TAR package and the 2014/2021 accession package indexes for equivalent parent CSVs. Do not substitute PSU-only sampling points.

Official references added:
- NOAA InPort item 66420 (2014 file): https://www.fisheries.noaa.gov/inport/item/66420
- NOAA InPort item 66430 (2016 file): https://www.fisheries.noaa.gov/inport/item/66430
- NOAA InPort item 69165 (2021 file): https://www.fisheries.noaa.gov/inport/item/69165/full-list
- NOAA InPort item 8585 (RVC portal): https://www.fisheries.noaa.gov/inport/item/8585/full-list
- Research report identifying the portal's `/samples/index` route: https://s3.amazonaws.com/na-st01.ext.exlibrisgroup.com/01UOML_INST/upload/1763281726790/Willard%2C%20Rachel%20-%20Final%20Report%20-%2001.13.2025.pdf


## Transfer diagnostic added to existing workflow (2026-12-01)

The existing `White Grunt RVC audit` workflow now runs `scripts/probe_white_grunt_parent_sources.py` before the parent comparison (unless the legacy-archive-only mode is selected). This is a non-blocking step that issues HEAD and a 1 KiB ranged GET to each of the three official NCEI parent CSV URLs and the official 2016 accession TAR URL:

`https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/accession/download/169400`

NOAA InPort item 66424 lists the TAR as `169400.2.2.tar.gz` with a catalogued size of 127.988 MB and identifies the official download URL: https://www.fisheries.noaa.gov/inport/item/66424/full-list. The probe records response status, selected headers, final URL, elapsed time, and time to first byte. It reads no more than 1 KiB per GET and does not download the archive.

This establishes transfer behavior only. If the TAR responds successfully, its contents must still be inspected and the exact SEFCRI analysis-ready CSV extracted and schema-verified before using it. Existing validator URLs and logic remain unchanged; zero-only SSUs remain provisional.
