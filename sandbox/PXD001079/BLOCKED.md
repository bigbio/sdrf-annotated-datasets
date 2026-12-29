Reason: contradicting-evidence. The deposited file names and the deposited search results assign different sample numbers (and so different days of lactation) to the same runs; two runs have no usable sample statement.
Unblock: Submitter states, for each of the 28 mzData files, the milk sample it holds (mother, day of lactation), says whether the file names or the X!Tandem result titles carry the correct sample number, and identifies the runs in L4.mzdata.xml and L10Rerun2.mzdata.xml.

## Evidence
Matching precursor m/z and retention time of the MS2 spectra of each deposited mzData run against the 28 deposited X!Tandem result XML files ties 27 runs to one result each, with every MS2 spectrum of the run matched. The result title and label are the only per-run sample statement. Of the 26 runs tied to an L-numbered result, the title equals the L number in the file name for 2 (L7, L20) and differs for 24 (for example L1.mzdata.xml holds result L3, preterm day 11; L12Rerun.mzdata.xml holds L28, preterm day 58). L4.mzdata.xml is tied to the result titled WRONG SAMPLE. L10Rerun2.mzdata.xml matches no result. Result L2 (GPM22200000956, preterm day 11, 511 spectra) matches no deposited run; no result is titled L11. The 27 day labels give 8, 7, 5 and 7 samples in the stages <14, 14-28, 29-41 and 42-58 days, whereas Table 1 of the paper reports 8, 6, 8 and 6 preterm samples (28). No source found states whether the file name or the result title carries the sample identifier.

All 28 runs are Agilent 6520 Q-TOF MS/MS runs (CID) with the method Peptide80ACNMSMS; the paper says only preterm milk was run in MS/MS mode.

## Run to result mapping (spectrum match)
| raw file | result file (accession) | result title | result label | MS2 spectra |
|---|---|---|---|---|
| L1.mzdata.xml | GPM22200000955 | L3 | preterm milk, day 11 | 1525 |
| L2.mzdata.xml | GPM22200000957 | L10 | preterm milk, day 23 | 1379 |
| L3.mzdata.xml | GPM22200000958 | L1 | preterm milk, day 2 | 1325 |
| L4.mzdata.xml | GPM22200000959 | WRONG SAMPLE | Wrong Sample | 1406 |
| L5.mzdata.xml | GPM22200000960 | L9 | preterm milk, day 17 | 1334 |
| L6.mzdata.xml | GPM22200000961 | L8 | preterm milk, day 10 | 1413 |
| L7.mzdata.xml | GPM22200000962 | L7 | preterm milk, day 12 | 1406 |
| L8.mzdata.xml | GPM22200000963 | L6 | preterm milk, day 11 | 1322 |
| L9.mzdata.xml | GPM22200000964 | L5 | preterm milk, day 8 | 1391 |
| L10Rerun2.mzdata.xml | none | - | - | 291 |
| L11Rerun2.mzdata.xml | GPM22200000936 | L12 | preterm milk, day 17 | 249 |
| L12Rerun.mzdata.xml | GPM22200000937 | L28 | preterm milk, day 58 | 396 |
| L13Rerun.mzdata.xml | GPM22200000938 | L27 | preterm milk, day 45 | 250 |
| L14Rerun.mzdata.xml | GPM22200000939 | L26 | preterm milk, day 45 | 252 |
| L15Rerun.mzdata.xml | GPM22200000940 | L25 | preterm milk, day 44 | 460 |
| L16Rerun.mzdata.xml | GPM22200000941 | L24 | preterm milk, day 47 | 405 |
| L17Rerun.mzdata.xml | GPM22200000942 | L23 | preterm milk, day 45 | 365 |
| L18Rerun.mzdata.xml | GPM22200000943 | L22 | preterm milk, day 42 | 463 |
| L19Rerun.mzdata.xml | GPM22200000944 | L21 | preterm milk, day 30 | 389 |
| L20Rerun.mzdata.xml | GPM22200000945 | L20 | preterm milk, day 31 | 124 |
| L21Rerun.mzdata.xml | GPM22200000946 | L19 | preterm milk, day 31 | 199 |
| L22Rerun.mzdata.xml | GPM22200000947 | L18 | preterm milk, day 31 | 326 |
| L23Rerun.mzdata.xml | GPM22200000948 | L17 | preterm milk, day 31 | 182 |
| L24Rerun.mzdata.xml | GPM22200000949 | L16 | preterm milk, day 26 | 203 |
| L25Rerun.mzdata.xml | GPM22200000950 | L15 | preterm milk, day 28 | 211 |
| L26Rerun.mzdata.xml | GPM22200000951 | L14 | preterm milk, day 19 | 307 |
| L27Rerun.mzdata.xml | GPM22200000952 | L13 | preterm milk, day 18 | 110 |
| L28Rerun.mzdata.xml | GPM22200000953 | L4 | preterm milk, day 5 | 269 |

## Checked
- PRIDE record, file list, the 28 result XML files, headers of all 28 mzData files, four mzTab/MGF pairs (no raw file reference).
- Paper full text (PMC4336528). Its supplement (Supplemental Tables 1 and 2: collection dates and subject data per mother) was not read: PMC served a browser challenge (not bypassed) and Europe PMC reports the article is not open access. The supplement was not sought elsewhere.
- Local copy of the community datasets: no SDRF for PXD001079 and none naming these run files. The online curated lookup failed (GitHub truncated the listing); the changed files of all 169 open pull requests were checked on 2026-12-29 and only this pull request touches PXD001079.
