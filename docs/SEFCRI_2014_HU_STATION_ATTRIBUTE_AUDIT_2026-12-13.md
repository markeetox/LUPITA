# NOAA SEFCRI 2014 paired H/U station-attribute audit

**Review date:** 2026-12-13  
**Source package:** NOAA NCEI accession 0156445, version 3.3  
**Scope:** 34 numeric stems represented by both literal PRIMARY_SAMPLE_UNIT suffixes H and U  
**Status:** research-only diagnostic; no H/U semantics or production eligibility established

## 1. Inputs and method

The diagnostic uses the 2014 analysis-ready sefcri2014_dat2.csv and the final corrected 2014 100 m boatlog CSV preserved in the successful crosswalk artifact [16418584015](https://github.com/markeetox/LUPITA/actions/runs/48575334204/artifacts/16418584015).

The analysis-ready CSV repeats station-level fields across species rows. The script collapses those rows only when the complete station-level attribute signature agrees for a literal PSU/date/station key. Conflicting signatures are flagged rather than silently reduced. It retains literal H/U PSU values and uses the numeric four-digit stem only as an explicitly provisional boatlog siteid candidate.

For each paired stem, the comparison records:
- Literal H and U PSU values, date, station number, coordinates, depth, visibility, map-grid number, habitat code, rugosity code, subregion, and stratum.
- Matching boatlog station records, mapped habitat/depth/rugosity, ground-truth flag, comments, and available A/B replicate codes.
- Pair-level equality/difference counts and H-minus-U depth and visibility summaries.

Boatlog candidates are matched by candidate site ID + station + date. This is a continuation of the exploratory crosswalk, not an authoritative 2014 identifier definition.

## 2. Coverage and station mapping

- Analysis-ready source rows read: **287,786**.
- Corrected boatlog rows read: **1,213**.
- Paired numeric stems: **34**.
- Station rows in paired stems: **68**.
- H station 2 / U station 1: **29 pairs**.
- H station 1 / U station 2: **5 pairs**.
- Boatlog candidate keys matched: **68/68 paired station rows**.
- Every paired site has both A and B boatlog replicate records at both stations.

The five reverse-pattern stems remain 3048, 3052, 3115, 3266, and 3277. Their reverse pattern is not caused by missing candidate boatlog keys or absent replicate rows.

## 3. Station-attribute comparisons

| Attribute comparison | Same between H and U | Different / direction |
|---|---:|---:|
| Analysis-ready habitat code | 29 pairs | 5 pairs |
| Analysis-ready stratum code | 4 pairs | 30 pairs |
| Analysis-ready rugosity code | 6 pairs | 28 pairs |
| Depth | 3 equal | H deeper in 19; H shallower in 12 |
| Underwater visibility | 16 equal | H higher in 6; H lower in 12 |

For depth, H minus U has a mean of **+0.015 m**, median **+0.2 m**, minimum **−4.1 m**, and maximum **+3.3 m**. For underwater visibility, H minus U has a mean of **−0.503 m**, median **0 m**, minimum **−3.8 m**, and maximum **+4.6 m**.

The five pairs with different habitat codes are 3052, 3192, 3221, 3223, and 3257. Only 3052 is one of the five reverse station-pattern cases. The remaining habitat differences occur among the 29 H=station 2 / U=station 1 pairs.

Stratum and rugosity values vary substantially within pairs. Depth and visibility differences point in both directions. These comparisons do not produce a single observed station attribute that explains the H/U suffix assignment. They are descriptive counts, not a fitted or validated classification rule.

## 4. Interpretation and limits

The 2016 verification/import archive shows a later-year process in which correction tables assign H to station 2 at 19 sites before PRIMARY_SAMPLE_UNIT is formed. The 2014 paired records mostly show the same station-number pattern, but five fully matched sites reverse it. The 2016 process is a process analogue only; it does not establish the 2014 rule.

The 2014 station attributes inspected here do not explain the five reverse cases or establish what H and U mean. The corrected boatlog provides station-level mapped attributes and comments, but it is not the missing 2014 PSU verification/correction table. No attribute correlation should be promoted into a semantic definition without the contemporaneous processing record.

## 5. Reproducibility

Script: scripts/audit_sefcri_2014_hu_station_attributes.py  
Tests: tests/test_audit_sefcri_2014_hu_station_attributes.py  
Workflow: .github/workflows/south-florida-species-data-audit.yml

The manual workflow writes:
- sefcri_2014_hu_station_attribute_comparison.csv
- sefcri_2014_hu_station_attribute_summary.json

The output is a research artifact only. It does not modify NOAA source files, species profiles, production logic, scoring, thresholds, model weights, or the data branch.

## 6. Guardrails and next step

- Preserve all literal H/U PSU identifiers.
- Do not infer or expand H/U meanings.
- Do not transfer the 2016 correction rule to 2014.
- Do not validate zero-only SSUs as biological absences from this audit.
- Do not promote these comparisons into model features or production geometry.
- Continue looking for the missing 2014 verification/correction layer in public source/version records. The current public archive inventory does not contain it.

No email or external request is part of this work.


## 7. Public InPort metadata cross-check and excluded lookalike

NOAA InPort item [66420](https://www.fisheries.noaa.gov/inport/item/66420) defines PRIMARY_SAMPLE_UNIT as the primary sample unit and STATION_NR as the secondary sampling unit within it. It describes DEPTH as average SSU depth in meters, UNDERWATER_VISIBILITY in meters, and RUGOSITY_CD as a SEFCRI stratification field. The published field descriptions do not define H/U suffixes. The catalog's generic data type label for PRIMARY_SAMPLE_UNIT is Numeric, which does not explain the literal H/U strings in the delivered CSV.

A similarly named 2014 SEFCRI boatlog appears in NOAA InPort item [66528](https://www.fisheries.noaa.gov/inport/item/66528), but its download belongs to accession 0156879 under the separate Benthic Data / coral-community assessment package, not the fish assessment accession 0156445. It is therefore not the missing fish PSU verification table and was not joined or used in this audit. Its similar title and five-character fieldid description are not evidence about the fish dataset's H/U suffixes.

The current fish-package catalog inventory and the inspected 0156445 v3.3 archive remain the relevant source boundary. The separate benthic package is recorded here as an excluded lookalike so it is not mistaken for missing fish source material in later reviews.
## 8. Manual workflow reproduction

The manual workflow [#49133861399](https://github.com/markeetox/LUPITA/actions/runs/49133861399) completed all steps and uploaded artifact [16684669509](https://github.com/markeetox/LUPITA/actions/runs/49133861399/artifacts/16684669509). The artifact's generated JSON independently reproduced the 34-pair / 68-station result, all 68 provisional boatlog candidate matches, A+B replicate availability for both stations at every pair, and the attribute counts above. It reported no inconsistent or ambiguous station records. The focused workflow test step passed 36 tests.

The acquisition manifest also records a 90-second timeout while requesting the intermediate boatlog CSV. The job reused the previously verified source snapshot, so the final corrected boatlog and other cached inputs were available and the comparison completed. The manifest accurately reports 5 of 6 source acquisitions successful and acquisition_complete=false. The intermediate boatlog was not refreshed in this run. This is not evidence of a diagnostic failure, but it means this run must not be described as a complete fresh acquisition. No suffix semantics or production eligibility were established.


## 9. Intermediate vs final corrected boatlog comparison

The intermediate corrected boatlog was recovered from the previously acquired 0156445 v3.3 archive artifact [16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612) and compared with the final corrected 100 m boatlog. Both CSVs contain 1,213 unique `fieldid` values and all 1,213 IDs and dates match. However, they are not interchangeable: the intermediate file lacks explicit `siteid`, `STATION_NR`, `REPLICATE_CD`, and mapped station attributes; numeric coordinates differ on 26 replicate rows across 13 site/station keys, and four comment rows are shortened in the final file. Diver numbers are numerically identical despite zero-padding differences.

The source files do not explain the coordinate or comment changes. Retain both versions and use the final corrected 100 m boatlog for the provisional candidate join. Do not infer why each coordinate changed or treat the intermediate file as a substitute. Full source hashes and comparison details are recorded in [the intermediate boatlog comparison](SEFCRI_2014_INTERMEDIATE_BOATLOG_COMPARISON_2026-12-13.md).

This does not establish H/U suffix semantics or promote the candidate crosswalk to an authoritative identifier mapping. No production/model/scoring or data export changes.

