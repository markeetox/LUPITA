# NOAA SEFCRI 2014 raw dictionary structure review

**Review date:** 2026-12-13  
**Source package:** NOAA NCEI accession 0156445, version 3.3  
**Survey region/year:** SEFCRI, 2014  
**Status:** research-only; schema review, not observation-data ingestion

## 1. Files inspected

The following files were read from the successfully acquired and selectively extracted 0156445 v3.3 archive (workflow [#49126022719](https://github.com/markeetox/LUPITA/actions/runs/49126022719), artifact [16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612)):

- `Data_Documentation/RawDataDictionary_Fish-Sample.csv`
- `Data_Documentation/RawDataDictionary_Fish-Species.csv`
- `Data_Documentation/RawDataDictionary_Fish-Substrate.csv`
- `Data_Documentation/RawDataDictionary_Fish-Boatlog.csv`
- `Data_Documentation/AR_DataDictionary.csv`

These are schema dictionaries. They do not contain raw sample, species-observation, or substrate observation rows.

## 2. Sample table dictionary

The sample dictionary lists:

| Field | Dictionary description |
|---|---|
| `MASTER_SAMPLE_CD` | Unique primary key |
| `DIVER_NR` | Diver number of sample taker |
| `BUDDY_NR` | Diver number of dive buddy |
| `SAMPLE_TYPE_NR` | Sample type; all samples are Bohnsack-Bannerot samples |
| `divhab`, `habname` | Habitat code/name from diver perspective |
| `YEAR`, `MONTH`, `DAY` | Sample date components |
| Dive/sample start/end hour/minute fields | Dive and sample timing |
| `divdepth`, `SAMPLE_DEPTH` | Deepest dive depth and sample depth |
| `FISHING_GEAR` | Fishing gear or debris |
| `fieldid` | “5 character field ID, consisting of site ID, station and replicate” |
| `UNDERWATER_VISIBILITY` | Visibility in meters |
| `WATER_TEMP` | Water temperature in Fahrenheit |
| `CURRENT` | Low, medium, or high current |
| `SAMPLE_DESCR` | Diver descriptive notes |

The dictionary establishes that the sample table was designed to hold environmental/context fields in addition to the sample identifier. It does not provide their actual 2014 SEFCRI values.

## 3. Species table dictionary

The species dictionary lists:

- `MASTER_SAMPLE_CD` (described as “Unique primary key”)
- `SPECIES_CD`
- `NUMBER_OF_INDIVIDUALS`
- `AVERAGE_LENGTH`
- `MIN_LENGTH`
- `MAX_LENGTH`
- `TIME_SEEN`
- `instance_field` and `instance_key`, both marked unused

## 4. Substrate table dictionary

The substrate dictionary also lists `MASTER_SAMPLE_CD` (described as “Unique primary key”) and includes:

- Maximum/minimum substrate depth
- Hard and soft vertical relief
- Hardbottom and soft-bottom relief categories
- Sand, hardbottom, and rubble percentages
- Biotic cover categories for sand and hardbottom, including bare sand, macroalgae, seagrass, sponge, turf algae, live coral, octocoral, and other-cover labels/percentages

The same `MASTER_SAMPLE_CD` field appears in all three dictionaries. This suggests a sample-level linkage design, but its actual uniqueness and join cardinality cannot be established without the corresponding raw SEFCRI rows. No join was attempted.

## 5. Boatlog identifier definition and internal inconsistency

The boatlog dictionary defines:

| Field | Dictionary description |
|---|---|
| `fieldid` | “5 character field ID, consisting of site ID, station and replicate” |
| `siteid` | Four-digit site ID referring to a randomly allocated grid |
| `STATION_NR` | Station/stage number in a two-stage survey design |
| `REPLICATE_CD` | One of two divers in a buddy pair |

The sample dictionary independently repeats the five-character `fieldid` description. This is now a confirmed dictionary-level discrepancy, not just a mismatch between a single InPort summary and the downloaded CSV.

The corrected 2014 boatlog has 1,213 unique `fieldid` values. All are six characters and all match the actual concatenation of `siteid`, `STATION_NR`, and `REPLICATE_CD`. The documented four-digit site ID plus station and replicate components is itself inconsistent with the five-character statement. The observed identifiers were not truncated, normalized, or rewritten.

## 6. Analysis-ready dictionary

The analysis-ready dictionary describes:

- `PRIMARY_SAMPLE_UNIT`: primary sample unit
- `STATION_NR`: secondary sampling unit within the primary sample unit
- Coordinates, depth, visibility, habitat, rugosity, stratum, region, species, length, number, and time-seen fields

It does not define the observed H/U suffixes in `PRIMARY_SAMPLE_UNIT`.

## 7. Separate-year 2016 process lead

NOAA InPort [item 66445](https://www.fisheries.noaa.gov/inport/item/66445) lists these 2016 SEFCRI files:

- `SEFCRI_2016_Samples-sample_sefcri2016_corrected.csv`
- `SEFCRI_2016_Samples-species_sefcri2016_corrected.csv`
- `SEFCRI_2016_Samples-substrate_sefcri2016_corrected.csv`
- `SEFCRI_Boatlog_2016_100m.csv`
- `verify_4_psu_sefcri2016-verify_4_psu.csv`
- `verify_4_psu_sefcri2016-verify_4_psu_corrected.csv`
- `verify_4_psu_sefcri2016-verify_psu_import.csv`

These are separate-year records. They may help explain a later raw-data and PSU-verification workflow, but they cannot define 2014 H/U semantics or replace missing 2014 observation records.

## 8. Conclusions and guardrails

**Established**
- The 2014 archive contains raw fish table dictionaries even though it does not contain the corresponding SEFCRI raw observation tables.
- The sample/species/substrate dictionaries share the `MASTER_SAMPLE_CD` field.
- Both sample and boatlog dictionaries state a five-character `fieldid`.
- The boatlog dictionary separately defines four-digit `siteid`, `STATION_NR`, and `REPLICATE_CD`.
- All 1,213 observed corrected 2014 boatlog `fieldid` values are six characters and match the component concatenation.

**Not established**
- The actual raw 2014 SEFCRI sample/species/substrate rows or their key cardinality.
- Whether `MASTER_SAMPLE_CD` can be used to reconstruct the 2014 analysis-ready aggregation.
- Why the dictionary says five characters.
- The meaning of H/U.
- The disposition of site IDs 3291, 3313, and 3900.
- Whether 2016 correction/verification semantics carry over to the 2014 processing.

**Next:** inspect the 2016 SEFCRI raw and verification files and their contemporaneous dictionaries strictly as a process comparison. No email or external request is planned.

No source observations, analysis-ready CSV, species profiles, model, scoring, thresholds, weights, production behavior, or `data` branch exports were changed.


## 9. Results of the 2016 process comparison

The separate-year 2016 SEFCRI archive has now been acquired and inspected (workflow [#49129316822](https://github.com/markeetox/LUPITA/actions/runs/49129316822), artifact [16682202647](https://github.com/markeetox/LUPITA/actions/runs/49129316822/artifacts/16682202647)). Its three verification stages are named `verify_4_psu`, `verify_4_psu_corrected`, and `verify_psu_import`.

In the 2016 initial verification table, `mod` is U for all 1,140 rows. The corrected table changes 38 rows to H: two replicate rows at station 2 for each of 19 site IDs. The import table forms `PRIMARY_SAMPLE_UNIT` by appending `mod` to `siteid`. Nineteen sites therefore have both U and H PSUs, with H at station 2; 266 sites have U only. The metadata does not define the literal meanings of H and U.

This is strong evidence that H/U suffixes in the 2016 analysis-ready PSU identifiers originate in a correction/verification/import workflow. It is not evidence that the 2014 suffixes were assigned by the same exact rules. In particular, the 2014 candidate data still contain five paired stems where H is station 1 and U is station 2, unlike the 2016 pattern. Keep those cases unresolved and preserve literal PSU identifiers.

The 2016 raw sample/species/substrate tables also confirm a working table structure: 1,140 unique sample keys, 1,140 matching substrate keys, and 22,425 species rows referencing those sample keys. This demonstrates the 2016 linkage, not the contents/cardinality of the missing 2014 SEFCRI tables.

See [the full 2016 process audit](SEFCRI_2016_PROCESS_AUDIT_2026-12-13.md) for the exact row counts, verification transformations, zero-layer comparison, metadata QA description, and limits.


## 10. Five 2014 H/U reverse-pattern sites isolated

The 2014 crosswalk artifact was reopened after the 2016 comparison. The five stems where H is station 1 and U is station 2 are `3048`, `3052`, `3115`, `3266`, and `3277`. All five have both A/B boatlog replicate rows for both stations and exact analysis-ready site/station/date matches. They are not unmatched or incomplete candidate joins.

- `3048`, 2014-08-07: H station 1 and U station 2; both mapped RGSH.
- `3052`, 2014-06-10: H station 1 mapped CPSH; U station 2 mapped RGSH.
- `3115`, 2014-05-07: both stations mapped LIRI; boatlog comments identify training divers (Patranella and Knowles) on both stations.
- `3266`, 2014-06-12: both stations mapped APRD.
- `3277`, 2014-07-11: both stations mapped RGDP; boatlog comments say “High Current, Low Vis.” on both stations.

These habitat/comment differences are descriptive only. None establishes why H was assigned to station 1 for these sites. The 2016 process comparison has H at station 2 in all 19 H-coded sites, so it does not resolve the five 2014 exceptions. Preserve all literal PSU identifiers and keep the candidate crosswalk exploratory.

See [the 2016 process audit](SEFCRI_2016_PROCESS_AUDIT_2026-12-13.md#41-exact-2014-reverse-pattern-sites).


## 11. Public catalog cross-check: fish metadata and separate benthic lookalike

NOAA InPort [item 66420](https://www.fisheries.noaa.gov/inport/item/66420) describes PRIMARY_SAMPLE_UNIT as the primary sample unit and STATION_NR as the secondary sampling unit within it. It describes DEPTH as average SSU depth in meters, UNDERWATER_VISIBILITY in meters, and RUGOSITY_CD as a SEFCRI field used for better stratification. The public metadata does not define the H/U suffixes. Its generic PRIMARY_SAMPLE_UNIT data-type label is Numeric, which does not explain the literal H/U values in the delivered analysis-ready CSV.

A similarly named SEFCRI 2014 boatlog is listed as InPort [item 66528](https://www.fisheries.noaa.gov/inport/item/66528). Its distribution URL points to accession 0156879, which the NOAA hierarchy identifies as the separate Benthic Data / coral-community assessment package. It is not part of fish accession 0156445 and is not the missing fish PSU verification/correction table. It was excluded from the H/U comparison; its similar title and five-character fieldid description must not be used to infer fish identifiers.

The research-only station comparison is documented in [the paired H/U station-attribute audit](SEFCRI_2014_HU_STATION_ATTRIBUTE_AUDIT_2026-12-13.md). No additional 2014 fish verification layer was located in this catalog check.
