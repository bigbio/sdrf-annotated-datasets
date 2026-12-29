# PXD047504 - BLOCKED (pool runs cannot be encoded)

Chromatome profiling of human cell lines and primary cells, DIA, drafted as one SDRF of 115 rows covering all 115 deposited raw files.

Reason: the first independent review asked for rows for the seven pool runs (EC106-Pool-M1045*.raw), which were added. No source documents what the pool contains, so their organism part is `not available`, which the curation rules reject as a blocker. No value was invented to get past the rule. The repaired SDRF has not had a second review.

Unblock: the authors state the pool composition, or a curator decides how to encode the pool rows; then have the file reviewed again. The other 108 rows were verified against the deposited sample sheet in the first review.

Also open: `not applicable` in the cell line columns of the primary-cell rows is not accepted by `sdrf-tools structure`.

https://www.ebi.ac.uk/pride/archive/projects/PXD047504
