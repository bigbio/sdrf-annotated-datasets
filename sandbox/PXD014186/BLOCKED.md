# PXD014186: blocked (partial annotation provided)

Reason: no-channel-map. The TMT10 channel-to-sample map of the global proteome and phosphoproteome runs (290616_TotalProteome_Drugs_Set1-3.raw, 270516_Set1-3_Phospho.raw; 6 of 76 raw files) is not deposited and the indirect sources are incomplete and disagree.

Unblock: the authors' channel-to-sample sheet for Sets 1-3 of the global and phosphoproteome experiment (the counterpart of "Sample Details.txt" in KinomeProfile.rar), stating the compound and replicate of all ten channels in each set.

## What was checked

- PRIDE record and file list, article (PMC6892409), Table S1, figures, reviewer correspondence, SampleDetails_TPP.txt, and the three result archives. No sample sheet or search parameter file exists for the global and phosphoproteome runs.
- Figure 2A: 126-127C vehicle, 128N-129N "L/R", 129C-130C "S/P", 131 pool. It does not say which compound is in which set.
- "Long Period Drugs_Phosphosites_MaxQuant.xls" (Phosphoproteomics.rar): its normalised values match MaxQuant "Phospho (STY)Sites.txt" columns. Experiment 1: channels 126-127C vehicle, 128N-129N roscovitine, 129C-130C longdaysin. Experiment 2: 126-127C vehicle, 128N-129N SP600125. Experiment 3: only the vehicle channels are used.
  - SP600125 sits in the block that Figure 2A labels "L/R", and longdaysin in the block it labels "S/P".
  - The purvalanol A columns of that workbook are defective (two hold one constant value on every row, the third equals the pool channel), so purvalanol A has no channel assignment.
  - Channels 128N-130C of Experiment 3 have no stated compound.
- "Long period compounds _Proteomics_U2OS.xls" (GlobalProteomics.rar): column headers read 127N/126 roscovitine, 127C/126 purvalanol A, 128N/126 SP600125, 128C/126 longdaysin. This contradicts both sources above (127N and 127C are vehicle there). Its ratios could not be reproduced from the MaxQuant table.
- Channel correlation in all three sets groups 126-127C, 128N-129N and 129C-130C, with 131 apart. This supports the block structure but does not name compounds, so no identity was assigned from it.
- Which MaxQuant "Experiment n" is which raw file is also only implied by the numbering.

## Partial files (complete for their own runs, review pending)

- PXD014186-tpp.sdrf.tsv: thermal proteome profiling, 64 raw files, 640 rows.
- PXD014186-kinome.sdrf.tsv: desthiobiotin-ATP kinase profiling, 6 raw files, 60 rows.
