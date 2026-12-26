# PXD054344 - held after two failed reviews

The row-to-sample assignments and DIA windows were checked and hold. The search settings contradict the deposited search file `other/AslamN_110222.sdia`, whose parameter tables are readable although the served file is truncated:

- `Oxidation` is listed but was not searched (it came from the dataset keywords).
- Fixed Carbamidomethyl (C) is missing: `NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed`.
- Precursor and fragment tolerances are both 25 ppm, but neither column is present.

To unblock: apply these three changes, update the evidence manifest (which still says the `.sdia` could not be opened) and run a fresh independent review.
