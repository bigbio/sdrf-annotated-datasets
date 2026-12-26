# PXD053819 - BLOCKED

**Project:** ACKR3 degradation by the scutellarein derivative TBS6b in hepatocellular carcinoma (HCCLM3 cells,
1 uM TBS6b for 48 h vs control; TMT; Orbitrap Eclipse with FAIMS).
**Publication:** https://doi.org/10.1016/j.bioorg.2025.109073 (PMID 41075613).

## What the deposit contains
- 10 raw files, `TEclipse_FAIMS_TMT_F1.raw` to `TEclipse_FAIMS_TMT_F10.raw`.
- `Result.zip` with `Protein identification.xlsx` and `Protein quantitative.xlsx`. Both report six sample
  columns, `C1`, `C2`, `C3`, `T1`, `T2`, `T3`, without reporter channels.
- No Proteome Discoverer study file, design table or sample sheet.

## Why no SDRF is proposed
The six samples are named, but nothing that could be read states which TMT channel carries which of them.
Writing the usual order (126 onwards = C1, C2, C3, T1, T2, T3) would be an assumption. The TMT kit (6-plex or
a subset of a larger set) is also not stated: the PRIDE protocol says only "TMT reagent", and the PRIDE PTM
list names a TMT6plex residue.

## Sources tried
- PRIDE project record, protocols and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD053819
- Both workbooks in `Result.zip` (column headers and workbook properties): no channel labels.
- The first 3 MB of `TEclipse_FAIMS_TMT_F1.raw` (method and sequence strings): no channel or sample assignment.
- Europe PMC record of the publication: abstract only, not open access, no supplementary files listed.
  The publisher page, Unpaywall and NCBI E-utilities were not reachable under the session network policy.

## What would unblock it
The TMT kit and the channel-to-sample table (channel -> C1, C2, C3, T1, T2, T3), from the authors, the article's
methods or supplement, or a Proteome Discoverer study definition.
