# PXD074087 - TMT proteome and phosphoproteome of control and GPR146 knockdown SGBS cells

Reason: no channel map (no-channel-map). Two TMT6plex sets (input and TiO2 phosphopeptides), each with three control and three GPR146 knockdown samples, and no public source read states which channel 126-131 holds which condition or replicate.

Unblock: the submitter or authors give, for both sets, the sample (condition and replicate) in each channel 126-131.

## Public sources checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD074087
- Deposited table 020526GPR146_SDRF.txt: one row per raw file, no channel rows, no condition column
- Deposited protein export (input set): abundance columns "F24 126 Sample" to "F24 131 Sample", no condition factor
- Both .mzid files (search protocol and inputs): no sample or channel assignment
- mzML headers and the header of one raw file per set: no sample names
- Article full text (PMC13065827, PMID 41775759, doi:10.1038/s41467-026-70136-5)
- Supplementary information, reporting summary, peer review file and Source Data workbook (Fig. 7 holds pathway and kinase results only)
- GEO GSE316218: mouse microarray, not the proteomics samples
- Files under https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/02/PXD074087/

## Notes for a later annotation
- 14 raw files: input F1-F7 (20220715) and PPenriched F1-F7 (20220717); Orbitrap Fusion Lumos; 70 min gradient; DDA with HCD.
- SGBS cells (Cellosaurus CVCL_GS28), siRNA knockdown; the article's Fig. 7 legend places the analysis at 3 days of adipocyte differentiation.
- Lys-C then trypsin in the protocol; the search used Trypsin with 3 missed cleavages (PRIDE text says 2).
- The .msf files (1.7 and 2.2 GB) were not read.
