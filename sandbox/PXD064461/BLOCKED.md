# PXD064461 - BLOCKED (biological replicate identity of the paired runs cannot be established)

Reason: the 48 raw files come in pairs per fraction and circadian time (01/02 in the nuclear runs, _1/_2 in the 20240729 runs) and no source read says whether the two members are different mice or repeat preparations or injections of one sample, so source names and biological replicates cannot be assigned.
Unblock: the Methods section or figure legends of Otobe et al. (Mol Cell 2026), or the submitter, stating for the whole-liver and nuclear-supernatant time courses how many mice were used per time point and which files belong to which mouse; also which mouse strain, sex and age.

## What is established
- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD064461 (partial submission; Mus musculus; liver; Orbitrap Astral; trypsin).
- Publication: PMID 41519126, doi:10.1016/j.molcel.2025.12.020.
- 48 raw files and 4 DIA-NN .quant files. File names give four sets of 12 (six time points CT2 to CT22, two files each): nuclear total (20231130, DIA), nuclear phospho (20231201, DDA), liver total (20240729), liver phospho (20240729). The acquisition mode of the 20240729 files is not in their names; raw headers were not read.
- PRIDE protocol: carbamidomethyl (C) fixed, oxidation (M), phospho (S,T) and protein N-terminal acetyl variable, 10 ppm and 0.02 Da for the DDA search; DIA-NN 1.9 for DIA.
- Constant darkness and sampling every 4 h at six time points: https://www.igakuken.or.jp/topics/2026/0110.html

## Why blocked
- The PRIDE record says nothing about animals or replicates.
- The supplement (mmc1) states "Two biological replicates are shown" only for the nuclear pellet time course, which is not in this deposit (Figure S4a). Other liver panels say "individual experiments". It also states three biological replicates for embryonic tissues. https://ars.els-cdn.com/content/image/1-s2.0-S1097276525010196-mmc1.pdf
- The article full text could not be read (publisher page returned HTTP 403; not in Europe PMC).
- The atlas website (https://chronoproteinology.org/circadian_atlas, Liver category) lists two values per time point. In a check of about 40 genes, the two nuclear-supernatant values differed by a median of 1.6 percent, against 8.6 percent for liver total and 19 percent for nuclear pellet. This does not show what the pairs are, but it gives no ground to assume that the nuclear-supernatant pairs are separate animals. Which raw files the website values come from is not stated.
- File suffixes alone do not establish biological replicates.

No SDRF or provenance record was produced.
