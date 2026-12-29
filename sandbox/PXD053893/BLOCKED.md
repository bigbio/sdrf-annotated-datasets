# PXD053893 blocked

**Reason:** spec-limitation. The 36 labelling runs are MS1-only ion mobility acquisitions (each run's `_extern.inf`: a MOBILITY MS function and a lock-mass REFERENCE function). `comment[proteomics data acquisition method]` is required, takes descendants of PRIDE:0000659, and none found describes MS1-only acquisition. The truthful value `not available` is rejected by `parse_sdrf validate-sdrf`; `HDMSE` (the PRIDE project field) is contradicted by the method files.

**Unblock:** A PRIDE CV term for MS1-only (ion mobility) acquisition, or a specification or maintainer decision on what to write for such runs. Then fill the 36 cells, rebuild, validate and review again.

The draft PXD053893.sdrf.tsv is otherwise complete (42 rows). The 6 control runs carry HDMSE.

## Checked
- https://www.ebi.ac.uk/pride/archive/projects/PXD053893
- `_HEADER.TXT` and `_extern.inf` of all runs in https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/07/PXD053893/20181023_kwm_93D9_Kyn.raw.zip
- PMC11329768 (doi:10.1038/s41467-024-51133-y)
- PRIDE and PSI-MS acquisition method terms in OLS (https://www.ebi.ac.uk/ols4): no MS1-only method term found
