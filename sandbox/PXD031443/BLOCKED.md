# PXD031443 annotation blocked

PXD031443 (TriMV IRES polypyrimidine-tract RNA pull-down in wheat germ extract, Front Plant Sci 2022, PMID 35498652, PMC9042117, DOI 10.3389/fpls.2022.864832; the paper's Data Availability statement cites PXD031443) is a label-free study with 6 deposited RAW files and a Scaffold export (`Rakotondrafara-proteomic_data_2reps.xlsx`). Run-to-sample mapping is clear from file names plus the paper's Figure 6 bait descriptions:
- `1-739-mYXAUG_1/_2`: bait 1-739 + mYXAUG
- `1-739-mY1mY2_1/_2`: bait 1-739 + mY1 & mY2
- `739-1_1/_2`: reverse-complement negative control
- `_1/_2` = the two independent experiments (INFERRED to be biological replicates). Organism Triticum aestivum (NCBITaxon:4565, verified in OLS).

Blocked because required technical columns have no stated value and the template forbids `not available`:
- **Instrument:** PRIDE says "Agilent instrument model" (implausible for `.raw`, so a dropdown error). The paper and PRIDE protocol only say "Mass Spectrometry Core Facility at UW-Madison, nano LC-MS/MS". RAW headers could not be read (no shell network; the PRIDE FTP page timed out in the cloud browser).
- **Cleavage agent and acquisition method:** neither is stated in the PRIDE protocols or the paper Methods; no deposited search parameters (only an xlsx Scaffold export, not readable here). Trypsin/DDA would be a guess.
- With `not available` in these columns `parse_sdrf --template ms-proteomics` gives 3 ERRORs (instrument, cleavage agent details, acquisition method); `plants` passes. I did not guess values to force a pass.
- Modifications and tolerances: not stated (PRIDE: "No PTMs are included in the dataset").
- PRIDE `experimentTypes` = Top-down proteomics and organism part = cell culture / plant cell are also doubtful (cell-free wheat germ extract); not used.

**Evidence checked:** ProteomeCentral PROXI record, PRIDE v3 project record, Europe PMC search, PMC9042117 (via WebFetch summary; Methods give no instrument/enzyme/search settings; supplementary not read), OLS NCBITaxon.

**To unblock:** read the first ~256 KB of one `.raw` (instrument model, acquisition) and the Scaffold xlsx / PMC supplementary (enzyme, modifications), or ask the UW-Madison MS core. With those, an annotated 6-row ms-proteomics + plants SDRF is straightforward (draft columns validated against `plants`).
