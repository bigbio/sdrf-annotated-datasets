# PXD017314
Status: BLOCKED. No SDRF built.

The TMT10 channel-to-sample map could not be established. The study has wild type and obscurin R4344Q mice (n = 3 each in the paper) and the PRIDE record also names an Ig58/59 deletion line, all in one 10-plex (24 bRP fractions).

Sources checked:
- PRIDE record and file list (24 raw files, one .msf).
- Full paper (PMC7247546): no channel assignment.
- Supplementary File S1 (Table_1.XLSX on BioStudies): 58 rows of unrelated fungal proteins, no channel columns.
- PD .msf parameters (ProcessingNodeParameters): the quantification method lists the ten channels with 126 as ratio denominator, but no sample or group names.
- `sdrf-tools channel-evidence`: failed with a read timeout.

What would unblock it: the channel-to-sample table from the authors or the core facility, or a corrected supplementary file.
