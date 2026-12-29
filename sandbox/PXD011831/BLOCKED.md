# PXD011831: BLOCKED (iTRAQ 8-plex channel-to-sample map not published)

## Reason
The brain dataset is a single iTRAQ 8-plex set of eight pooled samples, fractionated into 20 runs
(B_1.wiff to B_20.wiff). No public source states which reporter (113, 114, 115, 116, 117, 118, 119, 121)
carries which pool. An SDRF needs that assignment on every row, so no SDRF was written. The order in
which the paper lists the groups is not a channel map and was not used as one.

## Searched
- PRIDE record and file list of PXD011831: no design or channel file.
- Paper full text (PMID 32260483, PMC7232346, doi 10.3390/microorganisms8040518): lists the eight
  groups and states 8-plex iTRAQ, gives no reporter assignment.
- Supplement from Europe PMC (Tables S1-S3, Files S1-S7): no reporter or channel names found.
  Figure 1 names the eight brain samples without reporters.
- Deposited Mascot result F001309.dat: method "iTRAQ 8plex", ratios defined generically as 114/113
  to 121/113, no sample names.
- Header of B_1.wiff: no channel or group names found.
- PRIDE descriptions of the sibling projects PXD011816, PXD011828, PXD011829, PXD011830: same protocol
  text, no channel map.
- The skill's `channel-evidence` command could not run (Europe PMC request timed out three times); the
  sources above were checked by hand.

## What would unblock it
The submitter or corresponding author, or the BGI-Shenzhen service report, giving the reporter for each of
6C_1, 6C_2, 18C_1, 18C_2, 6T_1, 6T_2, 18T_1, 18T_2 in the brain set. The sibling tissue projects need
the same information for their own sets.

## Established facts for a later annotation
- Samples (samples_partial.tsv): pig cerebral cortex; SPF white pigs; control or oral T. gondii PYS
  (ToxoDB#9) 1000 oocysts; 6 or 18 dpi; two pools per condition, 3 pigs per group per the paper
  (24 pigs in eight groups). Paper: equal protein amounts pooled within a group.
- Runs: 20 SCX fractions, B_1 to B_20 (names from the Mascot query titles), deposited inside
  Rawdata_1.tar.gz to Rawdata_5.tar.gz. Only the first members of Rawdata_1 were listed
  (B_1.wiff, B_1.wiff.scan); the content of each archive still needs listing.
- Instrument: TripleTOF 5600 (the B_1.wiff header reads TripleTOF 5600+); method file name
  S_iTRAQ_65min; nanospray.
- Search (F001309.dat, Mascot 2.3.02): trypsin (cleaves KR, not before P); fixed Carbamidomethyl (C),
  iTRAQ8plex N-term and K; variable Oxidation (M), Gln->pyro-Glu (N-term Q), iTRAQ8plex (Y);
  precursor tolerance 0.05 Da, fragment 0.1 Da.
- The search database in the .dat is ncbi_sus_scrofa, while the paper and PRIDE say Uniprot.
