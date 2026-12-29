# PXD074963: blocked

## Reason

- `failed-review`: the second independent review found that the 5 ppm precursor mass tolerance on the 30 exchange rows is unsupported; it is an HDExaminer peptide filter, not a search window. The other checked values matched.

Unblock: set that value to `not available` on the exchange rows, update claim c32, the limitation and claim c9 (donor age), then review again.

## Files

The SDRF is a draft and not approved for `datasets/`. Two 3000 s runs are both named R2 and the later is numbered replicate 3. One t0 run lacks `_FUNC001.DAT`.
