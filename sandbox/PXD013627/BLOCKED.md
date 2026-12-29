# PXD013627: BLOCKED

Reason: no-sample-map. Cell-lines_DDA_library_r01-r04 have no stated cell line; r05-r07 state both HeLa and HEK; five Dilution-series DIA runs carry an input amount in the deposited name that disagrees with the acquisition file name in the raw header.

Unblock: submitter supplies the cell line of Cell-lines_DDA_library_r01-r08 and the input cell number and replicate of every Dilution-series_DIA run.

## Details

- r01-r04: header sample fields 'cells' / '487'; original names F_D180109_S487-CSC-opt-{15k,30k}_MSG_R01/R02. Possibly method optimisation runs, but no source says so or names the cells.
- r05-r07: header sample ID HeLa; original names F_D180206_S487-CSC-HEK-Round2-... (r08 agrees: HeLa).
- Dilution DIA, deposited name / acquisition code (001, 005, 010, 050, 100, 300 read as 0.1 to 30 million cells): 01M_r03 / 050_R01; 05M_r03 / 100_R01; 100k_r01 / 005_R01; 30M_r02 / 001_R01; 500k_r03 / 010_R01. The pattern looks like a shift during renaming, but which label is right is not stated.
- Also: the cell-line DDA library includes a U2OS run (r19), which is not one of the 11 lines in the paper.

## What is established (usable once unblocked)

- B-cell runs (31 DDA library, 31 DIA): raw header sample IDs state the sample (for example VTB-U-SPL-5a, VTB-U-BM-1, VTB-E-FO-mix, VTB-M-I-3).
- Cell-line DIA runs (33) and cell-line DDA library r09-r19: cell line in the file names.
- Manual-vs-autoCSC (30 DDA runs, HeLa): header sample IDs MM, MO, VT; the paper describes two experimenters and the robot.

## Public sources checked

- PRIDE project record and full file list (164 files)
- Paper: PMID 31844046, PMC6915781 (full text and supplementary files)
- Spectral library tables in the deposit (cell-line and dilution tables; the B-cell table transfer failed)
- Raw header ranges of the .raw files
