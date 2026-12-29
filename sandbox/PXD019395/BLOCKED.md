# PXD019395: not ready for datasets/

Failed review twice.

## Latest review of PXD019395 (FAIL)
Sample and file mapping hold, but the carbamidomethyl search setting is contradicted by the deposited search output and the analysed material (CAC secretome) is not recorded.

- **important** (comment[modification parameters] NT=Carbamidomethyl rows 1-21 (MT=Variable)): The deposited MaxQuant output shows carbamidomethyl was searched as a fixed modification. Set MT=Fixed and record the disagreement with Methods/PRIDE prose as a conflict.
- **important** (characteristics[*] rows 1-21 (no column states secretome / conditioned medium)): Every run is a CAC secretome, but the SDRF shows only cell type and material type 'cell', which reads as a cell lysate; controls carry no mention of secretome at all. Add e.g. characteristics[sample material] = conditioned medium (secretome).

