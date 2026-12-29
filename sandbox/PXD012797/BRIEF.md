# PXD012797 — under repair
`PXD012797.sdrf.tsv` is held in `sandbox/` because it does not pass the repository review gate.
## Blocker
The gate reports `label_free_with_label_modification`. The sheet declares `comment[label]` as `label free sample` and also carries `Label:13C(6)15N(1)` and `Label:13C(5)15N(1)` as variable search modifications. Both are correct for this deposit: the samples are label-free immunopeptidomes, and the heavy isotope-labelled synthetic TUMAP standards spiked into them are already documented in `characteristics[spiked compound]` with their amounts. Dropping the modification entries would misstate the search settings, and declaring a sample label would misstate the experiment.
## What would resolve it
Either evidence from the submitter or publication naming the missing dimension, or a gate/template change that accommodates the design described above. The annotation is otherwise complete and passes `parse_sdrf validate-sdrf`.
