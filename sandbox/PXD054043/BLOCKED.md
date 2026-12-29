# PXD054043 - BLOCKED

Reason: 68 of 106 runs are two-channel isotopic chemical-tag runs (light = compound, heavy = DMSO). `sdrf-tools build` allows two rows per run only for TMT, iTRAQ or SILAC labels, so the truthful light/heavy stable isotope label terms are refused.
Unblock: add PRIDE:0000207 (light) and PRIDE:0000205 (heavy stable isotope label) as channel labels in `sdrf-tools build`, rebuild from samples.tsv, technical.tsv and runs.tsv, then validate and review.

The sample map is public and complete at run level:
- Table S8 (mmc8.xlsx) assigns all 106 raw files to experiments.
- The paper states heavy biotin azide for DMSO and light for compound.
- Deposited pepXML headers give the light/heavy, sCIP and TEV masses.
- Table S4 gives the runs of the digest-scaling series; matching scan numbers and peptides between Table S5 and the AT-JD pepXML places AT-JD-1..3 in workflow v1.0 and 4..6 in v2.0.
- Table S6 names E1 as BEH-1-(Sa) and E2 as BEH-1-(Ra).

Sources: https://www.ebi.ac.uk/pride/archive/projects/PXD054043 and https://europepmc.org/articles/PMC12529508
