# PXD016277: BLOCKED

## Reason
The TMT10 channel-to-sample map (temperature, compound or metabolite, concentration, replicate per channel) cannot be established for any of the 108 runs. No source that could be read states it. No SDRF was built; filling channels would require invention.

## What is established
- 10 TMT10 sample sets, 108 raw files (inventory in PXD016277.run_inventory.tsv; matches the deposited file list exactly).
- Deposit mapping file "file_mapping_S9_fraction.txt": 6 sets (P0199454B to P0199504B), 8 fractions each, 48 runs.
- Deposit mapping file "file_mapping_metabolites_in_rat_crude_lysate.txt": 4 sets, 60 runs (P0196712B, P0196722B with 18 fractions each; P0205821B, P0205831B with 12 each).
- The two mapping files link runs, MS experiment ids and Mascot result files only. They contain no channel information.

## What would unblock it
Any one of the following, from the authors or obtained by a user with access to the paper's supplement:
- Supplementary Data 22 of Perrin et al. 2020 (doi 10.1038/s41587-019-0388-4), described as the overview of all LC-MS/MS experiments, if it lists channel contents; or the other Supplementary Data / Supplementary Information sections for the rat liver S9 and crude-lysate metabolite experiments, if they give the labelling layout.
- A sample sheet from the submitters mapping each of the 10 sets and channels to temperature, treatment, concentration and replicate.
It is not known whether the supplement contains this layout: it was not read.
