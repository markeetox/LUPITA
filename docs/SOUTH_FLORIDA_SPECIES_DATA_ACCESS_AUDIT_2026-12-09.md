# South Florida species data-access audit

**Date:** 2026-12-09  
**Branch:** `main`  
**Status:** NOAA 2014 Yellowtail row-level research audit completed; source interpretation and denominator reconciliation pending  
**Cohort:** Bonefish, Permit, Common Snook, Atlantic Tarpon, Yellowtail Snapper

## Decision

The five-species comparison remains the agreed cohort. The next research step is to validate underlying data access and observation semantics before creating claim-level evidence records.

Two high-value data paths are now documented:

1. A shared Everglades acoustic-telemetry data package for Common Snook and Atlantic Tarpon.
2. NOAA Reef Visual Census (RVC) / National Coral Reef Monitoring Program data for Yellowtail Snapper, including a publicly archived 2014 southeast Florida analysis-ready CSV.

**No raw observations have been ingested, no new fish locations have been created, and no species profiles, factor values, model settings, scoring, predictions, APIs, source configuration, or `data` branch exports have changed.**

## 1. Common Snook and Atlantic Tarpon: Everglades telemetry

### Publication and data package

Eggenberger et al. (2025), *Seascape heterogeneity and predictability drive movement strategy selection in estuarine predators*, Journal of Animal Ecology 94:2671–2686.

- Article: https://doi.org/10.1111/1365-2656.70164
- EDI data-package DOI: https://doi.org/10.6073/pasta/35d9bfabce02883a40744b4f04abdb6e
- Supporting information: publisher lists a 2.4 MB DataS1 ZIP.
- Study system: two estuarine systems in Everglades National Park.
- Analysis cohort: 92 tagged fish, comprising 69 Common Snook and 23 Atlantic Tarpon.
- The paper reports 326 unique seasonal movements derived from those 92 individuals.

### What the paper supports

The study used a non-gridded passive acoustic telemetry array and identified three movement strategies varying in movement frequency, home-range size, and site fidelity. Environmental predictability, particularly dissolved oxygen, salinity, and turbidity, was associated with movement-strategy selection. This is evidence for heterogeneous movement responses and estuarine context; it is not a universal species-level suitability curve or a catch-probability model.

### Access status and limits

- The paper explicitly states that data are available through the EDI Data Portal at the DOI above.
- The DOI and data-availability statement are verified.
- The underlying EDI metadata, entity list, file formats, license, coordinate precision, and row-level tables have **not** yet been inspected in this audit.
- Do not treat the 326 seasonal movements as 326 independent fish. The fish-level sample is 92, with repeated seasonal records.
- Do not assume the receiver detections or movement histories are directly interchangeable with LUPITA's named inlet/cut/flat site buffers.
- Any spatial use requires review of location precision, receiver geometry, detection effort, deployment/operational periods, and the meaning of a non-detection.

**Next gate:** inspect EDI package metadata and entities; verify the data dictionary, fish identifiers, species, date/time, receiver/system identifiers, spatial precision, missing-value codes, and detection/effort information before any extraction or spatial comparison.

## 2. Yellowtail Snapper: NOAA Reef Visual Census and SEFCRI

### A. NOAA RVC parent record

NOAA InPort record: https://www.fisheries.noaa.gov/inport/item/8585

The record describes a continuous, fishery-independent, two-stage stratified-random monitoring program covering the Florida Reef Tract from 1979 onward. It links to the RVC analysis/download program and lists child entities for benthic data, samples, strata, and taxonomic data.

The parent record states that analysis-ready files are long-format tables in which replicate samples are averaged at the Second Stage Unit (SSU) and zeros are added for calculations. This is an important metadata claim, but the exact zero-row representation must be confirmed in the actual file before using it as a non-detection denominator.

### B. Public NOAA NCEI 2014 archive

NOAA InPort record: https://www.fisheries.noaa.gov/inport/item/35417  
NCEI accession: https://www.ncei.noaa.gov/archive/accession/0156445  
NCEI DOI: https://doi.org/10.7289/v52n50ks

The accession describes 2014 Florida Reef Tract fish and habitat surveys. It includes 320 SEFCRI-region sites, 433 Florida Keys sites, and 436 Dry Tortugas sites, with 4,718 dives across the full mission. The southeast Florida file is specifically identified as `sefcri2014_dat2.csv`, an approximately 27 MB analysis-ready CSV, accompanied by species and habitat code dictionaries.

