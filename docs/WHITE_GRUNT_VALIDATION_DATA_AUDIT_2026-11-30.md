# White Grunt validation-data audit

**Audit date:** 2026-11-30; extraction results added 2026-12-01  
**Status:** First NOAA ERDDAP extraction completed and artifact audited; source-semantic and spatial-validation checks remain open.  
**Purpose:** Identify usable fish-survey observations and their limits for the South Florida White Grunt pilot.

## 1. Best adult reef-habitat validation source: SEFCRI 2012–2016

The *Southeast Florida Coral Reef Fishery-Independent Baseline Assessment: 2012–2016 Summary Report* is directly relevant to the South Florida adult reef model.

### Survey design and footprint

- The five-year compilation contains surveys from **1,360 Primary Sampling Units (PSUs)** sampled in 2012–2016.
- More than **1.2 million fish**, representing 305 species and 70 families, were recorded.
- Sampling occurred annually from May through October.
- The study area covered hardbottom and reef habitats from the northern boundary of Martin County south to Government Cut in Miami-Dade County.
- A Second-Stage Sample Unit (SSU/site) covers **177 m²**.
- The survey was stratified by habitat, depth, relief, and reef-fish assemblage region. The report identifies water depth, reef type, bottom relief, and location as primary determinants of fish distribution.

### White Grunt results

For the SEFCRI southeast Florida region, the report gives:
- Mean percent occurrence per SSU: **43.8%**.
- Mean density: **1.89 fish per SSU**.
- White Grunt ranked 14th in frequency of observation and 19th in abundance among the study's recorded species.
- Average observed length in the southeast Florida region: **18.0 cm**; 43.5% were classified as exploited phase (at least 20 cm).
- The Florida Keys and Dry Tortugas had higher mean occurrence and density than the SEFCRI region.
- The report notes that early juvenile fish (0–5 cm) were scarce across many exploited species and explains this may reflect nursery areas not sampled, point-count detection limitations, low recruitment, or a combination.

### Interpretation

This is strong regional baseline evidence for adult/reef-associated White Grunt. It is not a direct test of juvenile seagrass nursery suitability. The early-juvenile caveat is especially important: do not use the reef survey's low juvenile counts as proof that nursery habitat is absent.

The report's 43.8% occurrence and 1.89 fish/SSU are region-wide summaries, not site-level predictions or universal abundance values. They must not be copied into model factor weights.

Source:
- Kilfoyle et al. (2017), NOAA/FDEP report (published 2018): https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf
- FDEP report page: https://floridadep.gov/rcp/coral/documents/southeast-florida-coral-reef-fishery-independent-baseline-assessment-2012-2016

## 2. NOAA RVC/NCRMP event-level datasets

### NOAA Reef Visual Census data (1979–present)

NOAA InPort identifies a continuing, fisheries-independent, two-stage stratified random monitoring program that reports frequency of occurrence, density/abundance, and length frequency for reef fish throughout the Florida Reef Tract. The listed geographic extent includes the southeast Florida reef tract.

The InPort metadata describes analysis-ready files as long-format data where replicate samples are averaged at the SSU and **all zeros are added** to support correct calculations. This zero structure is potentially valuable for separating surveyed non-detections from unvisited locations, provided the sample table and station metadata are joined correctly.

Source: NOAA InPort item 8585: https://www.fisheries.noaa.gov/inport/item/8585

The NOAA RVC analysis download landing page was identified, but timed out during this review. No event-level data were extracted from that endpoint.

### Consolidated NOAA ERDDAP reef-fish survey table (2014–2024)

The NOAA NCEI ERDDAP dataset `CRCP_Reef_Fish_Surveys_Florida` is an especially promising row-level source. Its current metadata page reports:
- observation period **2014-05-06 through 2024-11-26**;
- geographic extent **24.4306–27.18972° N, 83.10363–79.9938° W**, covering the Florida Reef Tract survey footprint from Dry Tortugas through Miami to north of Martin County;
- point records with survey date/time, latitude/longitude, depth, habitat code and description, rugosity, subregion, species code, scientific/common name, fish length, count, time seen, region, and protection status;
- `STATION_NR` values 1–2, consistent with the two SSUs per PSU design;
- `NUM` has a reported range including zero, and the parent NOAA RVC metadata describes analysis-ready products as adding zeros at surveyed SSUs.

