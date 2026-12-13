# NOAA SEFCRI 2014 site and SSU denominator reconciliation

**Review date:** 2026-12-13  
**NOAA accession:** 0156445, version 3.3  
**Inputs:** sefcri2014_dat2.csv and the final corrected 100 m SEFCRI boatlog  
**Status:** research-only candidate-key accounting; no authoritative PSU crosswalk or production eligibility established

## 1. Question

The published records use three different site counts:

- NOAA NCEI accession 0156445 describes **320 SEFCRI sites** in its 2014 mission abstract: https://www.ncei.noaa.gov/metadata/granule/geoportal/rest/metadata/item/NCRMP-Fish-Florida.0156445/html
- The SEFCRI 2012–2016 partner-agency baseline report records **308 PSUs/sites sampled in 2014**. Table 3 breaks the 308 down by agency: NSUOC 202, FWC Tequesta 50, FDEP-CRCP 23, Miami-Dade County 24, Broward County 9, and zero for NOAA-SEFSC and FDEP-West Palm. https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf
- The analysis-ready CSV contains **339 literal PRIMARY_SAMPLE_UNIT strings**, which form **305 distinct four-digit numeric stems** when the final H/U character is used only as a pattern for this diagnostic.

The 320 and 308 published counts are not reconciled by the available documents. The report describes a five-year partner-agency baseline and says 2014 SEFCRI RVC data were included in NCRMP datasets in 2014 and 2016. The NOAA accession describes the 2014 Florida NCRMP mission and separately states 320 SEFCRI sites. The reviewed source material does not explain the 12-site difference. Do not assume the 320 is a planned count, an earlier count, or a superset until a source defines it.

## 2. Reproducible source-level accounting

The analysis-ready CSV and final corrected boatlog from the 2014 audit artifact were independently replayed with scripts/audit_sefcri_2014_denominator.py.

| Measure | Analysis-ready CSV | Final corrected boatlog |
|---|---:|---:|
| Literal PSU identifiers / distinct site IDs | 339 | 308 |
| Numeric PSU stems (candidate site IDs) | 305 | 308 |
| Distinct site/station/date keys | 605 | 614 |
| Sites with two station keys | 300 | 306 |
| Sites with one station key | 5 | 2 |

The four-digit stem is compared provisionally with the boatlog siteid, with exact station number and calendar date. This is an exploratory key test only. The script retains literal H/U PSU strings and reports collisions rather than merging them.

All **605/605** analysis-ready site/station/date keys have a candidate boatlog key. The boatlog has **9 keys without an analysis-ready match**. Three boatlog siteid values have no analysis-ready stem: 3291, 3313, and 3900.

## 3. Exact accounting of the 9 unmatched boatlog keys

| Site ID | Boatlog stations | Analysis-ready stations | Unmatched boatlog station key(s) | Replicate rows on unmatched key(s) |
|---|---|---|---|---:|
| 3057 | 1, 2 | 1 | 2 | 2 (A/B) |
| 3102 | 1, 2 | 2 | 1 | 2 (A/B) |
| 3149 | 1, 2 | 1 | 2 | 2 (A/B) |
| 3291 | 1, 2 | none | 1, 2 | 4 (A/B at each station) |
| 3313 | 1, 2 | none | 1, 2 | 4 (A/B at each station) |
| 3900 | 1, 2 | none | 1, 2 | 4 (A/B at each station) |

This accounts for all nine unmatched keys: three additional station keys at partially represented sites (3057, 3102, 3149), plus six station keys at three sites with no analysis-ready stem (3291, 3313, 3900).

Five represented analysis-ready stems have only one station key:

- 3057U: station 1 is present in analysis-ready data; boatlog also has station 2.
- 3102H: station 2 is present; boatlog also has station 1.
- 3149U: station 1 is present; boatlog also has station 2.
- 3256U: station 1 is present; boatlog has only station 1, and only replicate A.
- 3348U: station 2 is present; boatlog has only station 2, with A/B replicates.

The other 300 analysis-ready stems have two station keys each. The five one-station cases are not all the same kind of discrepancy: three have a second boatlog station with no analysis-ready counterpart, while two have only one station in the boatlog itself.

## 4. What is now reconciled

The arithmetic between the two source files is complete at the candidate-key level:

- 308 distinct boatlog site IDs.
- 3 of those site IDs have no analysis-ready stem, leaving 305 represented numeric stems.
- Those 305 stems contribute 605 analysis-ready station/date keys: 300 with two stations and 5 with one.
- The final boatlog contains 614 station/date keys; 9 do not have an analysis-ready counterpart.
- No analysis-ready candidate key is unmatched, and no analysis-ready numeric stem lacks a boatlog site ID.

This explains how the observed 308 boatlog site IDs, 305 analysis-ready numeric stems, 339 literal PSU strings, and 605 analysis-ready SSUs relate arithmetically. It does **not** explain why the three site IDs or the nine station keys are absent from the analysis-ready file, why three of the five single-station sites have an extra boatlog station, or why the other two sites have only one station in the boatlog.

The 2012–2016 report's 308-site total agrees with the 308 distinct boatlog site IDs. This is independent count-level corroboration, not proof that every boatlog site is represented in the analysis-ready data. The NCEI accession's 320-site statement remains a separate unresolved published count, 12 higher than the partner-agency report/boatlog count.

## 5. Interpretation limits

- H/U suffix meanings remain unknown. Do not remove, reinterpret, or merge them.
- A numeric-stem/siteid match plus station/date is still a candidate crosswalk, not an authoritative identifier definition.
- Absence of an analysis-ready row does not establish that no survey occurred, that a site was invalid, or that fish were absent.
- Boatlog comments and mapped habitat codes are descriptive source fields, not explanations for data omission.
- The 2016 verification workflow is a separate-year process analogue and cannot fill 2014 gaps.
- Zero-only SSUs remain unvalidated candidate non-detections, not confirmed biological absences.
- No source rows, species profiles, prediction logic, model/scoring, production data, or data branch exports were changed.

## 6. Reproduction

Script: scripts/audit_sefcri_2014_denominator.py  
Tests: tests/test_audit_sefcri_2014_denominator.py  
Workflow: .github/workflows/south-florida-species-data-audit.yml

The manual research workflow writes sefcri_2014_denominator_reconciliation.json and sefcri_2014_site_denominator_reconciliation.csv. Output is research-only and explicitly records that the 308/320 published-count difference, three site omissions, five single-station cases, H/U semantics, and absence validation remain unresolved.

## 7. Next evidence gate

Do not repeat the archive download: accession 0156445 v3.3 has already been fully inventoried and contains no separate SEFCRI raw sample/species/substrate observation tables or 2014 PSU-verification table. Continue only with public source/version metadata that can clarify the published 320 count and the disposition of the named site/station records. If no public record exists, record the limits rather than inventing a reconciliation. No external email is planned.

## 8. Validation

Validation: the manual-only research workflow's push check [#49149685954](https://github.com/markeetox/LUPITA/actions/runs/49149685954) passed all **40 focused tests**. Full Python CI [#49149666058](https://github.com/markeetox/LUPITA/actions/runs/49149666058) passed **573 tests, 0 failures, 115 warnings**. The push check intentionally skipped NOAA acquisition and denominator artifact generation; manually dispatch the workflow to produce the live denominator JSON/CSV using verified source artifact run ID 49140610865.

