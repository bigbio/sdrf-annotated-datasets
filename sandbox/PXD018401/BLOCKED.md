# PXD018401: BLOCKED

Reason: 7 of the 19 raw files cannot be assigned to a defined sample. Nsco_EGB_A1/A2/A3_20170814 belong to the "point_mutants" search, but no source read says which mutant (or replicate) each one is. Nsco_20170310_EGB_ArgC_sample01-04 belong to the "IL12R" search, but no source read says what distinguishes the four samples (C-mannosylation status, construct or replicate).

Unblock: the submitter supplies a run-to-sample sheet, or the Methods and supplementary information of doi:10.1038/s41589-020-00727-w are read and give it (not confirmed that they do).

## Public evidence
- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD018401
- Files: https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/11/PXD018401/
- Related publication (same authors and subject; the PRIDE record lists no reference): PMID 33542533, https://doi.org/10.1038/s41589-020-00727-w
- Follow-up deposit with a different set of runs: https://www.ebi.ac.uk/pride/archive/projects/PXD021612

## Established
- MS proteomics of recombinant C-mannosylated proteins; 19 raw files. PRIDE lists Orbitrap Fusion Lumos and Q Exactive. The abstract says the proteins were made in an engineered yeast system (a web search summary of the paper names Pichia pastoris).
- MaxQuant 1.5.3.30 search outputs give run-to-search assignment, enzyme and variable modifications (Oxidation (M), Acetyl (Protein N-term), Hex (W); HexNAc (N) in the IL12B search), fixed Carbamidomethyl (C), 20 ppm FTMS and 0.5 Da ITMS MS/MS tolerance.

| search archive | deposited runs |
|---|---|
| Mindin.zip | Nsco_20160309_Mindin_WT_EGB, Nsco_20160309_Mindin_CMT_EGB, Nsco_20160309_CEUNC5_CMT_EGB (Trypsin/P) |
| IL12B.zip | NSco_IL21B_trypsin_WT/CMT_20160210_pick_other_enabled (Trypsin/P; "IL21B" in the file names, human IL12B P29460 in the search) |
| EPOR_lysargiNase.zip | Nsco_20181012_LysArgiNase_CaCl2_WT/CMT_EPOR (LysargiNase) |
| W300.zip | Nsco_EGB_IL12B_W300F/W300Y_glycopeptide_20180327 (Trypsin/P) |
| Rspo1.zip | Nsco_20160621_gel_band13 (Trypsin/P; five further searched runs are not deposited) |
| RNAseII_gluC.zip | Nsco_EGB_band4_20170127, Nsco_EGB_band5_20170127 (GluC) |
| IL12R.zip | Nsco_20170310_EGB_ArgC_sample01-04 |
| point_mutants.zip | Nsco_EGB_A1/A2/A3_20170814 (Trypsin/P) |

- The raw headers of A1-A3 carry only RE1, RE2, RE3 as a short sequencer-row entry, and those of ArgC sample01-04 GC3, GC2, GC1, GB8. Neither identifies a sample.
- CeUNC5.zip is byte-identical to Mindin.zip.
- No SDRF was built.