The first successful constrained row extraction completed on 2026-12-01. The artifact results and limitations are documented in Section 7 below. The extracted rows confirm the official scientific name, common name, and species code directly rather than inferring the code from its naming convention.

Source:
- NOAA NCEI ERDDAP: https://www.ncei.noaa.gov/erddap/tabledap/CRCP_Reef_Fish_Surveys_Florida.html
- NOAA InPort dataset record: https://www.fisheries.noaa.gov/inport/item/69160

### 2016 SEFCRI analysis-ready data

NOAA NCEI accession 0169400 includes a public **18 MB** `SEFCRI_2016_AnalysisReady.csv` file for southeast Florida. Its metadata describes:
- stationary point-count surveys using a **7.5 m radius cylinder**;
- two-stage stratified random sampling;
- sampling from Miami north to Martin County within the wider Florida Reef Tract survey;
- fields for year/month/day, SSU coordinates, average depth, visibility, habitat code, rugosity, subregion, species code, length, count, time seen, protection status, and stratum;
- year-specific protocols and QA/QC.

The record states that the analysis-ready data are the intended public product; raw and verification files are included in the archive but were originally intended for request-based distribution.

Sources:
- NOAA InPort item 66424: https://www.fisheries.noaa.gov/inport/item/66424
- SEFCRI 2016 analysis-ready file metadata: https://www.fisheries.noaa.gov/inport/item/66430
- NCEI accession: https://www.ncei.noaa.gov/archive/accession/0169400

### 2021 SEFCRI analysis-ready data

NOAA NCEI accession 0253454 includes a public **17 MB** `NCRMP_SEFCRI2021_Fish_Data01_AnalysisReady.csv` file for surveys from 2020-06-29 to 2021-10-27. It covers the Florida Reef Tract's SEFCRI region (Miami north to Martin County), Florida Keys, and Dry Tortugas.

Metadata describes:
- stationary point counts using a **7.5 m radius cylinder**;
- two-stage stratified random design;
- species composition, density, size structure, and abundance;
- coordinates, depth, visibility, habitat code, subregion, species code, length, count, time seen, protection status, and stratum fields;
- QA/QC and an analysis-ready dataset where replicates are averaged at SSU and zeros are included.

This is a promising later-year temporal holdout for a model developed without 2021 fish observations. It shares the broader NCRMP/RVC survey framework with earlier datasets, so it is a temporal holdout within the same monitoring family, not a fully independent survey method.

Sources:
- NOAA InPort item 69160: https://www.fisheries.noaa.gov/inport/item/69160
- SEFCRI 2021 analysis-ready data metadata: https://www.fisheries.noaa.gov/inport/item/69165
- NCEI accession: https://www.ncei.noaa.gov/archive/accession/0253454

## 3. FWC Fisheries-Independent Monitoring subset

The SECOORA ERDDAP dataset `FIMMAP_Counts.subset` exposes FWC/FWRI Fisheries-Independent Monitoring counts and includes White Grunt (*Haemulon plumierii*) observations. Its current subset page reports 7,429 distinct combinations, 55 survey-event options, and only one water-body option: Sarasota Bay, Florida.

This subset is not a South Florida validation source. It may provide an inshore/estuarine comparison in Sarasota Bay, but its gear, habitat, and geography differ from the SEFCRI reef survey. Do not pool these observations with the reef survey without retaining dataset, gear, water body, and survey design.

Sources:
- SECOORA ERDDAP: https://erddap.secoora.org/erddap/tabledap/FIMMAP_Counts.subset
- FWC Fisheries-Independent Monitoring program: https://myfwc.com/research/saltwater/fim/

## 4. Juvenile habitat evidence and data-access gap

### NOAA Florida Bay juvenile survey report

