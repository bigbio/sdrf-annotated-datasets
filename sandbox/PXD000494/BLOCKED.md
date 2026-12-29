# PXD000494 — BLOCKED: run-to-condition map not recoverable

**Dataset:** *Lactococcus lactis* protein turnover (PRIDE has no linked publication; see source 3; submitted 2013 by the Competence Center for Food and Fermentation Technologies, Estonia).
**Design per record:** triplicate chemostats of *L. lactis* IL1403 at two growth rates (0.1 and 0.5 h⁻¹), switched to heavy Lys (13C6 15N2) medium, and sampled at 0, 0.5, 1.5, 5 and 10 h. That is up to 2 × 3 × 5 = 30 samples.
**Deposit:** 18 raw files from two acquisition series:
- `120803_*_TT_SER_G240_T280_P{0..4}_F99/F87_{1,2}` (9 files)
- `120901/120902_*_LA_SER_G240_T290_P{0..4}_F87_{1,2}` (9 files)

**Why blocked:** the compared variables (growth rate, labelling time, chemostat replicate) can't be assigned per run without guessing:
- Nothing states what `TT` vs `LA`, `T280` vs `T290`, `F87` vs `F99` or `P0..P4` encode. P0–P4 *may* be the five time points and TT/LA the two growth rates, but this is undocumented.
- The 18 runs don't match the 30 described samples, and `_1/_2` could be technical or biological replicates.
- The MaxQuant search used multiplicity 2 with heavy label `Arg10`, while the description says heavy Lys (13C6 15N2). So the label channel definition also conflicts with the record.
- MaxQuant `summary.txt` lists `120901_28_..._P1_F87_2`, which is not among the PRIDE files.

## Sources checked
1. PRIDE project record (description only; sample/data protocols "Not available") and file list.
2. Deposited MaxQuant `txt.zip`: `parameters.txt` and `summary.txt` (copied to `annotations/evidence/PXD000494/`). The experiment names repeat the file codes (`P0_F87_1`, ...) without explaining them.
3. Publication found by search (not linked in PRIDE): Lahtvee PJ, Seiman A, Arike L, Adamberg K, Vilu R. "Protein turnover forms one of the highest maintenance costs in Lactococcus lactis", Microbiology 2014 (PMID 24739216, doi 10.1099/mic.0.078089-0), read on microbiologyresearch.org. It cites PXD000494 and confirms μ = 0.1 and 0.5 h⁻¹, sampling at 0, 0.5, 1.5, 5 and 10 h, and an LTQ Orbitrap with a 240 min gradient. It adds that 'the 10 h sample was collected only in the case of the dilution rate of 0.1 h⁻¹'. Yet both deposited series (TT and LA) contain P0–P4, so P-index = time point and series = growth rate cannot both hold. The run-to-condition key is in neither the paper nor its legible supplement list (Table S5 holds turnover rates).

## What would unblock it
The submitters' sample key (file code → growth rate, time after switch, chemostat replicate), or the associated publication if one exists.
