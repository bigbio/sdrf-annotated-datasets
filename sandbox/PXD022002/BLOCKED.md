# PXD022002: not ready for datasets/

The text below is the annotating agent's report.

# PXD022002: BLOCKED (no SDRF built)

Deposit: human signal peptidase complex structure (Liaci et al., Mol Cell 2021, doi 10.1016/j.molcel.2021.07.031; preprint doi 10.1101/2020.11.11.378711). 42 raw files in four analyses: cell-line shotgun (24), PhoX cross-linking (4), top-down (8), native MS (6).

## Why blocked
- The sample design of the purified-complex runs (18 files) is not documented in anything read: how many expressions/purifications there were, and whether SPC_A and SPC_A_STREP (likewise SPC_C and SPC_C_FLAG), the cross-linking runs and the native runs are the same preparation.
- The cell-line panel is identified only by run names. The preprint shotgun methods (first part read) name no cell lines; "HEK" does not say which HEK line, and "RPEL" is unresolved (probably RPE1).
- The published article, which may resolve both, was not obtained: cell.com returned 403, the core.ac.uk copy returned 403. Not worked around.

## Findings useful for a later attempt
- Shotgun: the three files per cell line share one autosampler position and consecutive queue rows (raw headers), so they are re-injections, not biological replicates. Instrument is Q Exactive HF-X, not the PRIDE "Q Exactive".
- Cross-linking: the deposited CSM tables indicate KonstrA is mainly SEC11C (Q9BY50) and KonstrB mainly SEC11A (P67812), i.e. the letters are not SPC-A/SPC-C. Instrument in the raw headers is Orbitrap Fusion.
- Top-down: search outputs agree with the deposited SPC_A / SPC_C names although some internal acquisition names use the opposite letter. ETD runs: Fusion Lumos; SPC_A_LO_FMS and SPC_C_LO_FMS: Q Exactive HF-X.
- Native files are Qualbrowser-exported spectra.

## What would unblock
The article's STAR Methods (cell lines, preparation design) or an author statement.
