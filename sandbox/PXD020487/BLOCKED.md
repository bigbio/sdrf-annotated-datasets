# PXD020487: blocked

Reason: no-sample-map. No source read gives which of the 24 pooled semen extracellular vesicle samples (s1-s24) belongs to which of the four study groups (HIV-COC-, HIV-COC+, HIV+COC-, HIV+COC+).

Unblock: the submitter gives the group of each sample s1-s24, or a person downloads Table S1 / Supplemental Data1 of PMC9134786 (doi:10.1007/s00018-021-04068-2) in a browser and they name the group of each S1-S24.

## What is established

- Paper: PMID 34936021. 48 seminal plasma donors, 12 per group, pooled in pairs into 6 pools per group (24 pools).
- Deposit: 24 zip archives (s1-s24) and one PEAKS protein table. The archives opened each hold 10 RAW files (MudPIT steps 1-10).
- Raw headers read (s1, s7, s13, s19, s24): LTQ Orbitrap XL, CID at 35 NCE, MS1 FTMS 300-2000. No group in the sequence information.
- The 17 archive listings read all carry "HIV+Coc" in the internal file names. The study has only 12 HIV+ samples, so this is a project label and not a group.

## Public sources checked

- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD020487 (record and file list)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/06/PXD020487/All_proteins_12-20-2019.csv (columns S1-S24, no group labels)
- https://pmc-oa-opendata.s3.amazonaws.com/PMC9134786.1/PMC9134786.1.txt (author manuscript text; no s1-s24 to group table; supplements not in this set)
- Europe PMC fullTextXML and supplementaryFiles for PMC9134786: refused as not open access
- BioStudies S-EPMC9134786: not found
- PMC supplement link for Table S1: answered with an interstitial download page, not the file; not bypassed
- Publisher article and supplement links (link.springer.com, static-content.springer.com): HTTP 503
- PMID 31676584 is the earlier study (PXD013033) and does not cover these samples
