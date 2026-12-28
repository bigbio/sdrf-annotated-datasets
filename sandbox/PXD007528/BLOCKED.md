# PXD007528 - BLOCKED (no TMT channel map for 24 runs)

## What is established
- Deposit: 169 raw files. 145 are label-free (shotgun DDA or PRM); 24 (`*_RDTMT*.raw`) are a TMT 6-plex protein quantification: two 6-plex experiments x 12 high-pH fractions.
- `Run_Overview.xlsx` in the deposit assigns every run to a sample group; for the TMT runs it gives only replicate and fraction ("TMT 0-8h, repliacte 1/2"), not the channel of each time point (0, 0.5, 1, 2, 4, 8 h). The supplementary methods and tables of the paper do not give it either. The main article is not open access and was not read.
- Raw file headers label the two TMT sets "rep2" and "rep3", while the overview file calls them replicate 1 and 2.
- Label-free drafts for the 145 other runs are provided (`PXD007528-*.draft.sdrf.tsv`; timecourse-dda 77 rows, validation-prm 39, human-dda 16, human-prm 13). All four pass `parse_sdrf validate-sdrf`. They are not finished files: `sdrf-tools rules` reports a `label` blocker on each (the PRIDE record states TMT, and the TMT runs are absent) and an `organism-part` blocker on the two human files. They have no claim-level evidence manifest or provenance record and have had no independent review.

## Findings that a curator should keep
- Instrument follows the raw headers, not the overview sheet names: `20141027-103415_*_RD1` were acquired on a Q Exactive HF and `001_RD1`..`018_RD1` on an Orbitrap Elite (the two "+PO4ase" tabs are swapped).
- Raw header sample comments give replicate and time point for the 72 time-course runs, matching the overview file.
- Orbitrap Elite spike-in runs: the overview amounts for A15-12004..12006 disagree with the header sample names; the drafts follow the header order, which matches supplementary Table S4 (0.2, 0.8, 2 ug in each background).
- Human material: the overview file and headers say HEK, the supplementary methods describe HeLa S3 only. No cell line or organism part is assigned in the drafts.
- Headers of A14-02194..02196 carry sample names (`UreaGua_*`, `TG1`) and a project title about Pseudomonas; the overview file calls them standard whole cell digest of the HEK test. Their organism should be confirmed.
- Heavy Lys/Arg modifications are stated as searched for SID-PRM only; for the spike-in runs they are inferred from the heavy-peptide method names.
- Fragment tolerance and modifications for the beta-elimination runs come from the phosphoproteomics search settings and supplementary Table S10; no parameter file for that search is deposited.
- The mzIdentML files record Trypsin/P, the methods text says no cleavage before proline; the drafts follow the search output.

Reason: the channel-to-time-point assignment of the two TMT 6-plex experiments is not in the deposit or in the open supplementary material, so the TMT runs cannot be annotated and the dataset cannot be completed without inventing a channel map.

Unblock: the submitter (or the main article, if it states it) provides the TMT channel used for each time point in each of the two 6-plex experiments. A curator then adds a TMT SDRF, resolves the HEK/HeLa question and finishes the label-free drafts.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD007528
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/11/PXD007528/Run_Overview.xlsx
- https://doi.org/10.1021/acs.jproteome.8b00812 (PMID 30387612)
- https://figshare.com/articles/journal_contribution/7324076 (supplementary methods)
- https://figshare.com/articles/dataset/7324073 (supplementary tables)
