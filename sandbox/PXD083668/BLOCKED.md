# PXD083668 - BLOCKED (no TMT channel-to-animal map)

Reason: no public source says which TMT10plex channel holds which animal, which DMI group, or which pooled control, in either of the two plexes.

## Established
- Study: liver phosphoproteome of finishing Angus steers (Bos taurus) with high vs low dry matter intake, 8 animals per group; biopsies taken 2 days before the intake trial (PMID 42853105, doi:10.1093/jas/skag325, PMC13783328).
- Design: two TMT10plex sets (Red = plex 1, Yellow = plex 2, from the file paths in the deposited submission file), each with 4 high and 4 low animals. Two pooled controls were prepared (pooled low-DMI and pooled high-DMI peptides); ten channels per plex would fit 8 animals plus these 2 pools.
- Files: 26 raw files, 13 pooled HPLC fractions (A-M) per plex; summary.txt assigns A-M to fractions 1-13. This file-to-plex-to-fraction map is complete.
- Search settings (deposited parameters.txt and summary.txt): MaxQuant 2.0.3.0; Trypsin/P (wet lab: Trypsin/Lys-C); fixed Carbamidomethyl (C); variable Oxidation (M), Acetyl (Protein N-term), Deamidation (NQ), Gln->pyro-Glu, Phospho (ST); fragment tolerance 20 ppm (FTMS) and 0.5 Da (ITMS).
- Instrument: Orbitrap Fusion; SPS-MS3, CID 35% for MS2 and HCD 55% for MS3 (supplementary Table S3).
- Disagreements: the paper gives MaxQuant 2.2.0.0 and Phospho(STY), the deposited output gives 2.0.3.0 and Phospho (ST). The deposited submission file lists cell type "B cell" for a liver tissue study.

## Sources checked for a channel map
PRIDE record and file list; deposited submission file, parameters.txt, summary.txt and the column headers of the MaxQuant tables (channels appear only as numbers 1-10 per plex); the first 2 MB of one raw file per plex (no sample names found); article full text; supplementary document (Tables S1-S4); web, Zenodo and figshare searches for a thesis or design file. The SHAREOK repository search returned HTTP 403 and was not read.

Reporter intensities were not used to guess pool channels or group membership. Table 1 of the paper gives group means only, so per-animal identity is not published either.

Unblock: the submitter provides, for each plex (Red, Yellow), the sample in each of the ten TMT channels (animal identifier and DMI group, or which pooled control).

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD083668
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/10/PXD083668/
- https://europepmc.org/article/PMC/PMC13783328
- https://doi.org/10.1093/jas/skag325
