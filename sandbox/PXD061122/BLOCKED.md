# PXD061122 BLOCKED

Reason: no-sample-map. 29 of the 156 plate-well runs have no documented sample identity, and the 19 patient samples the paper says were run in duplicate are not identified, so the sample-file mapping and replicate structure cannot be established for the whole deposit.

Unblock: submitter provides the plate layout (well to participant, ICU day or pooled control) for all 172 raw files, including the duplicated wells and the composition of the pooled_reference runs.

## What was checked
- PRIDE record and file list: 172 raw files (156 named Plate1_A1 to Plate2_F12, 16 named pooled_reference), one .sne (14.5 GB, not downloaded), one search-results zip.
- Spectronaut setup file: 171 runs searched (Plate1_pooled_reference.raw absent), condition "Not Defined" for runs, no sample names.
- Paper full text (doi 10.1038/s41467-026-75748-5): 19 patient samples duplicated across plates, four pooled digests, 151 unique samples; no well layout.
- Supplementary files via Europe PMC: read MOESM3 (per-sample quantities), MOESM9 source data (cohort table with age and sex), MOESM8 (peer review). MOESM5 and MOESM6 are protein/pathway results. MOESM1 came back empty and MOESM2, 4 and 7 were missing from the partial downloads; retries returned server errors. The publisher host returned 503 and PMC served a CAPTCHA, which was not bypassed. A plate layout in the unread files cannot be excluded.

## Partial result (reusable)
run_to_sample.partial.tsv maps 127 runs to participant, cohort, ICU day, age and sex. Each mapped run agrees with its supplement row on every compared protein quantity (410 to 676 proteins per run).

## Technical settings for a later annotation
Orbitrap Fusion Lumos; DIA, NCE 33, 13.7 m/z windows over 361-1033 m/z, MS1 350-1100 m/z; Lys-C and trypsin digestion (searched as Trypsin/P, 2 missed cleavages); Carbamidomethyl (C) fixed; Oxidation (M) and Acetyl (protein N-term) variable (setup file); Spectronaut dynamic mass tolerances. The paper reports plasma; PRIDE sample attributes say serum.
