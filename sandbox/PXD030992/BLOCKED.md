# PXD030992: no SDRF for any of the 43 runs

**Status:** BLOCKED, for two different reasons:

- 31 DDA runs (`P3945_*`): the deposited raw files hold no spectra.
- 12 DIA runs (`P4328_01` to `P4328_12`): no source links the runs to the samples.

Dataset: murine pancreatic cancer organoids, TGFb1 experiment. Paper: PMC10154348 (PMID 36828915, doi:10.1038/s41418-023-01126-z).

## DDA runs: empty raw files

In all 31 `P3945_*.d.zip` archives the peak file `analysis.tdf_bin` has a size of 0 bytes. Only the metadata in `analysis.tdf` is present, so the runs cannot be reprocessed from this deposit. The samples themselves are described: Supplementary Table S2 of the paper and the folder names of the search output name them.

## DIA runs: what is missing

- No source says which of `P4328_01` to `P4328_12` is glandular or solid, and which is treated with TGFb1 or untreated.
- No source names the organoid lines (mice) used.

## DIA runs: what is known

- Supplementary Fig. S4G lists the design: solid + TGFb (N=3), untreated solid (N=3), glandular + TGFb (N=3), untreated glandular (N=3). It names no run. Equal numbers are not a mapping.
- All 12 runs are diaPASEF on a timsTOF Pro, method `TD_600nL_load_30min_grad_51min_cycle_DIA_corrected.m`, acquired on 2022-12-12 and 2022-12-13.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD030992
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/02/PXD030992/DIANN_libfree.zip - file list, DIA-NN log, protein matrix header and run statistics: only the raw file names.
- `analysis.tdf` metadata of all 12 `.d.zip` files: the sample name is only `P4328_01` to `P4328_12`, the description is empty. `SampleInfo.xml` of runs 01 and 02 says the same.
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/02/PXD030992/Fragger_Tables.zip - covers the DDA runs only.
- Paper full text and supplementary files MOESM1 to MOESM4 (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10154348/supplementaryFiles). Supplementary Table S2 covers the DDA samples only.

## What would unblock it

- DDA: a new upload of the 31 archives with complete `analysis.tdf_bin` files.
- DIA: a table from the authors with morphology, TGFb1 treatment and organoid line for `P4328_01` to `P4328_12`.
