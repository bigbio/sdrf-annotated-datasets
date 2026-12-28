# PXD066092 - BLOCKED (TMT part only)

**Project:** TET1 Functions as a Tumor Suppressor in Lung Adenocarcinoma Through Epigenetic Remodeling and Immune Modulation
**Publication:** doi:10.1186/s13072-025-00617-2 (PMID 40790761)
**Reason:** no source states the TMT6plex channel map of the global proteomics runs (TET1 overexpression: 17 fractions; TET1 knockout: 16 fractions).

The six targeted PRM sample runs of this deposit are annotated in `datasets/PXD066092/`.

## What was checked

- PRIDE record and file list, paper full text and supplementary document
- Both FragPipe logs: the TMT annotation files name the channels only `sample-01` to `sample-06`

## State of the draft

`PXD066092-tmt.sdrf.tsv` assigns `sample-01..03` to the control or wild-type arm and `sample-04..06` to TET1 overexpression or knockout, and numbers replicates by channel order. The arms were inferred from the abundance of marker proteins in the deposited tables and the replicate numbers have no source. Do not use it as annotation.

Supporting but not sufficient: in both deposited `*_abundance_gene_MD_imputated.csv` tables, `Log2_Ratio` equals log2(mean of `sample04`-`06` / mean of `sample01`-`03`) in every row, so the submitters grouped the channels this way. This does not state which group is which arm, and it gives no replicate numbers.

## What would unblock it

The submitters' (or a publication's) table of TMT channel to condition and replicate.
