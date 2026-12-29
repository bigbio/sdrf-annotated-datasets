# PXD000964 - BLOCKED (spiked heavy standards cannot be encoded within the rules)

Targeted proteomics of synthetic heavy peptides, neat and spiked into HeLa S3 digests, plus a Mad1 experiment, drafted as three SDRFs (dilution-neat, dilution-HeLa, mad1).

Reason: the first independent review failed all three files because the searched heavy labels `Label:13C(6)15N(2)` (K) and `Label:13C(6)15N(4)` (R) are missing from the modification parameters. Adding them, with `comment[label]` = `label free sample`, triggers a label blocker in `sdrf-tools rules`; the reviewer reproduced this and judged it a false positive for spiked standards (`datasets/PXD011412` does the same). The included SDRFs are the unrepaired drafts.

Unblock: a curator accepts the rule exception. Then add both labels as variable modifications on all rows, record the exception in `limitations`, and have the files reviewed again. File-to-sample mapping (231 of 235 raw files) was verified against the deposited sheet and supplementary Table S25.

Smaller open points: the neat file declares the `human` template although the organism is `not applicable`, and its age should be `not applicable`; the manifests cite searches for the phosphopeptide runs where Tables S10-S14 are the source; SRM rows use generic CID; the mad1 pooled rows do not record the immunoprecipitation.

https://www.ebi.ac.uk/pride/archive/projects/PXD000964
