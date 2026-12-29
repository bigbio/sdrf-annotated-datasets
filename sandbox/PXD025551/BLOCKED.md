# PXD025551 — BLOCKED

`PXD025551` is held in `sandbox/PXD025551/` because no source says which sample is in which TMT channel. The draft SDRF is not ready for `datasets/`.

## Dataset

Phosphoproteome of renal cell carcinoma and matched adjacent normal kidney. TMT 10-plex, IMAC enrichment, Orbitrap Fusion, 7 raw files. Paper: Xu et al., Oncol Rep 2021, [10.3892/or.2021.8188](https://doi.org/10.3892/or.2021.8188), PMC8453689.

## Why BLOCKED: missing TMT channel map

- The paper says that four tumour samples and the four matched adjacent samples were used for LC-MS/MS. This gives eight samples. It does not say which channel holds which sample.
- `mqpar.xml` lists the ten TMT 10-plex labels without sample names. The MaxQuant tables in `combined.zip` name the channels only "Reporter intensity 0" to "Reporter intensity 9".
- The PRIDE record, the raw file headers, Fig. 1 and the supplementary PDF have no channel list.
- Table SI of the paper gives sex, age and tumour stage of nine patients. No source says which four of them are in this experiment.

## What the draft SDRF contains

- One row for each of the ten labels in each of the seven runs (70 rows). The source names are only the label names.
- `disease`, `individual`, `age` and `sex` are `not available`. There is no factor value and no biological replicate column, because both need the channel map.
- Run-level values (instrument, fractions, search settings, scan range, collision energy) come from the raw file headers, `mqpar.xml`, `summary.txt` and the paper.
- `parse_sdrf validate-sdrf` passes on the draft. This does not make the draft complete.

## Observations from the deposited data (not statements of the authors)

These come from `proteinGroups.txt` and are not used in the SDRF.

- Eight reporter channels (index 1 to 8) have high intensity. Index 0 and index 9 have about 0.2% and 4% of it. Two of the ten labels are therefore probably unused, and their rows must be removed when the map is known.
- Index 1 to 4 have more ALDOB and FABP1, and index 5 to 8 have more SOD2 and VIM. This would fit adjacent tissue and tumour, but it does not identify the patients or the pairs.

## Other open items

- The paper describes eight phosphopeptide fractions. The deposit has seven raw files, and no source explains the missing one.
- The 18 fractions of the global proteome are not in the deposit.

## To unblock

Ask the authors for the list of TMT channel, patient and tissue.

## Files

- `sandbox/PXD025551/BLOCKED.md`: this note
- `sandbox/PXD025551/PXD025551.sdrf.tsv`: draft, not complete
