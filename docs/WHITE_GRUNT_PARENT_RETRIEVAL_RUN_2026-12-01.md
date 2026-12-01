# White Grunt parent retrieval run #15 and next source route

Date: 2026-12-01  
Workflow: [White Grunt RVC audit run #15](https://github.com/markeetox/LUPITA/actions/runs/46749959377)  
Commit tested: `1b8b530c5ff9ccc59e65216aebcfb126cffb94c4`

## Run result

The workflow job completed successfully and uploaded artifact [15542428616](https://github.com/markeetox/LUPITA/actions/runs/46749959377/artifacts/15542428616). This green job status means the extraction, diagnostic, validator execution, and artifact upload steps completed; it does not mean parent validation passed.

The fixed diagnostic script executed successfully. ERDDAP extraction reproduced 5,250 observation rows, 2,066 SSUs, 944 positive SSUs, and 1,122 zero-only candidate SSUs across 2014, 2016, 2021, 2022, and 2024.

## Retrieval findings

The diagnostic performed HEAD and bounded 1 KiB ranged GET requests against the official 2014, 2016, and 2021 NCEI parent CSV URLs and the catalogued 2016 accession TAR URL. Every request timed out at approximately 20 seconds. The parent validator then attempted each parent CSV three times; all three years failed with read timeouts. Its report has `overall_status=failed`, `successful_year_count=0`, and `failed_year_count=3`.

The script import-path defect is resolved: the diagnostic ran and produced `parent-source-probe.json`. The failure is now isolated to retrieval of the official NOAA archive resources from the GitHub runner, not Python module discovery.

## Independently documented NOAA distribution route

NOAA InPort's current RVC dataset record, item 8585, was updated March 4, 2026 and identifies the SEFSC RVC analysis portal as the landing page for its data download program:

- Portal: https://grunt.sefsc.noaa.gov/rvc_analysis20/
- Record: https://www.fisheries.noaa.gov/inport/item/8585
- The record lists access constraints as none and identifies Jeremiah Blondeau as data steward and point of contact (`jeremiah.blondeau@noaa.gov`; 305-361-4252).
- Its lineage states that analysis-ready files are generated after QA/QC, with replicate samples averaged at the Second Stage Unit and zero records added for appropriate calculations.

NOAA InPort's broader RVC project record (item 3803) independently describes the RVC system and says equivalent data may also be available through various NCEI accessions, ERDDAP forms, OBIS USA, and ScienceBase: https://www.fisheries.noaa.gov/inport/item/3803.

A 2026 NOAA/NCRMP protocol also identifies public NCRMP data resources, including the NCRMP Data Visualization Tool and CRCP data pages: https://library.oarcloud.noaa.gov/noaa_documents.lib/CoRIS/CRCP/NCRMP/NCRMP_Fish_RVC_Protocol_2026.pdf.

These records establish documented distribution channels, not that any specific alternate route currently serves the exact SEFCRI parent CSV or the same schema needed for SSU validation. No portal endpoint, API, or alternate URL has been verified.

## Next retrieval plan

1. Test the documented SEFSC RVC analysis portal from a normal browser and inspect its available Florida/SEFCRI analysis-ready downloads. Do not guess hidden endpoints.
2. If the portal exposes year-specific parent datasets, download the exact relevant files and verify their headers, SSU/date keys, region, species code, and NUM semantics against the existing validator before use.
3. If the portal cannot provide the exact files, request the 2014, 2016, and 2021 SEFCRI analysis-ready parent files or an approved stable download route from the NOAA data steward listed above.
4. Only after obtaining and schema-verifying the parent data, run the existing validator. Do not relax matching rules or treat missing target rows as zeros.

## Scientific status and scope

All 1,122 zero-only candidate SSUs remain provisional. A candidate can become a validated non-detection only when the parent analysis-ready data contains the matching SSU key and an explicit White Grunt row whose NUM total is zero. A missing species row, failed year, or unavailable source is not an absence.

This remains research-only. No production species profile, habitat factor, score, weight, gate, threshold, prediction, NOAA production endpoint, validator source URL, or retry policy changed.
