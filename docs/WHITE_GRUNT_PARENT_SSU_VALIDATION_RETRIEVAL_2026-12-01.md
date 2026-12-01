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