Powell et al. (2007), *Juvenile and Small Resident Fishes of Florida Bay*, summarizes bi-monthly otter-trawl collections in Florida Bay basins from 1984–2001:
- **1,606 White Grunt** were collected, ranking 8th among 39 otter-trawl species in the report's table.
- White Grunt were most abundant in western Florida Bay and absent from north-central and eastern areas; densities differed among strata and subdivisions.
- The report says most collected fish were stage 0, stage 1, and stage 2 juveniles; subadults and adults were rarely collected.
- It describes juvenile recruitment into Florida Bay mainly from Gulf of Mexico waters, with some Atlantic recruitment.
- These are historical basin/stratum summaries, not a contemporary georeferenced South Florida site table. They are useful regional juvenile evidence but cannot directly validate present-day Biscayne Bay polygons.

The same report summarizes Lindeman (1997) field work in Biscayne Bay:
- Recently settled White Grunt use attached seagrasses and macroalgae, detached macroalgae, invertebrate assemblages (gorgonians, sponges, corals), and sedimentary habitats.
- Juveniles 15–50 mm standard length use similar habitats and additionally exposed hardbottom and red mangrove prop roots.
- Juveniles larger than 50 mm use red mangrove prop roots and invertebrate assemblages and were absent from attached seagrass beds/macroalgae in the cited study.
- The report notes a different Florida Bay observation: White Grunt were not collected in mangrove prop roots there. This is a warning against transferring habitat-use proportions between Biscayne Bay and Florida Bay.

Source:
- Powell et al. (2007), NOAA Professional Paper NMFS 6: https://repository.library.noaa.gov/view/noaa/3510/noaa_3510_DS1.pdf
- Lindeman (1997) dissertation metadata: https://scholarship.miami.edu/esploro/outputs/doctoral/Development-of-grunts-and-snappers-of/991031447820302976

### FWC statewide seagrass polygons

FWC/FWRI's public `Seagrass_Statewide` MapServer (layer 15) is a potential environmental geometry source:
- polygon layer with `DESCRIPT`, `SOURCEDATE`, `METADATA`, `SEAGRASS`, `OBJECTID`, and `last_edited_date` attributes;
- broad categories: `Continuous Seagrass` and `Patchy (Discontinuous) Seagrass`;
- component source dates range 1987–2025; compilation described as complete from data available to FWRI in August 2026;
- integrates Unified Florida Reef Tract Map v2 seagrass source data from 2004–2015 between St. Lucie County and the Dry Tortugas;
- not all areas are mapped; not all source polygons come from photography; some were field measurements;
- explicitly not suitable for time-series comparison against earlier statewide compilations and not a survey or navigation product.

The map is suitable for current broad habitat geometry context only if each polygon retains its source date and metadata. Unmapped area remains unknown. Continuous/patchy categories are not direct measurements of fish nursery use or seagrass density on a common scale.

Source:
- FWC/FWRI item metadata: https://gis.myfwc.com/hosting/rest/services/Open_Data/Seagrass_Statewide/MapServer/info/iteminfo
- Layer 15 metadata: https://gis.myfwc.com/hosting/rest/services/Open_Data/Seagrass_Statewide/MapServer/15?f=pjson

### FWC Fisheries-Independent Monitoring (FIM) data-access status

FWC's FIM program is the most promising general source for estuarine juvenile observations: it samples multiple Florida estuaries monthly using stratified-random habitat sampling, reports roughly 10,000 net deployments annually, and records species, length/count, coordinates, water quality, bottom type, SAV, and shoreline vegetation. The statewide program spans multiple regions and began in 1989.

However, the SEACAR Program 69 page says the FIM database is by request from the FWC FIM program director, and its download form requires a valid email address and organization/purpose details. The currently exposed SECOORA FIM subset is Sarasota Bay only. Per the project's no-outreach preference, no request or contact was initiated. Therefore FIM is identified as a potentially strong but currently inaccessible South Florida juvenile dataset.

Sources:
- FWC FIM Program: https://myfwc.com/research/saltwater/fim/
- Florida SEACAR Program 69: https://data.florida-seacar.org/programs/details/69
- SECOORA FIM subset: https://erddap.secoora.org/erddap/tabledap/FIMMAP_Counts.subset

