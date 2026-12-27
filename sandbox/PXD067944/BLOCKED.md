# PXD067944: BLOCKED

## Reason
The data are TMT10plex, and no public source read says which sample is in which reporter channel. All 36 raw files are left unannotated; no SDRF, evidence manifest or provenance record was written.

## Established
- Publication: Moon et al., Plant Cell Reports 2025, PMID 41385001, doi:10.1007/s00299-025-03687-4. Preprint: doi:10.21203/rs.3.rs-7666725/v1.
- Oryza sativa root hairs. The proteomics compares OsPUB36 overexpression lines with WT (preprint Results). Supplementary Table S4 names the groups DJ and Pub36, three value columns each.
- TMT10plex labeling, trypsin, FASP, basic-pH RP pre-fractionation, Q Exactive, MaxQuant 1.6.2.6 (PRIDE record, deposited mqpar.xml).
- mqpar.xml assigns BNU_TMT_K<n>_0<r>[_1].raw to fraction n (1-12) and experiment "K_TMT_rep <r>" (1-3).

## Sources checked for the channel map
- PRIDE record and file list: 36 raw files and mqpar.xml only.
- mqpar.xml: lists the TMT10plex labels, no sample names, no reference channel.
- Europe PMC: abstract only, no PMCID, no open access, no supplementary files.
- Research Square preprint text and its supplementary workbook (Tables S1-S4): no channel assignment. Figure images and supplementary figure files were not inspected.
- Springer article page and guessed supplement file URLs: HTTP 503 on each attempt, so the published version and its supplement were not read.
- No code or data repository other than PRIDE was found in the preprint's Data availability statement.

## Also unresolved
- Which channels hold DJ and Pub36 samples, what the other four channels hold (the text mentions internal reference scaling, but names no reference channel), and whether the layout is the same in all three experiments.
- Whether "rep 1-3" are three independently prepared TMT sets (biological replicates) or repeated injections of one set.
- Which overexpression line was used for proteomics (OE-3 is stated for other assays).

## What would unblock it
A table from the authors (or in the published supplement) giving, for each of the three experiments, the sample in each of the 10 channels (genotype/line, biological replicate, pooled or empty), and whether the three experiments are separate preparations.
