# White Grunt NOAA migrated API run #19 review

**Date:** 2026-12-04  
**Workflow:** [White Grunt RVC audit run #19](https://github.com/markeetox/LUPITA/actions/runs/47381225091)  
**Artifact:** [white-grunt-rvc-audit](https://github.com/markeetox/LUPITA/actions/runs/47381225091/artifacts/15864660719)  
**Commit tested:** `870fe6975403876783ee54d53e21081ab7ce45ce`

## Workflow result

The workflow completed with conclusion `success`. The ERDDAP extraction step still failed with HTTP 404, but its failure was isolated as intended. The explicit pytest installation and migrated-API diagnostic test both passed, and the migrated NOAA RVC API probe ran successfully. The legacy NCEI parent CSV retrieval diagnostic timed out for 2014, 2016, and 2021. The old parent validator was skipped because ERDDAP extraction did not succeed; no parent validation was performed by that step.

## Migrated API retrieval

The documented NOAA SEFSC RVC API returned HTTP 200 and valid ZIP/CSV payloads for all three probed SEFCRI years:

| Year | CSV rows | White Grunt rows | Unique SSUs |
|---|---:|---:|---:|
| 2014 | 287,786 | 1,356 | 605 |
| 2016 | 190,423 | 1,480 | 570 |
| 2021 | 170,580 | 797 | 305 |

The White Grunt source code is `HAE PLUM`; the probe's normalization to `HAEPLUM` correctly identifies it. All three CSVs contain the required PSU, station, year, month, day, species-code, NUM, and region fields. No required key fields were null in the retrieved files.

The date fields in the API CSVs (YEAR/MONTH/DAY) exactly reproduce the ERDDAP `Date_UTC` calendar date for every matching SSU in these three years. For each year, the set of composite keys (PRIMARY_SAMPLE_UNIT, STATION_NR, date, REGION) matched ERDDAP exactly:
- 2014: 605/605 keys; no ERDDAP-only or API-only keys.
- 2016: 570/570 keys; no ERDDAP-only or API-only keys.
- 2021: 305/305 keys; no ERDDAP-only or API-only keys.

Every unique SSU in each complete API CSV also had at least one explicit White Grunt (`HAE PLUM`) row. Thus, for these three year files, the target species is represented across the full SSU key universe rather than inferred from missing target rows.

## Critical finding: 2021 NUM disagreement

The API and ERDDAP White Grunt row counts and SSU keys match exactly, but their NUM values do not fully agree.

| Year | API positive SSUs | API zero-only SSUs | ERDDAP positive SSUs | ERDDAP zero-only SSUs | Classification disagreements |
|---|---:|---:|---:|---:|---:|
| 2014 | 261 | 344 | 261 | 344 | 0 |
| 2016 | 298 | 272 | 298 | 272 | 0 |
| 2021 | 164 | 141 | 70 | 235 | 94 |

For 2014 and 2016, the API and ERDDAP positive/zero-only classifications agree for every SSU. There are small numeric differences in some aggregated NUM values (maximum absolute difference 0.02 in 2016; 0.01 in 2014), but no positive-vs-zero classification changes.

For 2021, 94 SSUs are positive in the migrated API but zero-only in the ERDDAP extract. No reverse classification disagreements were observed. Example: PSU 3004, station 1, 2021-08-19 has API NUM values 0.5, 0.5, and 0 across length rows, while the ERDDAP extract has 0, 0, and 0 for those same rows. The row keys and non-NUM fields shown in this example match.

This is a material source-content disagreement, not a date-key or SSU-identity mismatch. It may reflect differences in processing, data revision, or representation, but the current evidence does not establish the cause. Do not silently prefer one version or carry forward the 2021 ERDDAP zero labels.

## Decision and next work

1. Treat the migrated API as a successfully retrieved, strongly matched parent-source candidate for the tested years, not yet as an approved replacement for every year.
2. Preserve the 2014 and 2016 exact SSU/date crosswalk and matching zero/positive classifications as validated research evidence, pending a documented check of NOAA's analysis-ready zero semantics and any remaining validator assumptions.
3. Keep 2021 zero labels unresolved until NOAA's differing NUM values are explained. The API has 141 zero-only SSUs and 164 positive SSUs; the ERDDAP extract has 235 zero-only and 70 positive SSUs.
4. Extend the same bounded comparison to the remaining years in the 2014–2024 study window. Do not assume that the three anchor years prove all intervening years.
5. Only after source semantics and year coverage are resolved should the research-only parent validator be adapted to the migrated API.

No production source, species profile, model, habitat factor, score, weight, gate, threshold, or prediction output changed. No production NOAA endpoint was changed. Do not treat any unresolved 2021 ERDDAP zero-only candidate as an absence label.
