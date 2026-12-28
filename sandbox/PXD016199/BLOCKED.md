Reason: no-channel-map. Five groups of 18 fractions (90 raw files); the plex 1 search reports six TMT reporter channels (30 channels in total if all five match) for 118 adults in three age groups. No source states the channel-to-sample or pooling design.
Unblock: Submitter provides the group and participant ID(s) for every run and channel (including pools and reference channels), the TMT kit, and per-participant age and sex.

Checked:
- PRIDE record and file list (90 raw files, five txt_7033TQ0N_PR.rar MaxQuant outputs; no design or sample sheet).
- Full text (PMC12876705) and its only supplement, mmc1.docx (Table S1 cohort summary, Tables S2-S4 protein ratios, figure legends; no design).
- txt_7033TQ01R1_PR.rar: parameters.txt, summary.txt (01_1 to 01_18, fractions 1-18, reporter ion MS2), proteinGroups.txt header (reporter intensity 0-5). The other four archives were not opened.

Notes for later annotation:
- Organism part is blood plasma; the PRIDE field "plasma cell" is wrong.
- Search: Trypsin/P, 2 missed cleavages, Carbamidomethyl (C) fixed, Oxidation (M) and Acetyl (Protein N-term) variable (the protocol prose omits acetylation). MaxQuant 1.5.2.8, Orbitrap Fusion Lumos.