## 5. Validation strategy for the pilot

1. **Adult reef pilot:** use SEFCRI/RVC/NCRMP observations with known SSU coordinates, survey date, habitat code, depth, rugosity, and White Grunt counts/lengths.
2. **Temporal holdout:** if the 2012–2016 data are used to develop or calibrate the pilot, hold out 2021 data for a later temporal check. Avoid double-counting the 2016 CSV and the five-year summary as independent datasets.
3. **Non-detections:** use explicit zero records only when the corresponding SSU was actually surveyed and the analysis-ready data's zero semantics are verified. Never infer a zero from a missing record or unvisited grid cell.
4. **Survey effort:** preserve SSU/PSU identifiers, gear/method, sampled area, visibility, time seen, and protocol version. Survey detectability varies with method and conditions.
5. **Habitat join:** join fish SSUs to contemporaneous or appropriately dated benthic habitat and bathymetry at the actual survey coordinate, not to generic inlet buffers.
6. **Life stage:** use measured length classes, but do not claim that the reef point-count data adequately sample newly settled 0–5 cm juveniles.
7. **Regional scope:** keep SEFCRI southeast Florida, Florida Keys, and Dry Tortugas separate. The report documents different White Grunt occurrence/density between these regions and notes genetic lineage differences in the Florida Keys.
8. **Evaluation:** hold out entire sites/PSUs or years, not random rows from the same sample unit. Report calibration, discrimination, spatial coverage, and uncertainty separately.

## 6. Extraction status and blockers

