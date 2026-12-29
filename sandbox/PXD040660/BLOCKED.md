# PXD040660: ten library runs not annotated

BLOCKED: `LIB-1.raw` to `LIB-10.raw`. The other 24 raw files (DIA runs) are annotated in `datasets/PXD040660/PXD040660-DIA.sdrf.tsv`.

## Blocking issue

The ten files are data-dependent runs (method `t90min-dda_lib_30k_600n_onecolum-HRU.meth`, Orbitrap Fusion Lumos, HCD 32%). No source that could be read says what was injected. They could be ten fractions of one pooled digest, or single samples of the eight-sample cohort plus two more. Those readings need different source names and fraction identifiers, so neither is written.

The raw headers do not settle it. Original names: `ZXY-LIBRARY1-2`, `ZXY-LIBRARY2-2`, `ZXY-LIBRARY3` to `ZXY-LIBRARY8` (acquired 18-19 October 2021, before the DIA runs), `zxy-LIA-9` and `zxy-LIA-10` (24 October 2021, after them).

## What would unblock it

The sample or fraction behind each of LIB-1 to LIB-10, from the submitters.

The same question should cover the DIA runs `CRY-2-DK.raw`, `MTA-1-DK.raw` and `WT-1-DK.raw`: the labels of the first two do not fit the deposited protein table, and the third is doubtful (see the evidence manifest of the DIA SDRF).

## Sources checked

- PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD040660
- Paper, doi:10.1038/s41477-023-01580-0 (PMC10724061), main text and supplementary files MOESM1, MOESM2, MOESM4, MOESM6. The PMC and BioStudies copies of MOESM2 hold figure source data, not the Supplementary Tables 1-16 that the article lists under that name; the publisher's file answered HTTP 503
- Column headers of the two deposited Spectronaut reports
- Header and method block of all 34 raw files
