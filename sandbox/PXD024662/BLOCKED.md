# PXD024662: BLOCKED

Reason: no source states the PKA-stimulation status of Kir21WT_TDP_1.baf and Kir21WT_TDP_2.baf, or maps any deposited file to a sample or replicate. Methods/protocol describe PKA stimulation of the cells, but paper Figure 3A includes an unstimulated WT comparison.
Unblock: submitter provides a file-to-sample table for all 17 files (genotype, PKA stimulation, enzyme, preparation, injection).

## Checked
- PRIDE record and file list (17 data files: 9 .baf top-down, 8 .tdf bottom-up; 3 result tables)
- Paper (PMC9478564, author manuscript via NCBI efetch)
- Supplement PDF and three MaxQuant spreadsheets (ACS figshare), and the three spreadsheets deposited in PRIDE
- Europe PMC supplementaryFiles refused (not open access); PMC supplement links returned a web page instead of the PDF, so figshare was used

## Not checked
- Raw-file headers inside the deposited .baf/.tdf files (large). They might link the .tdf files to the raw names in the search tables, but are not expected to state the PKA treatment.

## What the sources do support (for a later annotation)
- Homo sapiens HEK293 cells stably expressing MYC-tagged Kir2.1, WT or S425A; MYC affinity enrichment
- Top-down: maXis II ETD (CAD, ETD). Bottom-up: timsTOF Pro, PASEF, trypsin or Asp-N; top-down and bottom-up would be separate SDRF files
- Bottom-up search (MaxQuant 1.6.17.0): carbamidomethyl (C) fixed; oxidation (M), protein N-term acetyl, phospho (STY) variable; 2 missed cleavages
