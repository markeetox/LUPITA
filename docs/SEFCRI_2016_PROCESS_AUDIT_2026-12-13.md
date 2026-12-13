# NOAA SEFCRI 2016 process archive audit

**Review date:** 2026-12-13  
**Source:** NOAA NCEI accession 0169400, version 2.2  
**Survey:** SEFCRI, 2016  
**Status:** research-only process/schema comparison; not a 2014 crosswalk authority

## 1. Acquisition and artifact

Manual workflow [#49129316822](https://github.com/markeetox/LUPITA/actions/runs/49129316822) completed successfully. Focused tests passed 7/7, the versioned archive download and extraction completed, and artifact [16682202647](https://github.com/markeetox/LUPITA/actions/runs/49129316822/artifacts/16682202647) was uploaded.

- Archive URL: `https://www.ncei.noaa.gov/archive/archive-management-system/OAS/bin/prd/jquery/download/169400.2.2.tar.gz`
- Downloaded archive: 25,921,450 bytes
- Archive SHA-256: `d595444a2ca30c1bd36f7ee9bd35fec9849aa5823d5004899e24c59a2bb06172`
- Archive members inventoried: 125
- Relevant members: 32
- Files extracted: 28
- Extracted bytes: 37,052,971
- Artifact ZIP: 12,158,099 bytes

The extracted archive contains the actual corrected SEFCRI 2016 sample, species, substrate, boatlog, three PSU-verification stages, analysis-ready CSV, dictionaries, and NOAA metadata. DRTO and Florida Keys files are separate regional datasets and were not used in this SEFCRI analysis.

## 2. Table cardinality and sample linkage

The 2016 SEFCRI raw CSVs contain:

| File | Rows | Relevant key finding |
|---|---:|---|
| Corrected boatlog | 1,140 | 1,140 unique six-character `fieldid` values |
| Corrected sample | 1,140 | 1,140 unique `MASTER_SAMPLE_CD` and 1,140 unique `fieldid` |
| Corrected substrate | 1,140 | 1,140 unique `MASTER_SAMPLE_CD`; exact key-set match to sample |
| Corrected species | 22,425 | 1,140 distinct `MASTER_SAMPLE_CD` values, all found in sample |

The sample and boatlog `fieldid` sets match exactly. Every sample key is unique; every substrate key is unique and the sample/substrate key sets are identical. All species-table sample keys belong to the sample table, and every sample has at least one species-table row. The species table is one-to-many at the sample level; it is not a one-row-per-sample table.

The boatlog has 285 distinct `siteid` values, two stations per site, and A/B replicate rows for each station: 285 × 2 × 2 = 1,140. Every boatlog `fieldid` is six characters and matches the component structure `siteid` + `STATION_NR` + `REPLICATE_CD`.

This directly demonstrates the 2016 table relationships and field construction. It does not prove that the missing 2014 raw tables had identical row-level contents or processing.

## 3. Three-stage PSU verification/import chain

The workbook `verify_4_psu_sefcri2016.xlsx` contains three sheets, also distributed as CSVs:

1. `verify_4_psu` (initial verification)
2. `verify_4_psu_corrected`
3. `verify_psu_import`

All three have 1,140 rows. The first two verification tables use a five-character `fieldid` made from site and station, without replicate. Each such key occurs twice, once for replicate A and once for B. The import table instead has 1,140 unique six-character `fieldid` values matching the boatlog/sample field IDs.

The initial verification table has `mod=U` for all 1,140 rows. In the corrected verification table, 38 rows change from U to H; those 38 rows are exactly two replicate rows for each of 19 site IDs. All 38 H rows are station 2. Each of those 19 sites also has U records. The other 266 sites have only U in the import table.

The import table has:
- 285 unique `siteid` values
- 304 distinct `PRIMARY_SAMPLE_UNIT` values
- 266 sites represented by U only
- 19 sites represented by both U and H
- 19 H-coded PSUs, each with two replicate rows, all at station 2

The import table explicitly constructs `PRIMARY_SAMPLE_UNIT` as the site number plus the `mod` value (examples: `3001U`, `3019H`). This is the strongest process finding in the 2016 package: the H/U suffix is assigned through a correction/verification stage and carried into the PSU import table. The archive metadata and inspected boatlog dictionary do not define what the letters H and U stand for. Do not expand the letters or infer their ecological meaning.

The corrected verification file also changes `RUGOSITY_CD` in 204 rows relative to the initial verification file. This is another observable correction, but the archive does not explain the rationale for each individual edit.

## 4. What this says about the 2014 candidate join

The 2016 process provides a plausible structural analogue for the 2014 data:
- site-level `mod` values are used to construct PSU identifiers;
- station and replicate are separate dimensions;
- verification and correction records precede the PSU import representation;
- the verification-stage `fieldid` may omit replicate, while the imported/sample/boatlog `fieldid` includes it.

It does **not** authorize copying 2016 H/U assignments into 2014. In the 2014 candidate comparison, 34 numeric stems have both H and U literal PSU identifiers; 29 pairs have H at station 2 and U at station 1, while five have the reverse. The 2016 pattern (H at station 2 in all 19 H-coded sites) therefore does not resolve the five 2014 reverse-pattern cases, nor does it establish that the two years used the same correction decisions.

The 2014 candidate join remains exploratory. Keep the 2014 suffixes literal, preserve the separate PSU identifiers, and do not normalize, merge, or relabel them.

### 4.1 Exact 2014 reverse-pattern sites

Reopened the original 2014 Yellowtail/crosswalk artifact [16418584015](https://github.com/markeetox/LUPITA/actions/runs/48575334204/artifacts/16418584015) and resolved the five reverse-pattern numeric stems:

| 2014 site ID | Date | H station | U station | Boatlog habitat at H / U | Boatlog comment |
|---|---|---:|---:|---|---|
| `3048` | 2014-08-07 | 1 | 2 | RGSH / RGSH | blank |
| `3052` | 2014-06-10 | 1 | 2 | CPSH / RGSH | blank |
| `3115` | 2014-05-07 | 1 | 2 | LIRI / LIRI | “Patranella and Knowles training divers” on both stations |
| `3266` | 2014-06-12 | 1 | 2 | APRD / APRD | blank |
| `3277` | 2014-07-11 | 1 | 2 | RGDP / RGDP | “High Current, Low Vis.” on both stations |

All five have both A/B boatlog replicate rows for each station and match the analysis-ready site/station/date keys. These are not missing joins. Four have the same mapped habitat at both stations; site 3052 has CPSH at station 1 and RGSH at station 2. The comments at 3115 and 3277 are recorded context, not explanations for the PSU suffix assignment.

The 2016 comparison still does not explain these five 2014 cases. Preserve them as five explicit exceptions; do not swap H/U, infer meanings from habitat, or rewrite PSU identifiers.


## 5. Raw species records versus analysis-ready zeros

The 2016 corrected raw species table has 22,425 rows and no rows with `NUMBER_OF_INDIVIDUALS=0`. The 2016 analysis-ready CSV has 190,423 rows, including 138,608 rows where `NUM=0`. These are different data layers. The raw species table records observed species rows; the analysis-ready table contains zero-valued species records as well.

This observation is relevant to how a zero can appear in an analysis-ready product without a matching zero-count row in the raw species table. It does not establish that every zero in 2014 is a verified biological absence, nor does it replace the 2014 sample denominator/processing reconciliation.

## 6. NOAA's 2016 quality-control description

The 2016 InPort XML describes four quality-control stages:

1. Ongoing observer training, including initial detailed training and annual refreshers.
2. Divers trade datasheets immediately after returning to the boat to check accuracy and completeness.
3. Divers and independent reviewers compare datasheets with database entries.
4. Statistical analyses are performed as the final check before distribution.

The same metadata describes the package as containing an analysis-ready dataset, a boatlog/station dataset, and raw QA/QC'd sample data. It also states that datasets and protocols are year-specific. These are NOAA's documented 2016 procedures; do not assume the same exact steps or thresholds applied in 2014.

## 7. Conclusions and evidence limits

**Established for 2016**
- Raw sample, species, substrate, boatlog, and verification files are present and internally joinable using their documented keys.
- The sample and boatlog share exact six-character `fieldid` coverage.
- The verification chain has an initial, corrected, and import representation.
- `mod` values are transformed into PSU suffixes in the import table.
- In this 2016 dataset, 19 sites have H-coded station-2 PSUs and U-coded PSUs; 266 sites have U only.
- Raw species observation rows contain no zero individual counts, while the analysis-ready dataset contains many `NUM=0` rows.
- NOAA documents a four-stage quality-control process for the 2016 survey.

**Not established**
- The literal meanings of H and U.
- That 2014 used the same verification files, corrections, or rules.
- The reason for the five 2014 H/U reverse-pattern pairs.
- The disposition of 2014 boatlog-only site IDs 3291, 3313, and 3900.
- That any 2014 analysis-ready zero-only SSU can be promoted to a validated absence label based on the 2016 comparison.

## 8. Next research step

The five reverse cases have now been isolated as site IDs 3048, 3052, 3115, 3266, and 3277 (details in §4.1). Next, test whether the 2014 candidate matches can be expressed as a site/station/replicate crosswalk without merging PSU labels, and continue searching public 2014 source/version records for the missing verification layer. Continue searching public 2014 source/version records for the missing verification layer. Keep all outputs research-only.

No 2014 source rows, analysis-ready CSVs, species profiles, model, scoring, thresholds, production behavior, or `data` branch exports were changed.