- Public metadata, data dictionaries, and the 2012–2016 report were inspected.
- The 2016 and 2021 CSV download links and NCEI accession records were identified.
- Added research-only extractor `scripts/audit_white_grunt_rvc.py` and tests in `tests/test_white_grunt_rvc.py`. The script queries NOAA ERDDAP by scientific name, region, and year; writes local CSV and JSON summary files; and does not feed production scoring or commit raw fish observations.
- Full Python suite and species audit passed after implementation: [workflow run 46422372523](https://github.com/markeetox/LUPITA/actions/runs/46422372523), **346 passed, 115 warnings**.

Run from the repository root when network access is available:

```bash
python scripts/audit_white_grunt_rvc.py --region SEFCRI --start-year 2014 --end-year 2024
```

If the source uses the older spelling in its scientific-name field, pass `--alternate-scientific-name "Haemulon plumieri"`. The default query uses `Haemulon plumierii`. The script reports zero-only station groups as candidates only; the station universe and zero semantics still require verification. It also excludes the documented `-9` missing-length sentinel from length ranges and reports its count.
- Direct CSV download attempts from this environment failed; no raw row-level counts, sample totals, species codes, zero counts, or coordinates were extracted in this audit.
- Therefore the data are classified as **identified and promising, not yet ingested or validated**.
- The next data step is to obtain the analysis-ready CSVs in a permitted environment, verify `SPECIES_CD` from the official species code dictionary (do not assume the generated code), inspect zero records and survey-unit joins, then produce a row-level White Grunt validation inventory.

No production model, profile, site geometry, score, factor, or weight was changed.


## ERDDAP CSV parser correction | 2026-12-01

A code review found that ERDDAP `.csv` responses contain two header rows: variable names followed by units. The extractor previously passed the entire response directly to `csv.DictReader`, which would incorrectly interpret the units row as a fish observation and could contaminate counts, station grouping, and ranges. Updated `scripts/audit_white_grunt_rvc.py` to parse and validate the units row before constructing records, and added regression tests for normal and malformed units rows. NOAA metadata confirms `NUM` is the number of individuals of a species/length in a secondary sampling unit, `STATION_NR` identifies the secondary unit within a primary unit, and `RUGOSITY_CD` applies to SEFCRI only. NOAA ERDDAP metadata lists coverage 2014-05-06 through 2024-11-26 and the SEFCRI region. Source: https://www.ncei.noaa.gov/erddap/tabledap/CRCP_Reef_Fish_Surveys_Florida.html. The manual-only workflow `.github/workflows/white-grunt-rvc-audit.yml` now runs this extraction on demand and uploads local CSV/JSON diagnostics as a 14-day artifact. Python CI run [46670083298](https://github.com/markeetox/LUPITA/actions/runs/46670083298) completed successfully: **348 tests passed, 0 failed, 115 warnings**; the species profile audit and artifact upload also succeeded. No row-level fish observations have yet been extracted and no production model or score was changed.


## ERDDAP HTTP 400 query-encoding fix | 2026-12-01

The first manual extraction run [46670842814](https://github.com/markeetox/LUPITA/actions/runs/46670842814) failed at the NOAA request stage, before any CSV parsing or output artifact creation. The run log reported HTTP 400 for both scientific-name attempts. Review of the exact URL builder found that it left double quotes around string constraints and comparison operators (`>=`, `<=`) unescaped. Updated `build_query_url` to percent-encode string-literal quotes and comparison operators while preserving ERDDAP query delimiters, and updated tests to assert the encoded URL form. NOAA's current tabledap variable listing was checked against the extractor's requested columns; the requested fields, including `HABITAT_TYPE`, are present. Python CI [46671192714](https://github.com/markeetox/LUPITA/actions/runs/46671192714) is validating this correction. The extraction has not yet succeeded; no row-level observations or artifacts are available, and no production model/scoring data were changed.


## 7. First successful extraction and artifact audit | 2026-12-01

Manual workflow [run 46673362563](https://github.com/markeetox/LUPITA/actions/runs/46673362563) completed successfully on `main`. The subsequent extractor summary correction and regression tests passed Python CI [run 46674253737](https://github.com/markeetox/LUPITA/actions/runs/46674253737): 348 passed, 0 failed, 115 warnings. Re-run the manual workflow once to regenerate the JSON summary with the corrected SSU and abundance labels. The first workflow extracted NOAA NCEI ERDDAP rows and uploaded artifact `white-grunt-rvc-audit` (artifact ID `15501946539`, 71,400 bytes; expires 2026-12-15). The artifact contains `white_grunt_rvc_rows.csv` and `white_grunt_rvc_summary.json`. Raw rows remain in the expiring workflow artifact and were not committed to the repository.

### Extracted coverage

- Query: `CRCP_Reef_Fish_Surveys_Florida`, `REGION=SEFCRI`, `SCIENTIFIC_NAME=Haemulon plumierii`, survey years 2014–2024.
- 5,250 species/length records returned; all 5,250 have the expected scientific name `Haemulon plumierii`, common name `white grunt`, and species code `HAE PLUM`.
- Survey years present: 2014 (1,356 rows), 2016 (1,480), 2021 (797), 2022 (784), and 2024 (833). No records were returned for 2015 or 2017–2020 or 2023; this is observed query coverage, not proof that no surveys occurred in those years.
- 2,066 distinct SSU keys were formed from primary sample unit, secondary station number, survey date, and region. 944 SSUs had a positive sum of `NUM`; 1,122 had only zero-valued rows. This yields a provisional 45.7% positive-SSU share. Keep it provisional until the current ERDDAP table's sample universe and zero semantics are independently verified.
- 2,124 rows have `NUM=0`; 3,126 rows have `NUM>0`; no invalid/negative NUM rows were excluded.
- Geographic coordinates span 25.76163–27.18972° N and -80.15757 to -79.99380° W in this SEFCRI extraction.
- Eleven named habitat categories are present, plus 21 rows with unknown habitat. Nine SSUs have unknown habitat after aggregation.
- Subregions represented: Broward-Miami, Deerfield, Martin, North Palm Beach, and South Palm Beach.
- Depth spans 1.5–30.6324 m. No `-9` missing-length sentinel occurred. `length_fish=0` occurs on zero-count rows and is not treated as a measured fish length.
- `RUGOSITY_CD` is missing on all 833 rows from 2024; do not treat rugosity as available for those records.

### Important interpretation limits

- NOAA ERDDAP metadata defines `NUM` as the number of individuals of a species and length observed in an SSU. However, 2,640 of the extracted NUM values are fractional. NOAA's RVC metadata says analysis-ready data average replicate samples at the SSU and add zeros; NCRMP/RVC documentation further describes diver-pair averaging and distributing observations across length bins. Therefore the reported `sum(NUM)=3,876.34` is a derived abundance-value sum, **not a literal count of 3,876.34 fish**. Summary output must call this `sum_num`, not `total_individuals`.
- The `sample_year` field is internally inconsistent with the actual survey year/date: 2,836 rows are null, 1,617 are zero, 677 say 2020 while `YEAR` and `Date_UTC` say 2021, and 120 say 2021. Use `YEAR` and `Date_UTC` for temporal analysis; retain `sample_year` only as a flagged source field.
- The NOAA metadata describes `STATION_NR` as the secondary sampling unit within a primary sampling unit and `YEAR` as the year the survey was done. The 2,066 count is therefore an SSU-level grouping, not a count of unique PSUs.
- The extraction is an adult reef/hardbottom survey subset. It does not validate juvenile seagrass nursery use, Biscayne Bay flats, mangrove prop-root habitat, or non-reef site geometries.
- The source metadata describes `RUGOSITY_CD` as applying to SEFCRI; in this actual extract, it is missing for all 2024 rows. Missing rugosity remains unknown, not low relief.
- Year-specific positive-SSU shares vary (2014: 43.1%; 2016: 52.3%; 2021: 23.0%; 2022: 48.2%; 2024: 59.6%). Do not read these differences as a biological trend without checking survey design, effort, protocol, detectability, and temporal comparability.
- Habitat-specific raw positive shares are descriptive only. Sampling is stratified and unbalanced across habitats; do not convert these raw proportions into model weights or site suitability scores.

### Next validation steps

1. Verify the current ERDDAP product's zero rows against the parent NOAA RVC/NCRMP analysis-ready sample universe and sample/boatlog metadata. Keep zero-only SSUs as candidate non-detections until that join is complete.
2. Reconcile the fractional `NUM` processing and the `sample_year` anomalies against the dataset-specific data dictionary, accession lineage, and survey protocols. The NOAA parent RVC metadata and current table schema are evidence, but not a substitute for dataset-specific processing notes.
3. Check whether 2021, 2022, and 2024 use comparable sampling designs and whether missing rugosity in 2024 can be recovered from a separate station/benthic table.
4. Compare the 2014/2016 extracted subset with the published 2012–2016 SEFCRI report's 43.8% mean occurrence per SSU only after matching denominator, survey years, and aggregation method. The similarity is a useful cross-check lead, not validation by itself.
5. Build the validation table at the SSU/site level, preserve site/year/stratum and effort fields, and hold out entire sites or years. Keep the adult reef model separate from juvenile nursery evidence.

Sources:
- NOAA NCEI ERDDAP schema and variable definitions: https://www.ncei.noaa.gov/erddap/tabledap/CRCP_Reef_Fish_Surveys_Florida.html
- NOAA InPort RVC metadata and analysis-ready processing notes: https://www.fisheries.noaa.gov/inport/item/8585
- NCRMP/RVC analysis-ready methodology discussion: https://sedarweb.org/documents/sedar-103-rd-06-sedar-80-wp-02-national-coral-reef-monitoring-programs-reef-fish-visual-census-metadata-for-the-u-s-caribbean/
- NCRMP 2024 RVC protocol: https://repository.library.noaa.gov/view/noaa/60872/noaa_60872_DS1.pdf


## 8. Re-run artifact and zero-semantics follow-up | 2026-12-01

The corrected extractor was rerun manually and the resulting artifact was downloaded and checked: [workflow 46675924219](https://github.com/markeetox/LUPITA/actions/runs/46675924219), artifact ID `15502838583` (temporary; expires 2026-12-15). The CSV contains 5,250 rows, matching the JSON summary. The corrected JSON reports:

- 2,066 SSUs, grouped by primary sample unit, station number, survey date, and region.
- 944 positive SSUs and 1,122 zero-only candidate SSUs.
- 2,640 fractional `NUM` rows; `sum_num=3876.34` is a derived abundance-value sum, not a literal fish count.
- All SSU grouping identifiers are present on every row.
- `RUGOSITY_CD` is missing on all 833 rows from 2024.

### Zero-row interpretation: still provisional

The current NOAA ERDDAP schema defines `NUM` as the number of individuals of a species and length observed in an SSU, and identifies `STATION_NR` as the secondary sampling unit within a primary sampling unit. The SEFCRI 2012–2016 report describes a two-stage design: 100 m PSU/site cells, second-stage randomized locations, and arithmetic averaging of adjacent buddy-team counts. General NCRMP/RVC analysis-ready documentation states that zero values are included for species not observed. These sources support the interpretation of explicit zero rows as meaningful in RVC analysis-ready products, but they do not yet establish that the consolidated Florida ERDDAP table applies identical zero-row construction across every year represented here (2014, 2016, 2021, 2022, 2024).

Therefore, the 1,122 zero-only SSUs remain **candidate surveyed non-detections**, not validated absences. The next check is a year-by-year join against the parent SEFCRI analysis-ready datasets and sample/grid universe, with the dataset-specific data dictionary and processing notes. Do not infer absences from missing rows. No scoring, species profile, or production behavior changed.



## 9. Parent analysis-ready zero-semantics validation | 2026-12-01

NOAA InPort parent analysis-ready files were identified for SEFCRI 2014, 2016, and 2021: items [66420](https://www.fisheries.noaa.gov/inport/item/66420), [66430](https://www.fisheries.noaa.gov/inport/item/66430), and [69165](https://www.fisheries.noaa.gov/inport/item/69165). The records define PSU/SSU identifiers and NUM as individuals of a given species and length observed within an SSU.

Added a validator that constructs the parent SSU universe, filters White Grunt by normalized NOAA species code, and distinguishes explicit parent zero rows from absent White Grunt rows and SSUs outside the parent universe. The existing manual White Grunt workflow downloads the three parent files and packages the CSVs plus comparison JSON in one temporary artifact. Implementation details are in [WHITE_GRUNT_PARENT_ZERO_VALIDATION_2026-12-01.md](WHITE_GRUNT_PARENT_ZERO_VALIDATION_2026-12-01.md).

The validator and tests are committed; Python CI run [46678047282](https://github.com/markeetox/LUPITA/actions/runs/46678047282) passed **352 tests, 0 failures, 115 warnings**. The manual parent-data comparison has not yet executed. Therefore, the 1,122 zero-only SSUs remain candidate non-detections. The 2014/2016/2021 parent files cannot by themselves validate 2022/2024 records or prove the complete construction of the consolidated multi-year ERDDAP product. No raw data or production scoring changes.


## 2026-12-01 | NOAA RVC row-level extract inspected

Added [WHITE_GRUNT_RVC_ROW_AUDIT_2026-12-01.md](WHITE_GRUNT_RVC_ROW_AUDIT_2026-12-01.md) with row-level counts, sample-unit breakdown, survey habitat breakdown, temporal/geographic scope, and field-quality caveats.

The inspected extract has 5,250 rows and 2,066 SSUs: 944 positive SSUs and 1,122 zero-only candidate SSUs. It covers five source YEAR values (2014, 2016, 2021, 2022, 2024) and 11 named reef survey habitat classes. Fractional NUM values mean the sum is not a literal fish total. The helper `sample_year` field is inconsistent with YEAR and is not used for temporal analysis.

Parent-file validation is still unresolved. The report from [run 46703339084](https://github.com/markeetox/LUPITA/actions/runs/46703339084) records 0/3 parent years validated because all NOAA parent CSV downloads timed out. The workflow was green because it handled the failures and uploaded the report; zero semantics were not confirmed. The later [run 46709459973](https://github.com/markeetox/LUPITA/actions/runs/46709459973) failed at the optional legacy archive probe and skipped parent comparison.

All 1,122 zero-only SSUs remain provisional. Positive records are observed presences in the extract, but the species-filtered extract is not the complete surveyed SSU universe. No zero is used as absence, and no prevalence or scoring statistic is promoted from these rows.

