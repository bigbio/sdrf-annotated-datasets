# PXD002501 — BLOCKED: run-to-strain map not recoverable

**Dataset:** Comparative proteomics of *Mycoplasma pneumoniae* clinical isolates (Lluch-Senar et al., PLoS One 2015;10:e0137354, PMC4559472).
**Design per record:** four strains, type 1a (5954, 5817) and type 2a (2882, 6009). Two independent experiments: Exp1 has 2 biological × 2 technical replicates per strain (16 runs expected); Exp2 has 2 samples per strain (8 runs expected).
**Deposit:** 25 label-free LTQ Orbitrap Velos raw files:
- `140926_S_MLLS_02_01` and `_03..08_01/02` (13 runs)
- `150209_S_MLLS_03..08_01/02` (12 runs)

Neither the counts (13 and 12, against 16 and 8) nor the sample numbers (02–08) match the published design.

**Why blocked:** the label-free design compares strains, so every run's strain is required. No source maps the `MLLS_nn` sample numbers to a strain, and guessing would invent the factor values.

## Sources checked
1. PRIDE project record and file list (`pride.json`, `files.json`): the protocol describes strains and replicates but gives no file mapping.
2. Paper full text (Europe PMC PMC4559472): Methods and Results give no sample numbering.
3. PLOS supplementary tables S11, S12 and S13 (journal.pone.0137354.s012–s014): they give per-strain averages and fold changes only, with no run or file names.
4. Europe PMC supplementaryFiles endpoint: empty archive.
5. Deposited Proteome Discoverer `.msf` files (one per raw file; PD 1.3 schema checked on the sibling dataset PXD003231): WorkflowInfo and FileInfos hold only the raw file path, not sample or strain names.

## What would unblock it
A run-to-strain table from the authors (CRG, L. Serrano / M. Lluch-Senar), or a PRIDE SDRF or experimental-design file from the submitters.
