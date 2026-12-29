# PXD060168 - BLOCKED (biological vs technical status of the aged-muscle replicates is not stated)

## What is established
- Study: Sin et al., Anal Chem 2025, PMID 40296250, PMC12410100, doi 10.1021/acs.analchem.5c00660. Label-free DDA of hydrazide-enriched, D3-methoxyamine-eluted tryptic peptides. 31 raw files.
- Human: HEK293T (ATCC CRL-3216), 8 high-pH fractions (20230825_293T_fxn01_01 to fxn08_01); HCT116 (ATCC CCL-247), 8 fractions (20230624_HCT_frac1 to frac8); one 293T histone extract run (20240705_alKhistone_D3methoxy_01).
- Mouse quadriceps: 4 step-elution fractions (8, 16, 23, 75 percent acetonitrile) for each of two samples, F and M. Acquisition paths in the raw headers name the F run "Fulllength" and the M run "microdystro" (8 percent fraction of each read). The supplement says mdx and C57BL/10J mice reconstituted by transgenesis with therapeutic dystrophin molecules, male, 3 to 4 months. So F and M denote dystrophin constructs, not sex.
- Mouse gastrocnemius: C57BL/6, 5 months (5M_pulldown_rep01-03) and 22 months (22M_pulldown_rep01-03). Sex is not stated for these mice.
- Instrument: Orbitrap Fusion Lumos (raw headers of the files read, and the supplement). The PRIDE record says Orbitrap Fusion.
- Search: MaxQuant 2.2.0.0, Trypsin/P per summary.txt, carbamidomethyl C fixed (not in the histone search), Oxidation M and protein N-terminal acetyl variable, D3-methoxyamine allysine variable; separate re-searches for the Pro- and Arg-derived semialdehyde adducts; acetyl K for histones. Precursor 4.5 ppm, fragment 0.5 Da (ion trap), HCD 35 percent.

## Why it is blocked
Reason: the six gastrocnemius runs are named pulldown_rep01-03 per age. Neither the paper, the supplement (text and tables S1-S8), the PRIDE record, the MaxQuant summary/parameters nor the raw header text inspected says whether these are three mice, three enrichments of one lysate or pool, or repeat injections. SDRF needs this to assign source names: distinct names assert three biological samples, a shared name asserts one. A run suffix alone does not establish either.

Unblock: the submitter or corresponding author states, for 5M and 22M rep01-03, whether each is a different mouse, a separate enrichment of one (pooled) lysate, or a re-injection, and the sex of these mice. Everything else needed for an SDRF is available.

## Smaller open points for the eventual annotation
- Number of mice behind each quadriceps sample and each cell-line preparation is not stated.
- The histone run was acquired under the name lighthyallylK_D3methoxy_01; the paper compares H3- and D3-methoxyamine elution, so check whether this run holds light and heavy eluates.
- Background strain of each dystrophin-transgenic quadriceps sample is stated only jointly (mdx and C57BL/10J).

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD060168
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12410100/
- ACS supplement: https://acs.figshare.com/articles/journal_contribution/28888851 and tables https://acs.figshare.com/articles/dataset/28888854
- Deposited txt_alK_mouse.zip, txt_alK_human.zip, txt_histones_alK_human_293T.zip (summary.txt, parameters.txt)
