# PXD013265

Reason: not mass-spectrometry proteomics. The deposit is untargeted UPLC-Q-TOF/MS metabolomics of A549 and A549/DDP cell extracts (the study's transcriptomics part is BGISEQ-500 RNA-seq). There is nothing to describe with SDRF-Proteomics.

Unblock: nothing within SDRF-Proteomics; annotate under a metabolomics standard instead. An MS proteomics experiment would have to be added to the deposit for this to change.

## What the deposit holds (PRIDE FTP listing)

- `NEGraw.xml` and `POS-raw.xml`: Excel XML spreadsheets (not mzXML or instrument raw files). Each is a metabolite feature table (sheets `NEG` and `POS`: m/z, fold change, p-value, intensities) with 57 `.mzdata` column headers (48 samples in four groups of 12, plus 9 QC). The `.mzdata` files themselves are not deposited.
- `result.xml`: Excel XML spreadsheet of metabolite values (for example Cys-Gly) per sample.
- `README.txt`: file manifest; it lists the negative-mode table as `NEG raw.xml`, while the file is `NEGraw.xml`.

The PRIDE sample protocol describes methanol extraction of metabolites and identification against HMDB and METLIN, with no protein digestion. The PRIDE fields "All-ion fragmentation" and "Peptide counting" do not correspond to any peptide data in the deposit.

Publication: PMID 31373204, doi 10.1021/acs.jproteome.9b00209 (only the abstract was read; Europe PMC holds no open full text).