The file's InPort entity record is https://www.fisheries.noaa.gov/inport/item/66420. Its documented columns include:

- primary sampling unit, year, month, day, and station number;
- latitude and longitude;
- average depth and underwater visibility;
- habitat, rugosity, subregion, stratum, and region;
- species number and species code;
- observed length, count (`NUM`), and time seen;
- marine protected area and protection status.

The archive is public and its access constraints are listed as none. The specific 2014 southeast Florida file is available at:

https://www.ncei.noaa.gov/archive/accession/0156445/3.3/data/0-data/DataArchivePackage/DataArchivePackage/AnalysisReadyDatasets/sefcri2014_dat2.csv

**Scope caution:** this is one year (2014), not the complete 2012–2016 five-year SEFCRI dataset. It is a valid first source-access and schema-validation target, not a substitute for the full time series.

### C. SEFCRI 2012–2016 five-year report

Official report: https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf

The five-year assessment covers 1,360 primary sampling units from Government Cut through Martin County, with annual sampling from May through October. It reports more than 1.2 million fish across 305 species. The study domain is natural reef/hardbottom habitat shallower than 33 m. The survey design uses 100 m primary sampling units subdivided into four 50 m × 50 m cells; fish observations are standardized to 177 m² Second Stage Units.

The report is valuable for regional and life-stage summaries, but its summary tables are not a substitute for raw sample-level records.

### D. SEDAR 64 Yellowtail working papers

Assessment page: https://sedarweb.org/assessments/sedar-64/

**SEDAR 64-DW-03 (2019), juvenile Yellowtail in Florida Bay and Florida Keys, 1994–2003:**  
https://sedarweb.org/documents/sedar-64-dw-03-juvenile-yellowtail-snapper-ocyurus-chrysurus-collected-from-short-term-fisheries-independent-surveys-in-florida-bay-and-the-florida-keys-from-1994-2003/

The paper describes:
- Florida Bay fixed-station sampling at 31 stations from 1994–1997; three samples per site per month during August 1994–December 1995, then one per site per month; one station was dropped in January 1997; sampling ended in October 1997.
- Florida Keys stratified-random seagrass sampling from 1999–2003, initially monthly and later reduced to fall months.
- Daytime seines targeting young-of-year and juveniles in water no deeper than 1.5 m; daytime trawls sampled approximately 1.0–7.6 m, with standardized three-minute tows.
- Sample-level depth, substrate, vegetation and cover, dissolved oxygen, water temperature, pH, salinity, visibility, and other environmental observations.
- 55 Yellowtail Snapper in the Florida Bay fixed-station samples and 142 in Florida Keys samples. The authors state that counts were insufficient to derive relative-abundance trends.

The paper explicitly distinguishes a field observation marked `unknown` when it was attempted but could not be determined (for example, poor visibility) from a `.` when the observation was not taken. These must remain separate states. A blank or omitted record must not be recoded as zero.

The paper is a SEDAR working paper distributed for pre-dissemination peer review; its notice says it does not represent an agency determination or policy and cautions against citing working papers without author permission. Treat it as a methods/data description and preserve that qualification.

**SEDAR 64-DW-06, Northern Florida Reef Tract RVC index, 2012–2016:**  
https://sedarweb.org/documents/sedar-64-dw-06-a-model-based-index-of-yellowtail-snapper-ocyurus-chrysurus-for-the-northern-florida-reef-tract-from-government-cut-through-martin-county-using-reef-fish-visual-census-data-from-2012/

This paper describes a two-part delta model: a binomial component for whether divers observed Yellowtail at a station and a gamma component for counts at positive stations. It reports yearly sample counts and positive-station counts for 2012–2016. Habitat stratum, month, visibility, subregion, and year enter the selected models. This is useful evidence that the survey design and analysis distinguish occurrence from positive counts; it is not raw fish-location evidence.

### E. Observation semantics

Keep these concepts separate:

- **Positive observation:** Yellowtail recorded during a defined survey at a known sample unit.
- **Surveyed non-detection:** a valid, completed sample with no Yellowtail observed under that method and effort.
- **Unknown:** the observation was attempted but could not be determined.
- **Not recorded / not taken:** a field was not collected.
- **No sample / no effort:** no valid survey occurred at that unit and time.
- **Not detected by one gear:** does not establish biological absence; gear selectivity, depth, visibility, fish size, and survey timing affect detection.

