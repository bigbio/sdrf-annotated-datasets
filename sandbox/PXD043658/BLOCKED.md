# BLOCKED: PXD043658 DIA proteome - run to sample map missing

The immunopeptidomics and phosphoproteome SDRFs of this accession are in `datasets/PXD043658/`.
The 16 DIA runs (`20211222_Exploris_Project_556_proteome_DIANN_s01.raw` to `s16.raw`) are not.

## What the deposit contains

- DIA files named `s01`-`s16` only; the DIA protein matrix and stats file carry no condition names.
- `summary.txt` names the phosphoproteome runs only. PRIDE says proteome and phospho aliquots come
  from the same digests but gives no run map.

## The draft here

`PXD043658.sdrf.tsv` has technical metadata only. Genotype, compound, dose and duration are
`not available`, biological replicate is omitted and source names are per-file placeholders.

## Unblock

An author or archive table giving genotype, treatment and replicate for each of s01-s16.
