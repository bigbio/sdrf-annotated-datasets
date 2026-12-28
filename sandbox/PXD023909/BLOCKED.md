# PXD023909 - BLOCKED

Reason: no TMT6 channel-to-sample map is published or deposited.
Unblock: the submitters provide which channel (126-131) holds which pooled plasma sample in file sets A, B and C.

## Study
Human plasma exosomes, brown adipose tissue activation (Leow et al. 2022, PMC9142831). Six pools of 3-5 subjects:
pre- and post-cold, pre- and post-capsinoids, hyperthyroid and euthyroid. 45 raw files
(190406_Leow_TMT6_{A,B,C}_01..15.raw). The paper says each sample was run three times.

## Checked
- PRIDE project record and file list: no design file or channel table.
- Paper full text: no channel assignment; no supplementary material listed in the XML.
- Deposited 190406_Leow_TMT6_ABC.msf (Proteome Discoverer 2.1): TMTe 6plex on three file sets; sample names are
  defaults ("<file set> - [126]" ... "[131]"), 126 typed Control, no study factors.
- Raw file headers (fraction 01 of A, B, C): no sample labels.

The order in which the paper lists the pools is not a channel map and was not used.

## Search settings seen in the .msf (for a later annotation)
Trypsin, 2 missed cleavages; 10 ppm precursor, 0.02 Da fragment; fixed Carbamidomethyl (C), TMT6plex (peptide
N-term); variable TMT6plex (H, K, S, T), Oxidation (M), Phospho (S, T, Y).
