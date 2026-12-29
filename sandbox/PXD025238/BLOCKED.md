# PXD025238: blocked

Reason: no-channel-map. No source read states which sample is in which TMT reagent channel, so the proteome and phosphopeptide SDRFs cannot be published. The histone SDRF also fails a corpus rule.
Unblock: the authors supply the TMT10plex channel-to-sample table (all ten channels, for both the lysate and phosphopeptide sets), or the MaxQuant parameters and label annotation that define the reporter indices; for the histone file, a maintainer accepts the label-rule exception or the rule learns mixed deposits.

## What is stated
- The authors' sheet (ByrumLab/PTMViz, Data/Alternative Data/PTM/TNBC_protein_metadata.xlsx, columns file.name / CustomID) assigns MaxQuant column names, not TMT channels, to samples: 'Reporter intensity corrected 0' MCF10A.1, '1' MCF10A.3, '2' MCF10A.4, '3' MDA231.1, '4' MDA231.2, '5' MDA231.3, '6' HCC1937.1, '7' HCC1937.7, '8' HCC1937.8.
- Reading index 0-8 as TMT126 to TMT130C assumes MaxQuant's default label order. No deposited or published file confirms it.
- Nothing states the content of the tenth channel.
- The sheet covers protein data only; nothing gives a phosphopeptide channel table.
- The NIGMS learning module (PMID 39041914, Table 1) lists sample names and TMT batch, not channels.

## Histone runs
Nine label-free runs map to cell line and replicate by file name, with biological triplicates stated in the paper. A partial SDRF (PXD025238-histone.sdrf.tsv) is provided for sandbox use. `sdrf-tools rules` reports a label blocker because the project record names TMT, so it cannot go to datasets/ as it stands.

## Sources tried
PRIDE record and file list; paper (PMID 34142686); its supplements (PMC returned a bot-check page; Europe PMC: not open access); PMID 39041914; GitHub ByrumLab/PTMViz and NIGMS/Proteome-Quantification; deposited mzIdentML search protocols; raw-file headers (method text of the TMT runs not read).
