# PXD004109
Status: BLOCKED. No SDRF built.

Deposit: 24 mzML files (two replicate series, 1_1..1_11, 1_FT and 2_1..2_11, 2_FT), iTRAQ 8plex (+304.205 in the deposited X!Tandem pep.xml).
Design: sinoatrial node and left ventricular working myocardium from four male donors aged 28-35 (8 samples), in an 8plex.

Blocker: the assignment of reporter channels 113-121 to donor and tissue is not stated anywhere that could be read.
Sources tried:
- PRIDE record and file list: no channel map.
- Deposited pep.xml header (1_1): modifications and search settings only.
- Article page at PMC (PMC5978942), read through a page summariser: Methods only say the samples were labelled with iTRAQ and pooled; the Fig. S2 caption says replicates are represented by the assigned reporter ions without listing them.
- Supplementary files (Fig. S1-S3 tif, Tables S1-S4 docx): PMC answers with a browser verification page; Wiley returns 403; Europe PMC supplementaryFiles returns a 230 byte error.
- sdrf-tools channel-evidence: no channel map in the paper or record bundle.

What would unblock it: Supporting Information of doi:10.1111/joa.12798 (Fig. S2 and Tables S1/S2), or the channel assignment from the authors.
