# PXD055937 — BLOCKED (provisional): sample-to-condition map not yet found

**Dataset:** USP7 protects TFEB from proteasome-mediated degradation (Keshri et al., Cell Rep 2024;43:114872, PMID 39412987, doi 10.1016/j.celrep.2024.114872; not in PMC).
**Design per paper:** GFP-Trap affinity purification from HeLa cells transfected with TFEB-EGFP or EGFP, under amino-acid starvation (nuclear TFEB) or re-feeding (cytosolic TFEB): a 2×2 design.
**Deposit:** 16 raw files `DCR_SK_{1..4}_{1..4}_071218_run1.raw`. The Scaffold file `sk975_291118.sf3` groups them into biosamples SK_1..SK_4, with 4 gel chunks per sample, so `_n` is the gel slice.

**Why blocked:** which of SK_1..SK_4 is TFEB-EGFP or EGFP, and starved or re-fed, is not stated in any source read so far. That assignment is the experimental factor.

## Sources checked
1. PRIDE project record and file list.
2. Scaffold `.sf3` (SQLite; Experiment blob decompressed): biosample names are SK_1..SK_4 only.
3. Article HTML (cell.com): STAR Methods "GFP trap for mass spectrometry experiment" and "LC-MS/MS", plus the Figure 1 legend. They give the design but no sample codes. The Methods name an Orbitrap XL + nanoAcquity, whereas PRIDE says Q Exactive Plus + RSLC3000 (to reconcile).
4. Supplementary Document S1 (`mmc1.pdf`, Figures S1–S9 and Tables S1–S5): could not be read here. The publisher serves it only as a download, and in-page PDF parsing was not permitted.

## What would unblock it
Read Table S1 in `mmc1.pdf` (https://www.cell.com/cms/10.1016/j.celrep.2024.114872/attachment/e8e5811e-8f9a-4066-8602-2750e5b02175/mmc1.pdf) once a local copy exists. Alternatively, cross-check TFEB bait spectra per SK biosample in the `.sf3`; that identifies the bait arm but not starvation vs re-feeding.
