# PXD016708 — under repair
`PXD016708.sdrf.tsv` is held in `sandbox/` because it does not pass the repository review gate.
## Blocker
8 coordinate collisions, in groups of 3 to 8. The deposit is native MS of peptide-free and partially loaded MHC class I molecules, and the run names (`20180913JK17` … `20180913JK35`) carry no readable dimension. `characteristics[spiked compound]` holds the peptide offered to each complex but repeats within several groups, so no single column separates every group. What distinguishes the runs within a group — protein construct, buffer, activation setting or repeat injection — is not recoverable from the deposit metadata or the run names.
## What would resolve it
Either evidence from the submitter or publication naming the missing dimension, or a gate/template change that accommodates the design described above. The annotation is otherwise complete and passes `parse_sdrf validate-sdrf`.
