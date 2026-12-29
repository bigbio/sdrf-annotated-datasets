# PXD000063: BLOCKED

Reason: no-channel-map. No readable public source says which iTRAQ 8-plex reporter holds which of the 4 control siRNA and 4 Galphas siRNA samples.
Unblock: Submitter or authors give the sample for each reporter (113-119, 121) and confirm the per-fraction data files (or redeposit complete ones).

## Detail
- Mouse LbetaT2 conditioned media, one iTRAQ 8-plex, 12 OFFGEL fractions, LC-MALDI TOF/TOF 5800 (PRIDE field says 4800).
- Sources read: PRIDE record https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD000063 ; article https://pmc.ncbi.nlm.nih.gov/articles/PMC5076536/ ; deposited ProteinPilot XML (ratios between bare tags only).
- Not read: supplementary .doc on PMC (an HTML page came back instead of the file); publisher page (HTTP 403); Europe PMC supplementary files (article not open access); SGC_iTRAQ_20110301_F01_F12.group; contents of the .dmp exports beyond their headers. `sdrf-tools channel-evidence` failed (helper script missing in this install).
- Data files: all 12 SGC_F*.mzML are truncated peak lists (no closing tag; 200 or 400 spectrum entries against declared counts of 8326-11551). F01=F03, F04=F07, F05=F06 and F08-F12 are byte-identical. The vendor data are three spotset .dmp exports (000101203: F01-F03 and MGS_F08; 000101172: F04-F07; 000101190: F08-F12, per their headers), so there is no per-fraction vendor file.
