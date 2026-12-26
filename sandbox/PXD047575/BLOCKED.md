# PXD047575: BLOCKED

Reason: the sample identity of 11 of the 13 raw files cannot be established from public sources. Writing the SDRF would need invented genotype, treatment and replicate values.

## What was checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD047575 (13 raw files, 1 per sample, no fractions, no labels; MaxQuant 1.6.10.0 label-free search, mqpar.xml/parameters.txt/proteinGroups.txt deposited).
- Paper (Europe PMC PMC12313529, doi:10.1038/s41564-025-02068-7): full text and supplementary tables 1-8 (PMC OA bucket files MOESM4-11). The paper states that PXD047575 is "validation of knockouts" and describes the sgRNA lines (pooled sgRNA for MPP8 and ZNF280D, a single sgRNA for NPHP4, empty vector for the NTC cells) and an MS depletion check, but the MS-validation methods describe MPP8 vs NTC in triplicate. That is the separate dataset PXD047393.
- Zenodo code record 10.5281/zenodo.15647702 (innatelab/vzv v1.0.0): only the MPP8-KO analysis scripts (PXD047393). No run list or design file for PXD047575.
- Supplementary Table S8 lists TYK2 sgRNAs only as oligonucleotides. TYK2 knockout lines are not described anywhere in the paper.

## Open points that block the mapping
1. The run-name tokens `_P_01` and `_S_01` (two runs per gene for MPP8, NPHP4, TYK2, ZNF280D) are not defined anywhere public. "P = pooled sgRNA / S = single sgRNA" is a guess, and it is contradicted for NPHP4, whose paper line uses a single sgRNA.
2. The four `293T_<gene>` runs are described by PRIDE only as "HEK 293T cells transfected for the individual proteins ... used for matching purpose". The construct (tag, vector, which protein) is not stated.
3. TYK2 has no knockout description in the paper.
4. There is no replicate: every run is a different, undescribed preparation (n=1 per condition), and there is no design table.

## What would unblock it
A run-to-sample table from the authors (definition of P/S, the 293T constructs, the TYK2 knockout) or a methods statement for this dataset. The contact is the PRIDE submitter, Virginie Girault (TUM Institute of Virology), or the lab PI, Andreas Pichlmair.
