# White Grunt validation-data audit

**Audit date:** 2026-11-30  
**Status:** Public metadata and report review complete; event-level CSV extraction not yet completed.  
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

The consolidated ERDDAP page loads and exposes the full variable schema and data extent. However, its constrained row-query endpoint was not accessible from this review environment, so White Grunt-specific row counts, sample-unit counts, date distribution, and coordinates remain unextracted. The page does confirm that the dataset contains a `SCIENTIFIC_NAME` field, so the official species code can be verified from records rather than inferred from the code-generation convention.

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

## 4. Validation strategy for the pilot

1. **Adult reef pilot:** use SEFCRI/RVC/NCRMP observations with known SSU coordinates, survey date, habitat code, depth, rugosity, and White Grunt counts/lengths.
2. **Temporal holdout:** if the 2012–2016 data are used to develop or calibrate the pilot, hold out 2021 data for a later temporal check. Avoid double-counting the 2016 CSV and the five-year summary as independent datasets.
3. **Non-detections:** use explicit zero records only when the corresponding SSU was actually surveyed and the analysis-ready data's zero semantics are verified. Never infer a zero from a missing record or unvisited grid cell.
4. **Survey effort:** preserve SSU/PSU identifiers, gear/method, sampled area, visibility, time seen, and protocol version. Survey detectability varies with method and conditions.
5. **Habitat join:** join fish SSUs to contemporaneous or appropriately dated benthic habitat and bathymetry at the actual survey coordinate, not to generic inlet buffers.
6. **Life stage:** use measured length classes, but do not claim that the reef point-count data adequately sample newly settled 0–5 cm juveniles.
7. **Regional scope:** keep SEFCRI southeast Florida, Florida Keys, and Dry Tortugas separate. The report documents different White Grunt occurrence/density between these regions and notes genetic lineage differences in the Florida Keys.
8. **Evaluation:** hold out entire sites/PSUs or years, not random rows from the same sample unit. Report calibration, discrimination, spatial coverage, and uncertainty separately.

## 5. Extraction status and blockers

- Public metadata, data dictionaries, and the 2012–2016 report were inspected.
- The 2016 and 2021 CSV download links and NCEI accession records were identified.
- Direct CSV download attempts from this environment failed; no raw row-level counts, sample totals, species codes, zero counts, or coordinates were extracted in this audit.
- Therefore the data are classified as **identified and promising, not yet ingested or validated**.
- The next data step is to obtain the analysis-ready CSVs in a permitted environment, verify `SPECIES_CD` from the official species code dictionary (do not assume the generated code), inspect zero records and survey-unit joins, then produce a row-level White Grunt validation inventory.

No production model, profile, site geometry, score, factor, or weight was changed.
