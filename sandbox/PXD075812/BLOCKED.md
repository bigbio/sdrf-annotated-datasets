# PXD075812 - BLOCKED

**Reason:** the deposit has no vendor RAW files. `comment[data file]` takes vendor raw files only.

The PRIDE file list has 98 entries of category RAW, all `<run>.raw.quant` (DIA-NN
quantification intermediates, not instrument spectra), and two Perseus sessions (`.sps`).
The SDRF in this folder names the `.raw.quant` files and passes validation, but the runs
cannot be re-searched and no raw headers could be checked. The sample and group mapping
itself passed independent review.

**Unblock:** the submitters add the 98 Thermo `.raw` files to PXD075812. Then point
`comment[data file]` at them, check the raw headers, review again and move the folder to
`datasets/`.

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD075812
- Article: https://doi.org/10.3390/ijms27188352
