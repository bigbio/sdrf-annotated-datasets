Reason: contradicting-evidence (6 two-channel DIA runs) and no-channel-map (8 SILAC-method runs); the other 185 of 199 raw files can be named to a sample.
Unblock: submitters provide (1) a sample sheet for instrument samples 284_E to 284_XH and (2) the labelling and reference of the eight "SMC2_AID_G2_<time>.raw" files.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD051785
- Paper (PMC12118822) with its supplementary PDF and Table S1; neither lists proteomics runs.
- MaxQuant and DIA-NN result archives at https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/12/PXD051785/
- Raw file headers (partial reads) for original sample names and instrument.

1. 284 series: 284_G was acquired two days after 284_E/F/H/XE-XH, and the deposited names appear assigned in acquisition order. In the DIA-NN protein matrix, 284_E-H look like chromatin (ChEP) and 284_XA-XH like whole cell (histone share of intensity about 0.2 against 0.08). The names put ChEP on 284_XE and whole cell on 284_G. A renaming error is the likely cause, but the corrected order would be an inference, so it is not applied.
2. The 114 "_vs_WT_G2noauxin" runs account for all 13 MaxQuant experiments. The eight runs without "_vs_" are outside that search.

PXD051785.draft-run-map.tsv lists all 199 raw files with what is established. It is a working table, not an SDRF. It holds at least five analyses that would become separate SDRF files. No duplicate annotation was found in the repository. No SDRF or provenance record was produced.
