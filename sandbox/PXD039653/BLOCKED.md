# PXD039653 - BLOCKED

**Project:** Comprehensive proteome analysis of propolis elucidates the origin and function of its proteins (MALDI-TOF/TOF of gel spots)
**Publication:** https://doi.org/10.1016/j.jfca.2023.105869
**Reason:** no readable source states which propolis sample (Belgium or Iran), gel or spot each deposited file holds. The names (for example `15-43819-N14`) are not explained, and `43818`/`43819` are not defined as sample or gel codes.
**Unblock:** Submitters provide a table from each raw file to its sample (Belgium or Iran), gel and spot, say why several files are byte-identical under different names, and replace the peak list and search result files with real exports.

## What was checked

- PRIDE record (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD039653): organisms Apis mellifera and Viridiplantae, instrument 5800 TOF/TOF, gel spots digested with trypsin. The protocol does not name the two samples per spot or explain the file names.
- File list: 26 `.zip` (MALDI `.t2d` spectra), 26 `.mgf`, 26 `.dat` and `checksum.txt` (https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/03/PXD039653/). No sample table.
- All 78 spot files were downloaded; their SHA-1 values match `checksum.txt`.
  - Every `.mgf` and `.dat` file is a 512-byte HTML error page ("no file name", `export_dat_2.pl stopped at line 359`), not a peak list or a search result.
  - The `.zip` files are byte-identical in six groups, leaving 18 distinct archives among 26:
    01/22/48-43818-I22; 05/06/21-43818-I12; 05/06-43818-I11; 16/55-43818-I19; 15/56-43819-N14; 37/50-43819-M14.
  - A text search of the unpacked `.t2d` files found no sample, gel or place name.
- Supplement (https://ars.els-cdn.com/content/image/1-s2.0-S0889157523007433-mmc1.docx): Table S1 is a protein list by sample, database and instrument. It gives no spot numbers or file names.
- Article text: the accepted manuscript link (https://www.sciencedirect.com/science/article/am/pii/S0889157523007433) returned HTTP 403 and was not read. Europe PMC has no record for the DOI. A gel figure or spot table in the article, if there is one, was therefore not seen.
- Companion deposit PXD040343 (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD040343) holds the LC-ESI-MS runs of the two samples and is already in `datasets/`. It is a different analysis and does not map the MALDI spot files.

No SDRF was drafted: the sample of every row would be unknown.
