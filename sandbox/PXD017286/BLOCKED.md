# PXD017286 - BLOCKED

Reason: no source read states the treatment of most run sets, the light/heavy strain assignment of each SILAC run set, or which repeated sets are biological replicates (metadata-missing, no-channel-map, replicates-unknown).

Unblock: a run-set table from the submitters (strain per SILAC channel, drug/dose/time, biological replicate), or the paper's Table EV1 and Datasets EV1-EV2 if they contain it.

Study: budding yeast SILAC phosphoproteomics (Sanford et al. 2021, EMBO J, doi:10.15252/embj.2020104566). 176 mzXML runs, each with a pep.xml.

## Run sets
- A: 190814/17/19 Rad9_WT_SILACfwd - 27 runs
- B: 190820 Mec1xRad9_FWD (incl. 13 timestamped re-acquisitions) - 28 runs
- C: 190823 Mec1xRad9_REV - 13 runs
- D: 082819 150rad9ddc1del v 150Rad9del - 13 runs
- E: 082819 150v150Rad9del - 13 runs
- F: 082919 ...ddc1del..._1pct - 1 runs
- G: 082919 150v150rad9del_B - 15 runs
- H: 091119 rad9 vs rad9dna2 - 13 runs
- I: 092719 Rad9del vs Rad9Mec1del 0p02 - 13 runs
- J: 092719 WT vs Rad9del 0p015 - 13 runs
- K: 100819 Rad9delvsWT_NP - 13 runs
- L: 101119 ..._NP_2pct - 1 runs
- M: 101419 WTvsR9del_NP - 13 runs

## Checked
- PRIDE project record and complete file list (352 files; no design or sample sheet deposited).
- Paper text on PMC (PMC8126923): Methods, Results, figure legends, data availability. It gives MMS 0.02% 2 h and phleomycin 40 ug/ml, and says forward and reverse SILAC results were combined, without naming runs. It does not explain "150" or "NP".
- Supplementary files and preprint full text: not downloadable (see `unavailable` in the manifest).
- Start of three deposited pep.xml files (search settings) and peptide identifications of a few runs.
- Related accessions PXD017289 (IP-MS) and PXD023438 (TMT) are separate experiments from the same paper.

## Notes for a later annotator
- Instrument: Q Exactive HF (record, Methods); pep.xml says Q Exactive.
- Precursor tolerance: 10 ppm in the search output, 15 ppm in Methods.
- Semi-tryptic search; K +8.0142, R +10.0083, phospho STY variable; C carbamidomethyl fixed.
- No partial SDRF was built.
