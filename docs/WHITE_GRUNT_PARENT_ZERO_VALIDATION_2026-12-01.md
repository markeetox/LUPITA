# White Grunt parent RVC zero-semantics validation

**Date:** 2026-12-01  
**Status:** Validator and manual workflow committed; parent-data comparison has not yet run.  
**Scope:** Research-only validation of White Grunt (*Haemulon plumierii*) SSU records in the NOAA consolidated ERDDAP extraction.

## Why this check exists

The consolidated NOAA CRCP_Reef_Fish_Surveys_Florida extraction contains 1,122 zero-only candidate SSUs. General NOAA RVC metadata says analysis-ready datasets add zeros, but that statement alone does not establish whether the consolidated multi-year table preserves explicit White Grunt zeros consistently in every year.

The correct denominator is the actual surveyed SSU universe for each year. A missing White Grunt row is not a zero.

## NOAA parent analysis-ready sources identified

| Survey year | Parent file | NOAA InPort record |
|---|---|---|
| 2014 | sefcri2014_dat2.csv (27 MB) | [66420](https://www.fisheries.noaa.gov/inport/item/66420) |
| 2016 | SEFCRI_2016_AnalysisReady.csv (18 MB) | [66430](https://www.fisheries.noaa.gov/inport/item/66430) |
| 2021 | NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv (17 MB) | [69165](https://www.fisheries.noaa.gov/inport/item/69165) |

NOAA's metadata defines PRIMARY_SAMPLE_UNIT and STATION_NR as the primary and secondary sampling-unit identifiers. It defines NUM as the number of individuals of a given species and length observed in an SSU. The 2014 and 2016 data dictionaries also identify the regional stratification fields; 2021 uses the updated field set. Preserve survey year, date, region, habitat, depth, rugosity where available, and stratum in all later analyses.

The direct NOAA CSV URLs are recorded in scripts/validate_white_grunt_parent_rvc.py. Direct downloads from this environment were blocked, so the existing manual GitHub Actions audit workflow now performs the downloads in its runner and stores the files only in the expiring artifact.

## Comparison logic

The validator:

1. Downloads the official 2014, 2016, and 2021 SEFCRI analysis-ready CSVs.
2. Builds each year's SSU universe from all rows in the SEFCRI region.
3. Normalizes the documented regional code variants (SECFRI / SEFCRI) for matching.
4. Filters White Grunt by the NOAA species code, normalizing whitespace only.
5. Aggregates White Grunt NUM within the SSU key (year, month, day, PSU, SSU, region).
6. Classifies a candidate zero as:
   - **explicit parent zero:** SSU is in the parent universe and the parent contains White Grunt row(s) totaling zero;
   - **no target row:** SSU is in the parent universe but no White Grunt row is present;
   - **outside parent universe:** no matching surveyed SSU exists in that parent file.
7. Compares positive SSU support and aggregate NUM values between the consolidated ERDDAP extract and parent file.

Only exact matched SSUs with explicit White Grunt zero rows in the parent file can be promoted to supported non-detections. Parent-universe membership without a White Grunt row is not treated as a zero.

## Repository changes

- Added scripts/validate_white_grunt_parent_rvc.py.
- Added tests/test_white_grunt_parent_rvc.py to cover region/species normalization, explicit-zero versus missing-row handling, and conservative classification.
- Extended .github/workflows/white-grunt-rvc-audit.yml to run the parent comparison after the ERDDAP extraction and include parent files plus JSON results in the same 14-day artifact.
- No raw fish data are committed.
- No species profile, production scoring, or runtime behavior is changed.

## Execution status and next gate

The new parent comparison has not yet executed. The Python test workflow triggered by the code commit is [run 46678047282](https://github.com/markeetox/LUPITA/actions/runs/46678047282). The extended manual audit is available at [White Grunt RVC audit](https://github.com/markeetox/LUPITA/actions/workflows/white-grunt-rvc-audit.yml).

After the manual run, inspect the JSON result for each year. Do not mark the full 1,122 candidate zero-only SSUs as validated based only on the 2014/2016/2021 subset. 2022 and 2024 still require source-specific confirmation, and 2024 rugosity remains absent in the current ERDDAP extraction. Keep the zero-only group provisional until all represented years and the exact consolidated-product construction are reconciled.

No model calibration, validation split, or production scoring should use these zero-only SSUs as confirmed absences before this gate is passed.
