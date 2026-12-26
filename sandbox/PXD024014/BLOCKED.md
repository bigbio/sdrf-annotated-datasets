# PXD024014: not ready for datasets/

The text below is the annotating agent's report.

# PXD024014: BLOCKED

Primary CD4+ T cells, HIV latency model vs mock infection, 10 donor pairs (20 samples), iTRAQ 8-plex, 90 LC-MS fraction files (06nov17_NIH_8PLEX_1..90) from Orbitrap Elite. No SDRF built.

Why: 20 samples cannot fit one 8-plex, so several plexes exist, but no source gives the plex-to-file assignment or the channel (113-121) to donor/condition map. The paper (Virology 2022, PMC10427345, text read) says only paired aliquots from 10 donors, 8-plex iTRAQ and multidimensional LC; supplementary methods/tables are not open access (Europe PMC supplementaryFiles: not open access). The deposited 06nov17_NIH_8PLEX_95_50_pep.xlsx is a PSM table with channel columns 113-121 but no sample names or file-to-plex grouping (the file also covers only part of the 90 runs). PRIDE metadata lists no sample table. Fraction numbers per plex are likewise unknown.
Would unblock: the supplementary methods or a sample sheet naming the donor/condition per channel and the files of each plex.
