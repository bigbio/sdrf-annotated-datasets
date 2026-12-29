# PXD018659: 293T runs wait for a curator decision
`PXD018659-293T.sdrf.tsv` (15 runs) is held in `sandbox/` because it does not pass the repository review gate. The other runs of the deposit are annotated in `datasets/PXD018659/`. The same 15 runs are also in PXD040084.
## Blocker
The gate reports `label_free_with_label_modification`. Each run holds one sample and no label tells samples apart, so `comment[label]` is `label free sample`. For 3 of the 15 samples the cells were fed heavy methionine to mark newly made proteins. `Label:13C(1)2H(3)` on M is therefore a search modification of these 3 runs, and of the 3 runs of the normal methionine control, which were part of the same search. It is not a spiked-in standard and not a SILAC channel. Dropping it would misstate the experiment, and so would a SILAC label.
## What would resolve it
A decision by a curator, either:
- a gate rule that accepts a label-free sample with a heavy-label search modification, or
- guidance on how such samples should be encoded instead.

The same question is open for `sandbox/PXD012797` and `sandbox/PXD024809`. The annotation is otherwise complete, was reviewed by an independent agent and passes `parse_sdrf validate-sdrf`.
