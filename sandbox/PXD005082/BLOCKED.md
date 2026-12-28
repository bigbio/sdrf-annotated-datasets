# PXD005082 BLOCKED

Reason: replicates-unknown. No source read states whether the three runs per group are biological replicates or repeat injections.
Unblock: a curator with access to Mol Cell 64:645 (PMID 27863225) checks the Figure 1 legend or statistics section, or the submitter confirms.

## Checked
- PRIDE record and file list: 6 raw files and MaxQuantOutput.tar.gz. No replicate statement.
- mqpar.xml, parameters.txt, summary.txt, proteinGroups.txt: one experiment per raw file (FLAG_1-3, PRC3_1-3).
- Supplement (public file links on ars.els-cdn.com, HTTP 200) mmc1 (figures and methods), mmc2 (Table S1), mmc3 (Table S2): triplicate columns, no statement of replicate type for the AP-MS.
- Main article: Europe PMC has the abstract only; publisher returned HTTP 403. No thesis found by web search.

## Established (usable once unblocked)
- PRC3_n = EPOP-3xFLAG IP (Table S1 mC17_n; iBAQ values match). FLAG_n = empty FLAG vector control line.
- Mouse E14TG2a ES cells, stably transfected. Whole-cell extract, anti-FLAG M2 IP, Lys-C + trypsin.
- LTQ Orbitrap Velos (PRIDE, protocol). Label free.
- MaxQuant 1.5.3.29: Carbamidomethyl (C) fixed; Oxidation (M), Acetyl (Protein N-term), GlyGly (K) variable; 4.5 ppm precursor main search; 0.5 Da ITMS fragment (confirm analyzer from raw headers).
- Template candidates: ms-proteomics, vertebrates, cell-lines.
- Note: this search included GlyGly (K) as a variable modification; do not copy settings from the sister study PXD005081.