For the 2014 RVC archive, NOAA's metadata indicates zeros are included in the analysis-ready data, but the exact encoding and denominator must be verified from the CSV and its dictionaries. Do not create zero records from missing species rows.

## 3. Source access matrix

| Source | Geographic/life-stage fit | Data access | Current decision |
|---|---|---|---|
| Eggenberger et al. 2025 EDI telemetry | Direct Everglades estuarine Snook/Tarpon movement; fish-level cohort 69/23 | DOI verified; package entities and row-level files not inspected | High priority; metadata/precision gate pending |
| NOAA RVC parent record | Florida Reef Tract, long-term fishery-independent reef surveys | Public download program identified; live interface not inspected | High priority; identify year/region archive coverage |
| NCEI 0156445 / 2014 SEFCRI CSV | Direct southeast Florida reef fish survey; includes sample location, depth, habitat, visibility, species and counts | Public 27 MB CSV and code dictionaries identified | First raw-data validation target; download/inspect pending |
| SEDAR 64-DW-03 | Florida Bay/Keys juvenile Yellowtail; seine/trawl | Public PDF methods/results; no row-level data file identified in the paper | Useful evidence/methods; not a site-level point dataset |
| SEDAR 64-DW-06 | Government Cut–Martin County RVC index, 2012–2016 | Public PDF index and sample/positive-station summaries | Useful denominator/method evidence; not raw point observations |
| SEFCRI 2012–2016 summary | Southeast Florida natural reef/hardbottom regional baseline | Public PDF; summary/appendix tables | Context and validation reference; raw rows still needed |

## 4. Next implementation and acceptance gates

1. Build a research-only downloader/validator for the NOAA 2014 SEFCRI analysis-ready CSV and its code dictionaries.
2. Validate exact columns, row count, date range, sample-unit identity, coordinate bounds, duplicate keys, Yellowtail species code, count and length semantics, and zero-row representation.
3. Report positive Yellowtail observations and valid surveyed non-detections separately; retain all other rows and unknown/missing codes in the audit summary.
4. Do not spatially match to the 15 named inshore buffers until positional precision, sample-unit meaning, survey method, and time period are reviewed.
5. Inspect the EDI telemetry package metadata/entities and data dictionaries. Only then determine whether any detections can be compared to the existing site set.
6. Search for the complete 2012–2016 SEFCRI/RVC archive sequence and verify which years have public raw sample-level files.
7. Keep Bonefish, Permit, Snook, Tarpon, and Yellowtail life stages and survey methods separate. Do not pool juvenile seine/trawl samples with adult reef visual census observations.
8. Keep all extracted data research-only. No profile edits, active factors, weights, gates, scores, predictions, API changes, or `data` branch exports without separate review and approval.

## Safeguards

- A positive fishery-independent survey observation is evidence of detection at that survey unit and time, not a current fish location.
- A zero count is a surveyed non-detection only when sample completion and effort are established.
- Missing rows are not zeros; unknown is not absence.
- Survey counts are not recreational catch rates or bite probabilities.
- Fish, sample, and movement records are not independent replicates merely because the file has multiple rows.
- No coordinates, site polygons, aggregation nodes, movement edges, or production fishing spots are created by this audit.


## 5. Research-only NOAA extraction validator implemented

Added the first bounded raw-data audit for the NOAA 2014 SEFCRI archive:

- `scripts/audit_sefcri_yellowtail_2014.py`
- `tests/test_audit_sefcri_yellowtail_2014.py`
- `.github/workflows/south-florida-species-data-audit.yml`

The manual-only workflow downloads the NCEI 2014 SEFCRI analysis-ready CSV and NOAA species code dictionary, validates the documented schema, sample-unit identity, year, coordinates, consistent sample context, and Yellowtail code/number agreement, then writes research-only Yellowtail rows, a per-sample status file, and a JSON audit summary. It distinguishes positive rows, explicit zero rows, unknown count markers, and sample units with no Yellowtail record. It deliberately does **not** call no-record samples absences or classify explicit zero as a biological absence. It does not publish to `data`.

