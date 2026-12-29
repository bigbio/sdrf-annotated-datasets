# PXD060914 - BLOCKED (incomplete: 11 of 27 runs rest on an inferred mapping)

## Reason
No public source names the raw file of any gel band. `PXD060914-gelbands.sdrf.tsv` assigns the 5 timsTOF gel runs to the single-tag StrepTactin/SEC preparation and the 6 Orbitrap Eclipse runs to the tandem StrepTactin and FLAG preparation from the proteins identified in each run and the labels in Supplementary Fig. 1A and 1D. The Methods describe two sets of 5 bands, but 6 Eclipse runs are deposited. This is an inference, not a stated sample-file mapping.

## The other 16 runs
`PXD060914.sdrf.tsv` (DIA pulldown) takes its run-to-group map from the sample sheet in the deposited MS-DAP output. It passed independent agent review with a minor omission only (`comment[technical replicate]`). It is held here only because the dataset is incomplete without the gel runs.

## What would unblock it
The authors naming the preparation and band of each of the 11 gel runs, or a maintainer accepting the inference. Then both SDRFs and their records can move to `datasets/PXD060914/`.

## State of the files
Both SDRFs pass `parse_sdrf validate-sdrf` with warnings and passed one independent agent review. Public evidence: https://www.ebi.ac.uk/pride/archive/projects/PXD060914 and https://doi.org/10.1038/s41467-025-65357-z
