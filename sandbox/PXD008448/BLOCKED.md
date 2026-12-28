# PXD008448 - BLOCKED (infected/uninfected identity of the two groups is not stated in any accessible source)

## Established
- Human decidual immune cells, first trimester (8-10 weeks), from 105 voluntary abortion cases; cells split into a T. gondii RH infected (2 parasites per cell, 24 h) and an uninfected group; three repeated samples (PRIDE record).
- MS proteomics, Q Exactive; TMT reporter-ion MS2 quantification with six reporter channels; one MaxQuant 1.5.2.8 run over 18 fractions. The 18 RAW files are members of 7308TQ.zip (1.raw to 16.raw, 17_170613082217.raw, 18.raw) with fraction numbers 1-18 (txt.zip, summary.txt).
- Search settings (parameters.txt, summary.txt): Trypsin/P, 2 missed cleavages; Carbamidomethyl (C) fixed; Oxidation (M) and Acetyl (Protein N-term) variable; FTMS MS/MS tolerance 0.02 Da.
- The publication's supplement (mmc1.xls) gives per-protein values for samples A1, A2, A3, B1, B2, B3 and ratios B1/A1, B2/A2, B3/A3, B/A.
- Reporter intensity 0-5 of proteinGroups.txt correspond one-to-one to A1, A2, A3, B1, B2, B3. Check: 4087 proteins (3 or more razor+unique peptides), reporter values divided by channel median then by row mean, Pearson correlation with the supplement values. Matched pairs 0.89-0.95; the best non-matching pair is 0.82 (reporter 3 with A1, the paired sample).

## Missing
- No accessible source says whether group A or group B is the infected one. The supplement does not define A and B. The paper is closed access (no full text in Europe PMC, no open copy found; the publisher API returns metadata only).
- The labelling reagent and reporter masses (for example which TMT tag is reporter 0) are not stated in the accessible record.

## Indications, not used as evidence for the map
- Ratios are written B/A, which conventionally means B = treated (infected).
- A later open-access study by a related group (PMC10132691) reports lower C/EBP-beta in T. gondii-infected human decidual MDSCs; CEBPB is lower in B (B/A 0.759). This is another experiment on a cell subset. Other changed proteins do not settle the direction on biological grounds.

Reason: assigning infected and uninfected to the channels would rest on inference only; a swapped assignment would invert every result.

Unblock: a curator with journal access reads the Methods (TMT labelling) and Results of doi:10.1016/j.jprot.2018.07.011 for the meaning of A and B (or the tag given to each group), or the submitter states it. Then: reporter 0-2 = A replicates 1-3, reporter 3-5 = B replicates 1-3 (draft-channels.tsv).

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD008448
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/07/PXD008448/txt.zip
- https://doi.org/10.1016/j.jprot.2018.07.011 (PMID 30031066)
- https://ars.els-cdn.com/content/image/1-s2.0-S1874391918302896-mmc1.xls
- https://ars.els-cdn.com/content/image/1-s2.0-S1874391918302896-mmc2.xls
- https://europepmc.org/article/PMC/PMC10132691
