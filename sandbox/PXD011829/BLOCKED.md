# PXD011829: BLOCKED (iTRAQ 8-plex channel-to-sample map not published)

Reason: no public source states which iTRAQ reporter (113, 114, 115, 116, 117, 118, 119, 121) carries which of the eight spleen pools, so no SDRF was written.
Unblock: the submitter or corresponding author (or the BGI-Shenzhen service report) gives the reporter for each of 6C_1, 6C_2, 18C_1, 18C_2, 6T_1, 6T_2, 18T_1, 18T_2 in the spleen set.

## Checked
- PRIDE record and file list: five Rawdata_*.tar.gz archives and F001313.dat; no design or channel file.
- Paper full text (PMID 32260483, PMC7232346, doi 10.3390/microorganisms8040518): lists the eight
  groups and states 8-plex iTRAQ, gives no reporter assignment. The order of the list is not a channel map.
- Supplement (MDPI archive for the article): text of Tables S1-S3 and Files S1-S7 searched, and
  Figures S1-S4 viewed; no reporter assignment. Figure 1 of the article names samples without reporters.
- F001313.dat (byte ranges only): Mascot method "iTRAQ 8plex" with generic ratios 114/113 to 121/113;
  no sample names seen in the ranges read.
- A_1.wiff (header file in Rawdata_1.tar.gz): no channel map seen.

## Established facts for a later annotation
- Sample: pig spleen; SPF white pigs; mock-inoculated control or oral Toxoplasma gondii PYS
  (ToxoDB#9), 1000 oocysts; 6 or 18 days post infection; two pooled replicates per condition.
  The paper states 24 pigs in eight groups of 3.
- Runs: named A_<n>.wiff (with .wiff.scan). The paper states 20 SCX fractions. Only the first member of
  each archive was listed (A_1, A_13, A_17, A_20, A_6), so the full member list still needs checking.
- Instrument: TripleTOF 5600 (A_1.wiff names the component "TripleTOF 5600+"); nanospray.
- Search (F001313.dat, job title 5_spleen): trypsin; fixed Carbamidomethyl (C), iTRAQ8plex N-term and K;
  variable Oxidation (M), Gln->pyro-Glu (N-term Q), iTRAQ8plex (Y); precursor 0.05 Da, fragment 0.1 Da.
- The search database in the .dat is ncbi_sus_scrofa; the paper and PRIDE say Uniprot.
