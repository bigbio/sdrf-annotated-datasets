# PXD010081 - BLOCKED (sample-to-file map not established)

Reason: no source that could be read says which condition (cell source, normal or confluence, FA-SAT RNA pull-down or bead-only negative control) each of sample1 to sample6 is, or what the pool runs contain beyond "all the samples were combined".
Unblock: the submitter's sample sheet, or the article's supplementary files (MOESM1 xlsx, MOESM2 docx) if they state the sample1 to sample6 assignment.

## Dataset
"FA-SAT ncRNA interactome" (PRIDE). TripleTOF 5600, short GeLC-SWATH. Deposited runs (each a .wiff and .wiff.scan pair):
- IDA: sample1 to sample6, 3 gel fractions each (18 runs)
- SWATH: sample1 to sample6 (6 runs)
- SWATH: pool_1 to pool_4 (4 runs)

## What is established
- PRIDE protocol: three fractions per sample in IDA; the fractions of a sample are combined for quantification; 4 technical replicates of the combined samples in SWATH mode; GFP spike of 2 ug per sample; negative controls are samples without the FA-SAT sequence and were left out of the spectral library.
- Article, read through the PMC web page: FA-SAT RNA pull-down from Felis catus primary cell extracts under normal proliferative and confluence conditions; negative controls are beads without the RNA; the pull-down was performed once (n = 1). HeLa cells are used in other experiments.
- PRIDE lists Felis silvestris, Homo sapiens and Bos taurus as organisms; the search database also holds E. coli.
- The SWATH .wiff headers give the file name, sample name (same as the file stem), acquisition method and date, but no condition. The string "FCA" also occurs in each of the six SWATH sample files.
- The column headers of the deposited FDR and peak-area tables name runs by file name only.

## Why blocked
- Two conditions with their bead-only controls would give four samples, but six are deposited. The two extra samples are not explained by anything read.
- Assigning conditions from run order, acquisition order or protein abundance would invent sample metadata.
- The supplementary files could not be downloaded: Europe PMC reports the article is not open access, the publisher returned HTTP 503, and PMC served a download interstitial instead of the file.

## Not read
The supplementary files, the 1.2 GB ProteinPilot .group file and the MGF peak list. Also, IDA headers were checked for one run only.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD010081
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11104958/ (PMID 31346634, DOI 10.1007/s00018-019-03234-x)

No SDRF or provenance record was produced.
