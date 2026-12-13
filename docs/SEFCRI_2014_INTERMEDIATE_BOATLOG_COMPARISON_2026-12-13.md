## 2026-12-13 | Live NOAA archive fallback verified

Manual workflow [#49140610865](https://github.com/markeetox/LUPITA/actions/runs/49140610865) completed successfully and, importantly, this time the acquisition manifest reported `acquisition_complete=true`. The direct NOAA intermediate-boatlog CSV request returned HTTP 503 Service Unavailable; the self-contained archive fallback then recovered the exact expected member from accession 0156445 v3.3. Manifest status: `recovered_from_archive`; extracted CSV size: 94,684 bytes; SHA-256: `ecb295fab37e74a2bf1eb05977782a3fce212873d32614963638bc9714ba9dce`, matching the previously inspected intermediate corrected CSV. The archive download was 19,174,705 bytes. The final corrected boatlog was reused from the previously verified source snapshot (104,188 bytes; SHA-256 `6f00c878b6ff606830a776fd8ff89a81faabdb224933cd73bf8df8ed19c63563`).

The research audit then completed: 287,786 source rows; 1,062 Yellowtail rows (509 positive, 553 explicit-zero); 605 SSUs; 339 literal PSUs; 34 paired H/U numeric stems. All 605 candidate SSU keys matched the provisional site/station/date join, with 604 exact coordinate matches and a maximum coordinate difference of 0.000003 degrees. H/U suffix meanings remain unestablished; no PSU normalization, absence validation, production eligibility, or Data-branch export was performed. The paired station-attribute audit again found 29 H=2/U=1 pairs and five H=1/U=2 pairs, with 68 candidate boatlog matches. Artifact: [16686909052](https://github.com/markeetox/LUPITA/actions/runs/49140610865/artifacts/16686909052).

This run verifies the live archive fallback path. It is a Yellowtail research audit, not the frontend browser smoke test; frontend desktop/mobile validation remains pending.

# NOAA SEFCRI 2014 intermediate vs final boatlog comparison

**Review date:** 2026-12-13  
**Accession:** NOAA NCEI 0156445, version 3.3  
**Purpose:** Recover and compare the intermediate corrected boatlog that timed out during the latest manual audit.  
**Status:** research-only source comparison; no production or model changes.

## 1. Source recovery and provenance

The intermediate boatlog was recovered from the already downloaded 2014 archive-inventory artifact, rather than by retrying the slow individual-file endpoint:

- Archive inventory workflow: [#49126022719](https://github.com/markeetox/LUPITA/actions/runs/49126022719)
- Artifact: [16681695612](https://github.com/markeetox/LUPITA/actions/runs/49126022719/artifacts/16681695612)
- Intermediate CSV: `SEFCRI_boat_logs-boatlog_corrected.csv`
- Final 100 m CSV: `SEFCRI_Boatlog_100m_2014-boatlog_sefcri2014_100m_correct.csv`
- Intermediate workbook: `SEFCRI_boat_logs.xlsx`
- Final 100 m workbook: `SEFCRI_Boatlog_100m_2014.xlsx`

SHA-256:
- Intermediate corrected CSV: `ecb295fab37e74a2bf1eb05977782a3fce212873d32614963638bc9714ba9dce`
- Final corrected 100 m CSV: `6f00c878b6ff606830a776fd8ff89a81faabdb224933cd73bf8df8ed19c63563`
- Intermediate workbook: `03f56419c05714ff8f586ba1a762106095f43d9700e6b2d51185e5cf9257f356`
- Final 100 m workbook: `0ff3c72e03d486db638d3d22b81a3d13ed4f218d2ff3231bd1179802e1285253`

This is recovery from a previously acquired NOAA archive artifact, not a fresh NOAA source acquisition.

## 2. Record identity and coverage

Both corrected CSVs contain **1,213 rows**, with **1,213 unique `fieldid` values each**. The field-ID sets match exactly: **1,213/1,213 shared**, with no IDs present only in either file and no duplicate field IDs.

The intermediate workbook's `boatlog_corrected` sheet contains 1,213 data rows. The final 100 m workbook's `boatlog_sefcri2014_100m_correct` sheet also contains 1,213 data rows.

All 1,213 calendar dates agree after parsing the intermediate `date` field and comparing it with the final file's `YEAR`, `MONTH`, and `DAY` fields.

All 1,213 `DIVER_NR` values are numerically equal. The final file formats these identifiers as four-character, zero-padded strings; this is a representation difference, not a different diver-number assignment.

## 3. Schema and processing-stage differences

The intermediate corrected CSV has 12 columns:
- `fieldid`, `date`, `month`, `day`, `year`, `time`
- `DIVER_NR`, `DIVER_NAME`
- `lat`, `lon`, `LOG_COMMENTS`, `groundtruth`

The final corrected 100 m CSV has 19 columns. In addition to shared fields, it supplies explicit `siteid`, `STATION_NR`, and `REPLICATE_CD`, time components `logbegh` / `logbegm`, and mapped station attributes `MAPGRID_NR`, `MAP_HABITAT_CD`, `MAP_DEPTH`, `SUBREGION_NR`, and `RUGOSITY_CD`. It does not include the intermediate `DIVER_NAME` field.

The intermediate file therefore cannot independently supply the explicit site/station/replicate columns used by the candidate crosswalk. The final 100 m file remains the appropriate source for that diagnostic.

## 4. Value differences

### Coordinates

Comparing coordinates as numeric values, not raw string formatting:
- **22 replicate rows** have a different latitude.
- **4 replicate rows** have a different longitude.
- These represent **13 site/station keys** with at least one numeric coordinate change.
- The changes include small adjustments and several large latitude differences. Examples include site 3092 station 2 changing from latitude 72.11500 in the intermediate file to 27.11500 in the final file, and site 3063 station 1 changing from 38.82783 to 27.16068.

The final file's coordinate values differ materially from the intermediate version for these records. The inspected files do not document the reason for each change, so this report does not infer whether a given difference was a typo correction, georeferencing correction, or another processing operation. Use the final corrected 100 m source for the existing crosswalk, while preserving the intermediate values as provenance.

### Comments

Four replicate rows (`35621A`, `35621B`, `35622A`, `35622B`) have shortened `LOG_COMMENTS` in the final file. The intermediate value is 90 characters and the final value is 63 characters, ending mid-word after “affected b”. This appears to be truncation; do not treat the final shortened text as a distinct field interpretation.

### Ground-truth flag

The `groundtruth` values agree across all shared records.

## 5. Interpretation

The comparison establishes that the intermediate and final corrected boatlogs share the same 1,213 record identifiers and calendar dates, but are not value-identical. The final 100 m version adds explicit station/replicate identity and mapped habitat/depth/rugosity fields, and it contains materially different coordinates for 13 site/station keys.

This supports keeping the two files distinct by processing stage. Do not substitute the intermediate file for the final corrected 100 m boatlog in the candidate PSU/site crosswalk. Do not overwrite final coordinates with intermediate values or infer the undocumented reason for each correction.

This comparison does **not** establish H/U suffix semantics, validate the provisional numeric-stem-to-`siteid` mapping as an authoritative NOAA crosswalk, resolve the three boatlog-only site IDs or nine unmatched keys, or validate zero-only SSUs as biological absences.

## 6. Guardrails and next step

- Preserve both source files and their hashes as separate processing-stage records.
- Use the final corrected 100 m boatlog for the existing exploratory candidate join.
- Keep the intermediate boatlog as a provenance/reference source, not a substitute.
- Do not normalize or merge literal H/U PSU identifiers.
- Do not alter species profiles, scoring, model inputs, production data, or the `data` branch.

The latest audit's intermediate-file timeout is now addressed in code. The crosswalk acquisition script attempts the individual CSV, then falls back to the versioned 0156445 v3.3 archive using the existing bounded archive downloader. It selects exactly one expected SEFCRI member, enforces a 10 MiB member limit, verifies the extracted byte count, records both archive and member hashes, and removes the temporary TAR. The acquisition manifest records this as `recovered_from_archive`, distinct from a direct download. Regression coverage was added. Manual audit [#49137940479](https://github.com/markeetox/LUPITA/actions/runs/49137940479) exposed a fallback import failure (`ModuleNotFoundError: No module named 'scripts'`), so acquisition remained incomplete and cached sources were used. The fallback was made self-contained, with a synthetic TAR extraction test; focused audit workflow [#49140093305](https://github.com/markeetox/LUPITA/actions/runs/49140093305) passed **38 tests**. Full Python CI [#49140093293](https://github.com/markeetox/LUPITA/actions/runs/49140093293) passed **571 tests, 0 failures, 115 warnings**. A new manual run is required to verify live archive recovery.
