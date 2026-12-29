Reason: No source states which treatment and infection condition any of the 36 runs holds.
Unblock: The submitter or lead contact provides a run-to-sample table (run number T2144_1 to T2179_36 to statin/DMSO, mock/SARS-CoV-2/heat-inactivated, biological replicate), and explains the 9 runs beyond the 27 proteomes reported in the paper.

## Study design as published
Calu-3 cells; DMSO, fluvastatin, simvastatin or rosuvastatin (10 uM); uninfected or SARS-CoV-2 infected, plus a heat-inactivated virus control; biological triplicates; "27 proteomes in total"; label-free; timsTOF Pro.

## Checked
- PRIDE record and file list: 36 .d.zip runs and MaxQuant_Output.zip. No design file or SDRF among them.
- Publication full text (PMC8599137) and supplement mmc1.pdf (Figures S1-S5): no run or sample table. Data availability refers to PRIDE and the lead contact; no code repository.
- MaxQuant_Output.zip listing: mqpar.xml, parameters.txt and summary.txt read. MaxQuant experiment names repeat the file stems; no condition labels. No design file in the listing.
- SampleInfo.xml inside 35 of 36 run archives (T2147_4 not retrieved, connection reset): SampleID is only the run number and Description is empty. Acquisition sample tables are named Statin-1 (positions S2-A1 to S2-A9), Statin-2, Statin-3 and Statin-4 (9 runs each), which do not name conditions.
- Result tables of intensities were not used: assigning conditions from data would be an inference.
