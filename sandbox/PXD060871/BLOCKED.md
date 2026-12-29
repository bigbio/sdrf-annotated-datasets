# PXD060871: blocked

Reason: no-sample-map. No public source says which of the 15 raw files is the 0, 50 or 100 Gy sample. The paper states breast tissue was irradiated at 0, 50 and 100 Gy with five replicates per condition. The raw files are numbered _01 to _15; their headers give sample IDs GC1-GC8 (files _01-_08) and GD1-GD7 (files _09-_15), which do not encode dose. The article, its supplementary PDF, the PRIDE record and the linked code repository give no file or sample ID to dose table. File order and ID numbering cannot establish the assignment.

Unblock: A table from the submitters giving, for each raw file (or sample ID GC1-GC8, GD1-GD7), the X-ray dose and the tissue region or section it came from.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD060871
- Article full text (PMC12193695): https://europepmc.org/articles/PMC12193695
- Supplementary PDF (figures S1 onwards): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12193695/supplementaryFiles
- Linked code repository (an analysis script and protein databases, no sample table): https://github.com/RJTuieng/MS1_PLF
- Headers of all 15 raw files: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/06/PXD060871/
- Search output, in part: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/06/PXD060871/20230530_SherrattM_TuiengRJ_Results.mzid
- Web search for a thesis or preprint. The thesis record at research.manchester.ac.uk returned HTTP 403 and was not read.

## Raw-header sample IDs

| data file | sample ID |
|---|---|
| 20230530_SherrattM_TuiengRJ_01.raw | GC1 |
| 20230530_SherrattM_TuiengRJ_02.raw | GC2 |
| 20230530_SherrattM_TuiengRJ_03.raw | GC3 |
| 20230530_SherrattM_TuiengRJ_04.raw | GC4 |
| 20230530_SherrattM_TuiengRJ_05.raw | GC5 |
| 20230530_SherrattM_TuiengRJ_06.raw | GC6 |
| 20230530_SherrattM_TuiengRJ_07.raw | GC7 |
| 20230530_SherrattM_TuiengRJ_08.raw | GC8 |
| 20230530_SherrattM_TuiengRJ_09.raw | GD1 |
| 20230530_SherrattM_TuiengRJ_10.raw | GD2 |
| 20230530_SherrattM_TuiengRJ_11.raw | GD3 |
| 20230530_SherrattM_TuiengRJ_12.raw | GD4 |
| 20230530_SherrattM_TuiengRJ_13.raw | GD5 |
| 20230530_SherrattM_TuiengRJ_14.raw | GD6 |
| 20230530_SherrattM_TuiengRJ_15.raw | GD7 |
