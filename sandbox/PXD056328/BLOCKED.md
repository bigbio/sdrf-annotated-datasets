# PXD056328 - BLOCKED (duplicate of the already annotated PXD045185)

## What is established

- PXD056328 (submitted 2024-09-27) and PXD045185 (submitted 2023-09-07) carry the same title and belong to the same study (PMID 40113792, doi:10.1038/s41467-025-57733-6), whose data availability statement cites both accessions. The PXD056328 record links PXD045185.
- All 6 raw files of PXD056328 have the same names and byte sizes as files in PXD045185. The first, middle and last 1 MiB of each pair are byte-identical (full files were not downloaded): 4038_MM_LO-02.raw, JC15_1_020323.raw, JC15_2_020323.raw, JC15_3_020323.raw, LO_03.raw, xlinking_LO05.raw.
- All 5 FASTA files have the SHA-1 checksums that PRIDE lists for PXD045185.
- PXD045185 additionally holds JC15_4_020323.raw. PXD056328 adds no raw file of its own; its search exports (XlinkX_*.xlsx) are named differently from those of PXD045185.
- PXD045185 is annotated in the community repository (datasets/PXD045185/PXD045185.sdrf.tsv), covering these 6 runs and JC15_4_020323.

## Observations for a curator (not acted on)

- Record metadata disagree with each other. The PXD056328 record lists Orbitrap Fusion Lumos, its sample processing text describes an AB Sciex TripleTOF 5600, and the paper states Orbitrap Exploris 240. The raw headers name Orbitrap Fusion Lumos for 4038_MM_LO-02.raw and Orbitrap Exploris 240 for the other five, which is what the existing PXD045185 SDRF has.
- The existing PXD045185 SDRF gives iodoacetamide as alkylation reagent; the paper's Methods state chloroacetamide (the PRIDE protocol text says iodoacetamide). It may be worth a separate check.

Reason: duplicate deposit; the same runs are already annotated under PXD045185.

Unblock: nothing is needed for reuse; use the PXD045185 annotation. A separate PXD056328 SDRF would only be warranted if a curator decides the re-deposit must be annotated in its own right.

## Public evidence

- https://www.ebi.ac.uk/pride/archive/projects/PXD056328
- https://www.ebi.ac.uk/pride/archive/projects/PXD045185
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/01/PXD056328/
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/12/PXD045185/
- https://europepmc.org/article/PMC/PMC11926245
- https://github.com/bigbio/sdrf-annotated-datasets/tree/main/datasets/PXD045185
