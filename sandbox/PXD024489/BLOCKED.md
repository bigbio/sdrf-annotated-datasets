# BLOCKED: PXD024489

Reason: not-ms-proteomics. The deposit holds LC-MS/MS runs of released N-glycans (glycomics), not peptides or proteins.
Unblock: a curator scope decision on whether released-glycan analyses are annotated (and with which template).

## Checked
- PRIDE record and file list: 12 mzData files, all named as glycoprotein standard mixture runs (`MQ-std`), and two XLSX tables of N-glycan retention times and peak areas.
- Paper (PMC8226321, doi:10.3389/fchem.2021.653959): PNGase F release from a pool of human neutrophil elastase, human serum IgG, bovine RNase B and bovine fetuin; reduction; porous graphitic carbon LC-MS/MS; manual glycan assignment in GlycoWorkbench.
- mzData headers of two runs: Agilent Q-TOF, positive mode.

## For whoever takes it up
- The FFPE ovarian cancer tissue runs described in the paper do not appear in the file list.
- Instrument model conflicts: the PRIDE record gives 6520A Q-TOF, the paper gives 6550 iFunnel Q-TOF.
