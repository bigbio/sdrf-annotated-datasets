# PXD023735: SDRF built, held because the channel map is inferred from abundance values

**Do not treat the sample-to-channel assignment in this SDRF as established.** No source states it.

The assignment was recovered by matching the per-sample values in the paper's Supplementary Data 1-3 to the reporter
intensities in the deposited `proteinGroups.txt`. Each sample matched one channel, with a median absolute residual
under 0.01 log2 against about 0.05 or more for the next best. The campaign rules do not allow a sample map derived
from abundance values, so this folder stays in `sandbox/`. It has had no independent review.

`parse_sdrf validate-sdrf` passed when the file was built (863 rows, 30 samples, 88 raw files).

## Also open
- `Trypsin/P` (all three MaxQuant parameter files) against PRIDE's "Trypsin".
- TSC channel names assume MaxQuant's standard TMTpro16 order.
- Disease of the mutant animals, the refeeding duration and the control genotype of the liver-specific cohort are
  unstated; ages are cohort ranges.

## What would unblock it
A channel sheet from the submitters, or a maintainer accepting the record linkage above; then an independent review
and a move to `datasets/PXD023735/`.
