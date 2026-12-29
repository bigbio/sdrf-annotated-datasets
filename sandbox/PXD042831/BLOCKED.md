# PXD042831: blocked

Outer membrane vesicles of *Serratia ureilytica* Su_YN1, four label-free runs.

PRIDE and the paper give different sample names to the same results. The LFQ values of the deposited
`Proteins identified.txt` and of Supplementary Data 1 (PMC10449815) are identical column by column:

| Raw file / PRIDE column | Paper column | Equal LFQ values |
| --- | --- | --- |
| `ABC1.raw` / ABC1 | R1235-JS-3 | 196 |
| `WT_without_induction.raw` / WT(-) | R1235-MOCK | 105 |
| `ABC2.raw` / ABC2 | R1235-WT(-) | 851 |
| `WT_induction.raw` / WT(+) | R1235-WT(+) | 171 |

`ABC2.raw` is therefore either a mutant with serum (PRIDE) or the wild type without serum (paper), and
`WT_without_induction.raw` either the wild type without serum or a mock sample. The spectra rather fit the paper:
bovine serum proteins are strong in `WT_without_induction.raw` and weak in `ABC2.raw`.

**To unblock:** the authors confirm the sample behind each raw file and the meaning of MOCK and JS-3.
Instrument, acquisition and search settings are already settled (see `limitations` in the evidence manifest).
