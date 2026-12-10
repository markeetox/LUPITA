# NOAA Yellowtail SEFCRI 2014 audit rerun and PSU reconciliation checkpoint

Date: 2026-12-10  
Repository: `markeetox/LUPITA`  
Branch: `main`  
Workflow: [#48441610351](https://github.com/markeetox/LUPITA/actions/runs/48441610351)  
Commit audited: `8e99507c4f573f11becf89f41fbe587023a83137`

## 1. Workflow result

The manual research-only workflow completed successfully. All job steps passed, including the focused tests, NOAA source acquisition, audit, and artifact upload. Focused tests: **11 passed**.

Artifact: `yellowtail-sefcri-2014-audit`  
Artifact ID: `16352107440`  
Artifact size: 1,969,923 bytes  
Artifact SHA-256: `ad79498037d245ca99f1277d9c06ac5fd557bc0bfa78a2d597cdd1a17396a4d6`

The ZIP contains six files: the NOAA species dictionary, source-download manifest, full NOAA CSV, audit JSON, extracted Yellowtail rows, and SSU status CSV. The ZIP hash matches the digest reported by GitHub Actions.

Source CSV SHA-256: `5eac7f2c9fd736b67cdd6946b4b26e95545a0dfc856cea91864f44e254256fb2`  
Species dictionary SHA-256: `b3fce94c142c1c907e5dde41b1e86e2ba9cdb56ab0f4d672457ac0021010c037`

The downloaded source hashes match the previous successful audit. This rerun validates the revised metric schema and interpretation fields against the same NOAA source snapshot.

## 2. Reproduced audit counts

| Measure | Result |
|---|---:|
| Source rows | 287,786 |
| Region / year | SEFCRI / 2014 |
| Yellowtail rows | 1,062 |
| Positive NUM rows | 509 |
| NUM=0 rows | 553 |
| Missing/unknown target NUM rows | 0 |
| Exact duplicate source rows | 0 |
| Distinct SSU keys | 605 |
| Distinct PSU identifier strings | 339 |
| SSUs with positive Yellowtail records | 156 |
| Zero-only SSUs | 449 |
| Positive SSUs also containing zero rows | 92 |
| Zero rows inside positive SSUs | 93 |
| Sum of NUM values | 481.0 |

The extracted Yellowtail rows and SSU status file were independently recounted from the artifact and agree with the JSON summary. The 481.0 sum is not a raw fish total or population estimate because NOAA's analysis-ready process averages replicate samples at SSU.

The 553 zero rows are not 553 independent negative samples. Ninety-two SSUs contain both positive and zero rows. The 449 zero-only SSUs remain candidate surveyed non-detections, not validated absence labels. NOAA's parent RVC lineage says analysis-ready files average replicates at the SSU and add zeros for calculations. Missing rows remain unknown.

## 3. Additional PSU identifier diagnostics

The 605-row SSU status file contains 339 distinct literal `PRIMARY_SAMPLE_UNIT` strings. The identifiers are not all numeric strings, despite the InPort field description calling the field numeric:

- 304 identifiers end in `U`.
- 35 identifiers end in `H`.
- Removing the final character yields 305 distinct numeric stems.
- 34 numeric stems occur in both an `H` and a `U` form.
- One `H`-suffixed stem has no matching `U` identifier.

These are string-pattern diagnostics only. No authoritative source located so far explains the `H`/`U` suffixes. Do not strip the suffixes, merge identifiers, or treat the 305 numeric stems as the official PSU count without a source definition. The fact that 305 is closer to 308 is not evidence that it is the correct denominator.

NOAA InPort defines `STATION_NR` as the SSU within a PSU, and latitude/longitude/depth as SSU-level attributes. It describes `NUM` as the number of individuals of a given species and length observed in an SSU: https://www.fisheries.noaa.gov/inport/item/66420

## 4. Why the published site counts are not yet reconciled

Three different counts now need to be kept distinct:

1. **339 literal PSU identifiers** in the downloaded `sefcri2014_dat2.csv`.
2. **320 SEFCRI sites** in the NOAA NCEI accession 0156445 abstract, which describes the 2014 NCRMP Florida Reef Tract mission: https://www.fisheries.noaa.gov/inport/item/35417
3. **308 sampled PSUs in 2014** in the SEFCRI 2012–2016 partner-agency baseline report. Its annual table gives 308 for 2014, and its methods describe the PSU/SSU design: https://floridadep.gov/sites/default/files/SEFCRI_FIA_5_Year_Summary_%20Report-FINAL_1.pdf

The 308 figure belongs to the five-year SEFCRI partner-agency baseline report. The 320 figure belongs to the broader NOAA 2014 NCRMP accession summary. They are not automatically interchangeable counts. The CSV's 339 literal identifiers exceed both figures. The available metadata does not yet explain whether this comes from scope, source-version, site inclusion, identifier encoding, or another documented distinction.

The NOAA accession also catalogs a separate sampling-points file, described as one longitude/latitude point per line: https://www.fisheries.noaa.gov/inport/item/66421. Its relationship to the 320-site abstract and to the 339 CSV identifiers has not yet been validated.

## 5. Current decision

- Keep the Yellowtail audit research-only.
- Do not use the 605 SSUs as a validated detection/non-detection denominator yet.
- Do not convert the 449 zero-only SSUs into approved absence labels.
- Do not strip or merge `H`/`U` PSU identifiers.
- Do not create fish-location geometry or compare these reef observations to inshore flats, beaches, or recreational catch.
- No species profiles, factors, weights, gates, scoring, predictions, source configuration, API behavior, or `data` branch exports changed.

## 6. Next research steps

1. Inspect the NOAA 2014 sampling-points file and the accession's journal/boat-log/source tables, if accessible, to determine how the 320-site mission count maps to the analysis-ready PSU identifiers.
2. Locate the source dictionary or documentation that defines the `H` and `U` suffixes. Do not infer their meaning from the letters.
3. Reconcile site counts at the same level of scope: NOAA NCRMP accession versus the SEFCRI partner-agency baseline report. Document the differences rather than forcing a single count.
4. Verify survey completion and the zero-fill denominator at SSU/species/length level before approving zero-only SSUs as surveyed non-detections.
5. Only after those gates, prepare the research-only Yellowtail evidence note. Keep it separate from Bonefish, Permit, Snook, and Tarpon evidence streams.

**Interpretation status:** extraction reproducible; PSU/site denominator unresolved; zero-only SSU validation unresolved; production eligibility false.
