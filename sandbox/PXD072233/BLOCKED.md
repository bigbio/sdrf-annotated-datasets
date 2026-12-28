# PXD072233 - blocked (partial annotation)

**Reason:** The deposit holds 12 runs: anti-SUZ12 and control IgG immunoprecipitations from WT and EPOP knockout E14 mouse ES cells, three biological replicates each. No source says which of the six IgG runs (ECL1_1205082 to ECL1_1205087) are WT and which are EPOP knockout, so their genotype and biological replicate cannot be established.

**Unblock:** A run to sample table from the submitters for ECL1_1205076.raw to ECL1_1205087.raw, giving genotype, antibody and biological replicate (the IgG runs are the missing part).

## What the partial SDRF covers

PXD072233.sdrf.tsv holds only the six anti-SUZ12 runs. ECL1_1205076-078 are WT and ECL1_1205079-081 are EPOP knockout. This is inferred from the deposited iBAQ table, not stated by the submitters:

- Runs 076-081 have about 1e9 iBAQ for the bait SUZ12; runs 082-087 have 3e5 or less (IgG).
- EPOP (Q7TNS8, "C17orf96 homolog") has iBAQ 1.5e8 to 1.9e8 in 076-078 and about 1.1e7 in 079-081. Elongin B and C drop by 20-fold or more in the same runs.
- The article's source data for Supplementary Fig. 4 gives three WT and three knockout stoichiometry values per protein; they follow these two groups, though not to the last digit.

The IgG runs carry no such marker. Acquisition order and vial positions (GC8 to GD7) suggest 082-084 WT and 085-087 knockout, but order alone does not establish it, so it was not used.

## Checked

- PRIDE project and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD072233 (no experimental design or parameter file; one iBAQ workbook).
- iBAQ workbook: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/12/PXD072233/PCF-XL-7858--09--2024_iBAQ.xlsx (run numbers only).
- Raw file headers (first 256 KB) of all 12 runs: run name, instrument method and vial only. Start of one MGF file: no sample name.
- Article and supplements: https://doi.org/10.1038/s41467-025-68280-5 , https://europepmc.org/articles/PMC12901234 , https://pmc-oa-opendata.s3.amazonaws.com/ (PMC12901234.1). No run table was seen.

## Also not established

Variable and fixed modifications, search tolerances and the alkylation reagent are not deposited or reported.
