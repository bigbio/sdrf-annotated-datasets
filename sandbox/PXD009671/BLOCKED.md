# PXD009671: BLOCKED (duplicate deposit)

## Reason
PXD009671 is a re-deposit of raw data from PXD006655 (wild silkworm posterior silk gland, Li et al. 2017), made for a later proteogenomics reanalysis of published spectra (Ye et al. 2019). It is not an independent study, and PXD006655 is already annotated in this repository (datasets/PXD006655/), so no SDRF was written.

A second obstacle: no source read here maps the run names (ysp*, zbx*) to the developmental stage (day 3 or day 5 of the fifth instar), biological sample, fraction or replicate.

## Evidence checked
- PXD009671 record: the description says the spectra were generated in earlier studies; reference 38 is the wild silkworm posterior silk gland study. https://www.ebi.ac.uk/pride/archive/projects/PXD009671
- The single deposited RAR archive holds 57 Thermo RAW files (headers read by range request). All 57 names and unpacked sizes match raw files in PXD006655, which holds 72. https://www.ebi.ac.uk/pride/archive/projects/PXD006655
- Content check on two files (zbx59.RAW, ysp32.RAW): the CRC32 in the RAR header equals the CRC32 of the PXD006655 download, whose SHA-1 equals the PRIDE checksum. The other 55 were compared by name and size only.
- Original paper: PMID 28569067, https://doi.org/10.1021/acs.jproteome.7b00077 (abstract and figshare supplementary tables S1-S4; no run-to-sample map there; main text not open access, publisher supplement page returned HTTP 403).
- Reanalysis paper: PMID 31250652, https://doi.org/10.1021/acs.jproteome.8b00965 (abstract, figshare supplement).

## What would unblock it
Only a maintainer decision that reanalysis redeposits should be annotated separately. That would also need a sourced run-to-sample table (stage, biological sample, fraction and replicate for each ysp*/zbx* file).

## Note on the existing PXD006655 annotation
Not audited. It has 72 rows with organism "bombyx mori" (the study is on Bombyx mandarina) and no developmental-stage factor, so it is worth a separate review. It was not used as evidence here.
