Reason: no-channel-map (TMT/TMTpro channels cannot be assigned to samples); secondary: files-missing (GPP_A11 and GPP_A12 searched but not deposited).
Unblock: submitters supply a channel-to-sample table (treatment, concentration, time, biological replicate) for each multiplex, and add or explain the two missing raw files.

Known from public sources:
- Homo sapiens. The paper describes SW1573 cells treated with the PROTAC A947 or DMSO: diGly ubiquitylome at 500 nM for 5 and 30 min, global proteome at 100 nM for 8 h (two biological replicates).
- Raw series: OBJ39649 (24 fractions plus one extra F01_noZRule file, Fusion Lumos, TMT10plex method name), OBJ40595 (12 fractions, Fusion Lumos, TMT), OBJ41459 global proteome (10 deposited fractions) and OBJ41459 diGly (6 fractions, Eclipse, TMTpro). See files.tsv.
- Which series gives which proteome replicate is not stated.

Checked:
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD036865 and its file list
- https://doi.org/10.1038/s41467-022-34562-5 (PMC9649729): full text, supplementary information, peer review file, Supplementary Data 1-3
- leading rows of the three *_IDs.csv search exports, and raw headers of one file from OBJ39649, OBJ40595 and OBJ41459 diGly
- GEO GSE205542 is listed by the paper as RNA-seq and was not opened
