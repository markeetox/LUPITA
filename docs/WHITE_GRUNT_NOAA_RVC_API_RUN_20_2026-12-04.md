# White Grunt NOAA RVC migrated API probe: run 20

**Date:** 2026-12-04  
**Workflow:** [White Grunt RVC audit run #20](https://github.com/markeetox/LUPITA/actions/runs/47403980536)  
**Artifact:** [Run 20 diagnostic artifact](https://github.com/markeetox/LUPITA/actions/runs/47403980536/artifacts/15879461417)  
**Scope:** SEFCRI annual analysis-ready sample ZIPs, 2014–2024  
**Disposition:** Research diagnostic complete; remaining lineage issues deferred by project decision. No production model or validation semantics changed.

## Annual retrieval and SSU coverage

| Year | Retrieval | Parent SSUs | White Grunt positive SSUs | Explicit zero-only SSUs | Target SSU coverage |
|---|---:|---:|---:|---:|---:|
| 2014 | Downloaded | 605 | 261 | 344 | 100% |
| 2015 | Downloaded | 417 | 201 | 216 | 100% |
| 2016 | Downloaded | 570 | 298 | 272 | 100% |
| 2017 | HTTP 404 | — | — | — | Not assessed |
| 2018 | Downloaded | 581 | 239 | 342 | 100% |
| 2019 | HTTP 404 | — | — | — | Not assessed |
| 2020 | HTTP 404 | — | — | — | Not assessed |
| 2021 | Downloaded | 305 | 164 | 141 | 100% |
| 2022 | Downloaded | 299 | 144 | 155 | 100% |
| 2023 | HTTP 404 | — | — | — | Not assessed |
| 2024 | Downloaded | 287 | 171 | 116 | 100% |
| **Total successful years** | **7 of 11** | **3,064** | **1,478** | **1,586** | **100% per downloaded year** |

For all seven successfully downloaded years:
- Every parent SSU had an explicit White Grunt target row.
- Missing target-row SSUs: 0.
- Invalid composite SSU keys: 0.
- Invalid target NUM rows: 0.
- Unknown target NUM SSUs: 0.

The 100% coverage result applies only to the seven downloaded annual files. The four HTTP 404 years are unavailable through this specific route; a 404 is not evidence that no survey occurred in those years.

## Retrieval issues retained for later

- Legacy ERDDAP extraction continued to return HTTP 404.
- Official NCEI parent-source archive retrieval diagnostics timed out.
- The migrated API probe completed successfully for seven years, but did not recover all eleven years.
- The workflow's green conclusion means the diagnostic completed and reported per-year outcomes. It does not mean all requested years or all legacy-source comparisons succeeded.

## 2021 source-content discrepancy remains unresolved

The migrated API and legacy ERDDAP have matching composite SSU keys and row counts for the previously compared 2021 sample, but disagree on target `NUM` values:
- Migrated API: 164 positive and 141 zero-only SSUs.
- Legacy ERDDAP: 70 positive and 235 zero-only SSUs.
- 94 SSUs classified zero-only by ERDDAP contain positive `NUM` values in the migrated API.
- No reverse mismatch was observed.

This is a source-content/QA-QC lineage discrepancy, not an SSU key-coverage failure. Its cause remains unknown. Do not treat the disputed 2021 ERDDAP zero-only rows as confirmed absences or use them to calibrate absence response.

## Project decision: defer, do not block model development

The project owner has decided that the available data are sufficient to continue model-development work while this source-lineage investigation remains documented as deferred work.

Permitted next work:
- Continue descriptive habitat/environmental coverage diagnostics.
- Build species-specific candidate model dimensions and shadow-mode outputs.
- Use positive observations as descriptive evidence with source, survey method, date, geography, and life-stage caveats.
- Keep disputed/uncertain zero-only records out of absence calibration.
- Compare candidate factors against the available biological evidence and input coverage.

Still prohibited:
- Treat missing rows as zero or non-detections.
- Resolve the 2021 discrepancy by silently choosing one source.
- Claim complete 2014–2024 coverage.
- Change production weights, gates, thresholds, active flags, score formulas, or published predictions based on this diagnostic.
- Present any model index as probability of presence or catch.

The 2021 lineage issue, four unavailable years, legacy ERDDAP 404, and parent archive timeouts remain open for a later source-recovery pass. This deferral does not approve any production model change.
