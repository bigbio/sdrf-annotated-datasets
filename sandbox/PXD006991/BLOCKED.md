# PXD006991: blocked

**Status:** blocked; no SDRF written.

**Reason:** the deposit holds no vendor RAW file, and the tissue codes in the file names are not explained.

## What is deposited

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD006991) "Pig novel protein from multiple tissues" is a partial submission. Its [FTP folder](https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/11/PXD006991/) contains 34 Mascot result files (`F001417.ARX.dat` ...), 34 merged peak lists (`ARX.mascot_daemon_merge.mgf` ...), `novel.protein.fa` and a README. There is no `.raw` file.

## What is missing

1. **RAW files.** `comment[data file]` must name vendor RAW files. The spectrum titles in the first part of `ARX.mascot_daemon_merge.mgf` and in `F001417.ARX.dat` name runs such as `140696D_ARX_14`, `140696D_ARX_6` and `140696D_ARX_17`. Each merged file therefore combines several fraction runs, and those runs are not deposited.
2. **Tissue map.** Each of the 34 samples has a three-letter code (ARX, ATP, AZG, BCD, ...). No source that was read links these codes to a tissue, sex or age group.

## What was checked

- PRIDE project record, file list and FTP folder.
- First part of `ARX.mascot_daemon_merge.mgf` and byte ranges of `F001417.ARX.dat`: the job name is "ARX Protein"; no tissue name was found.
- Paper [PMC9170766](https://pmc.ncbi.nlm.nih.gov/articles/PMC9170766/) (doi:10.1016/j.gpb.2021.02.002): it describes 34 samples (33 pooled tissues and PBMC, from nine Duroc pigs) and refers to PXD006991 for the proteomic data. The codes are not in the text.
- Supplementary File S1 and Tables S1, S2, S3 and S15 (`https://ars.els-cdn.com/content/image/1-s2.0-S1672022921000358-mmc1.docx`, `-mmc16.xlsx`, `-mmc17.xlsx`, `-mmc18.xlsx`, `-mmc30.xlsx`). Table S3 lists samples P1 to P34 with sex, period and tissue, but not the three-letter codes. Table S2 lists P numbers and spectrum names (for example `140696D_BSS_16`) side by side for novel proteins. It may allow a partial link between code and P number; this was not worked out, because the RAW files are missing in any case.
- Table S15 gives PXD006991 as the only location of the 34 LC-MS/MS raw data sets.

Not checked: the other supplementary files (`mmc2` to `mmc15`, `mmc19` to `mmc29`).

## What would unblock it

The RAW files of all fraction runs in a public repository, and a table that links the 34 codes to P1 to P34 or to the tissue names.
