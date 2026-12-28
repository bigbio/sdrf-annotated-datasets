# PXD027324 - BLOCKED (no TMT channel-to-mouse map)

Mouse (Mus musculus, female C57BL/6JRj, 8-10 weeks) EDTA plasma from five standard-housed (STD) and five 4-day running (4d RUN) mice, depleted, trypsin digested, TMT10plex labelled, SCX fractionated into 10 fractions and measured on an Orbitrap Velos by Proteome Sciences (Leiter et al. 2019, Stem Cell Reports, PMID 30905740). The deposit holds 19 RAW files (fractions 01-10 plus "excl" runs; 14029-09excl.raw is absent although 14029-09excl.msf is deposited).

Reason: no source read says which of the reporter channels 126-131 carries an STD or a RUN mouse, or which individual mouse. The paper and Document S1 state only "five STD and 4d RUN mice each". The quantification method in 14029-01.msf names channels by reporter tag only, and the protein and PSM exports give ratios to 126 without sample names. The grouping was not inferred from the quantitative values or from channel order.

Unblock: from the submitter or authors, the channel-to-sample table of the TMT10plex (channel, mouse ID, STD or 4d RUN). The missing 14029-09excl.raw should also be uploaded, or its absence confirmed.

Checked: PRIDE record and file list; Europe PMC full text (PMC6450435); supplement Document S1 (publisher mmc1.pdf); deposited 14029_proteingroups.txt, 14029_psms.txt, Info.plist and 14029-01.msf (workflow and quantification method). The other msf files were not opened. The Europe PMC supplementaryFiles download did not complete; `sdrf-tools channel-evidence` timed out on a lookup.

Other notes for a later annotation: the PRIDE organism part (platelet) and experiment type (top-down) do not describe this deposit, which is bottom-up plasma; the platelet screen in the paper (another provider, Q Exactive HF) is not part of it.

https://www.ebi.ac.uk/pride/archive/projects/PXD027324
