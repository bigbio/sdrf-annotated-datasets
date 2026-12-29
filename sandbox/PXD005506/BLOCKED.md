# PXD005506: not ready for datasets/

The text below is the annotating agent's report.

# PXD005506 - BLOCKED (no SDRF built)

HipSci proteomics batch 1 (PT7062): 6 human iPSC lines from 3 donors, TMT 6-plex, 72 raw files = 3 analyses x 24 fractions (Kilpinen et al. 2017, PMID 28489815, PMC5524171).

## Why blocked
The channel-to-cell-line map is not established.
- The deposited hipsci.proteomics.TMT_batch_1_sample_index.20161202.tsv lists the six lines (HPSI0114i-eipl_2, HPSI0215i-oilg_1, HPSI0215i-oilg_3, HPSI0914i-suop_2, HPSI0914i-suop_5, HPSI0114i-eipl_1) with donor metadata, but has no TMT channel column. Row order as channel order would be a guess.
- The MaxQuant evidence.txt of the DDA analysis labels reporters only "Reporter intensity 0-5", with Experiment = PT7062.
- The paper methods and supplementary tables give no channel layout.
- PXD063953, a later reanalysis of HipSci data, lists pdResult files for other batches only (no PT7062).

## Sources read
PRIDE record and file list; paper full text; supplementary spreadsheets and PDFs (searched for PT7062/TMT/channel); sample index TSV; summary.txt, mzRange.txt and the evidence.txt header streamed from the third (fusion_DDA) MaxQuant archive.
Not read: the other two MaxQuant archives, and proteinGroups.txt or mqpar.xml (if present) later in the streamed archive.

## What would unblock
The TMT channel of each of the six lines in PT7062 (from HipSci or the authors). Everything else needed (donor metadata, fraction numbering from summary.txt) is available.