Focused tests passed in workflow run [#5](https://github.com/markeetox/LUPITA/actions/runs/48395307525). The actual source download step was skipped on the push-triggered test run by design. The full Python test workflow [#797](https://github.com/markeetox/LUPITA/actions/runs/48395307370) was still running at the time this note was written. The first test attempts caught and corrected a header-normalization issue, swapped test-fixture coordinates, and missing-count aggregation; these were test/implementation defects, not NOAA source findings.

**Manual source acquisition remains pending.** After full CI is green, dispatch [South Florida Yellowtail SEFCRI data audit](https://github.com/markeetox/LUPITA/actions/workflows/south-florida-species-data-audit.yml) manually and inspect its artifact before interpreting the zero/non-detection structure.


### Validation update

The full Python test workflow [#797](https://github.com/markeetox/LUPITA/actions/runs/48395307370) completed successfully: **525 passed, 0 failures, 115 warnings**. The focused Yellowtail audit workflow [#5](https://github.com/markeetox/LUPITA/actions/runs/48395307525) also passed. Both were push-triggered validation runs; the NOAA download step was skipped by design. The live data audit still requires manual dispatch.

### 2026-12-09 live-run failure and adapter correction

Manual acquisition attempt [#48397428622](https://github.com/markeetox/LUPITA/actions/runs/48397428622) successfully downloaded the NOAA 2014 SEFCRI CSV and species dictionary; the six focused tests passed. The audit then stopped at dictionary parsing because the downloaded dictionary header was not recognized by the adapter. No artifact was produced and no observations were ingested. NOAA's InPort metadata confirms the expected dictionary fields are `SPECIES_NR`, `Species_Code`, `Scientific_name`, and `Common_name` ([metadata](https://www.fisheries.noaa.gov/inport/item/37078/full-list)); the downloaded file's actual header/delimiter still needs direct inspection, so the mismatch is not yet attributed to a particular delimiter or file-content issue.

The adapter was hardened to detect common CSV delimiters and to include actual headers in schema errors. The workflow now uploads source files and a download manifest even when parsing fails, so the next run will preserve diagnostic evidence rather than discard it. A seventh focused test was added. Push validation [#48398613657](https://github.com/markeetox/LUPITA/actions/runs/48398613657) passed **7/7 focused tests**; as a push event, it skipped live acquisition. Full Python CI [#48398539998](https://github.com/markeetox/LUPITA/actions/runs/48398539998) was still running at the time of this update.

Next: confirm full CI, then manually rerun the workflow. If dictionary parsing fails again, the diagnostic artifact should now contain the exact downloaded file and header preview. No data has been interpreted or exported, and no model or production behavior changed.


### Adapter correction validation complete

The delimiter-detection test fixture was corrected and the source adapter now passes all **7 focused tests** in [workflow #11](https://github.com/markeetox/LUPITA/actions/runs/48398633513). Full Python CI [#801](https://github.com/markeetox/LUPITA/actions/runs/48398633320) passed **526 tests, 0 failures, 115 warnings**. These were push-triggered validation runs; live NOAA acquisition remains manual-only and was skipped. The workflow now retains downloaded source files plus a manifest on failure, so the next manual run can provide the exact downloaded dictionary header and raw file if parsing still fails.


## 5. 2026-12-10: NOAA Yellowtail 2014 source extraction completed

### Run and provenance

Manual workflow [#48439788370](https://github.com/markeetox/LUPITA/actions/runs/48439788370) succeeded on `main` at commit `0bff972bec5f2cf25fb4932503d680317cd8db90`. The workflow passed all 10 focused tests, downloaded the full CSV and species dictionary, and generated artifact `yellowtail-sefcri-2014-audit` (ID `16351511131`, SHA-256 `321ce19509d38feb2201ff36cac1607732571e4c6a2a2ed077acd7170448dadc`).

- CSV: 28,394,284 bytes; SHA-256 `5eac7f2c9fd736b67cdd6946b4b26e95545a0dfc856cea91864f44e254256fb2`.
- Species dictionary: 21,633 bytes; SHA-256 `b3fce94c142c1c907e5dde41b1e86e2ba9cdb56ab0f4d672457ac0021010c037`.
- Source rows: 287,786, all tagged `SEFCRI`, year 2014.
- Dictionary mapping: `SPECIES_NR=133`, `SPECIES_CD=OCY CHRY`, *Ocyurus chrysurus*.

### Extracted Yellowtail record summary

| Measure | Result |
|---|---:|
| Yellowtail rows | 1,062 |
| Positive NUM rows | 509 |
| NUM=0 rows | 553 |
| Missing/unknown NUM rows | 0 |
| Distinct SSU keys | 605 |
| Distinct PSU identifiers | 339 |
| SSUs with at least one positive Yellowtail row | 156 |
| Zero-only SSUs | 449 |
| Positive SSUs that also contain zero rows | 92 |
| Exact duplicate source rows | 0 |
| SSUs without a Yellowtail row | 0 |
| Sum of NUM values | 481.0 |

The 553 zero rows are row-level records, not 553 independent SSU non-detections: 92 SSUs with positive Yellowtail records also contain one or more zero rows. The 449 zero-only SSUs are the candidate non-detection group, subject to the validation below. The 481.0 NUM sum is not a raw total fish count or population estimate because the source's analysis-ready process averages replicate samples at the SSU.

### Method and zero-fill interpretation

The NOAA 2014 file's InPort metadata defines `STATION_NR` as the secondary sampling unit within a primary sampling unit; latitude, longitude, average depth, and underwater visibility are SSU-level fields. It defines `NUM` as the number of individuals of a given species and length observed in an SSU ([NOAA file metadata](https://www.fisheries.noaa.gov/inport/item/66420)).

The parent NOAA RVC lineage states that analysis-ready files are long-format tables in which replicate samples are averaged at the Second Stage Unit and all zeros are added to support calculations ([NOAA RVC parent metadata](https://www.fisheries.noaa.gov/inport/item/8585)). Therefore, `NUM=0` in this analysis-ready file is a source-generated zero value, not an independent raw diver observation. A zero-only SSU is a candidate surveyed non-detection, but is not yet an approved absence label until survey completion, sample denominator, and source-version/site inclusion are reconciled.

The official SEFCRI 2012–2016 report describes a 15 m diameter (177 m²) stationary point count. During the first five minutes, divers record species names, except target species such as snappers that are enumerated as soon as seen; during the second five minutes, counts and size ranges are recorded. The report says SSU density averages data collections at each secondary survey location, usually two and rarely one or three. It also reports 308 PSUs sampled in 2014 ([official report](https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf), pp. 8–10).

**Unresolved denominator discrepancy:** the extracted CSV contains 339 distinct `PRIMARY_SAMPLE_UNIT` identifiers, compared with 308 sampled PSUs in the report and 320 SEFCRI sites cited in the NCEI accession summary above. Do not assume these counts are interchangeable. The reason for the difference must be established from source version and inclusion rules before the 605 SSUs are used as a validated denominator.

### Scope and exclusions

This is fishery-independent reef/hardbottom RVC evidence from 2014, collected in May–October. It is not evidence for inshore flats, seagrass nursery areas, beach/shore access, recreational catch rates, current fish presence, or catch probability. Positive records are detections at survey SSUs and dates only. No site buffers, fish-location nodes, or movement edges were created. No records were promoted to production or exported to the `data` branch.

### Next gate

1. Reconcile 339 CSV PSU identifiers with the 308 PSUs in the SEFCRI report and the 320-site accession summary.
2. Verify that the 605 SSUs represent completed, valid sample units and determine how zero-filled species/length rows were constructed for this file.
3. Validate the replicate-average interpretation and preserve the distinction between SSU-level positive detections, zero-only candidate non-detections, and missing/unobserved samples.
4. Only after those checks, prepare a research-only Yellowtail evidence summary. Keep it separate from the inshore Bonefish, Permit, Snook, and Tarpon evidence streams.


### Follow-up implementation and validation: explicit PSU/SSU metrics

After inspecting the artifact, the audit summary fields were clarified so that `PRIMARY_SAMPLE_UNIT` identifiers and composite SSU keys are reported separately. The summary now includes mixed positive/zero SSU counts and identifies the zeros as source-generated analysis-ready values, consistent with NOAA's parent lineage metadata. The zero-only SSUs remain candidate non-detections until the denominator discrepancy and sample completion are reconciled.

Regression coverage includes a single SSU containing both positive and zero Yellowtail rows. Focused workflow [#25](https://github.com/markeetox/LUPITA/actions/runs/48440841235) passed **11/11** tests; full Python CI [#811](https://github.com/markeetox/LUPITA/actions/runs/48440841218) passed **530 tests, 0 failures, 115 warnings**. These push-triggered validations intentionally skipped live NOAA acquisition. The next manual audit run should regenerate the artifact with the clarified summary schema.

