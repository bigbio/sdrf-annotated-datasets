# PXD020046: blocked (no sample map for the 41 drug-treatment runs)

Cystinosis proximal tubule cells (ciPTEC), label free, 65 RAW files. No SDRF was built.

## The 24 whole-proteome runs are mapped

Deposited `PTEC_wholeproteome_MaxQuant_txt` and the run names give 4 lines x 3 replicates (A, B, C) x 2
injections (`_1`, `_2`): `20180216/19/22_..._SA_PTEC_<line>_<replicate>_<injection>.raw`.

| code | line | basis |
|---|---|---|
| `14p4` | ciPTEC14.4, CTNS wild type (CVCL_W184 is the parent ciPTEC entry) | paper methods, supplement |
| `46p2` | ciPTEC46.2, cystinosis patient | paper supplement |
| `3` | CRISPR clone 3 of 14.4, CTNS-/- | paper (lines 3, 7, 35; "CTNS-/- (3)" blot) |
| `17` | CRISPR clone 17 of 14.4, genotype not stated | only in the metabolomics sheet (EMMM-13-e13067-s007.xlsx), where its cystine level is close to wild type |

Settings for these runs: MaxQuant 1.6.0.16, Trypsin/P (with Lys-C in the protocol), carbamidomethyl C fixed,
oxidation M and protein N-term acetyl variable, MS/MS 20 ppm, HCD NCE 27, Q Exactive HF-X.

## What is missing

The 41 runs `..._PTEC_Exp6_<11..43>_<A|B|C>[_2].raw` (July 2018). Nothing states what the two-digit code or the
letter mean: which cell line, which treatment (untreated, cysteamine, bicalutamide, combination) and which
replicate. Assigning them would be a guess from the numbering.

## What was tried

- PRIDE record and file list: no design file.
- `PTEC_drugtreatment_MaxQuant_txt.7z`: its `summary.txt` covers a different experiment (`Exp7_rr`, January 2019,
  experiments `3_*`, `14_*`, `ATP3_*`, `ATP14_*`) whose raw files are not deposited. It has no `Exp6` run.
- `PTEC_wholeproteome_MaxQuant_txt.7z`: February 2018 runs only.
- Article (PMC8261496) and its supplementary spreadsheets and PDFs: no run or code table for the proteomics.
- Raw headers of two Exp6 runs: file path, vial position and method only, no sample annotation.

## What would unblock it

A table from the authors giving line, treatment and replicate for each `Exp6` code and letter, or the MaxQuant
output of the Exp6 search with named groups. A submitter should also check whether the deposited drug-treatment
search archive is the intended one.
