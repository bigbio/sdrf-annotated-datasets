# PXD024809 — under repair
`PXD024809-dda.sdrf.tsv` and `PXD024809-dia.sdrf.tsv` are held in `sandbox/` because they do not pass the repository review gate.
## Blocker
Both sheets: the gate reports `label_free_with_label_modification`. The sample is label-free; the `Label:13C(6)15N(1)` variable modification belongs to the 10 heavy isotope-labelled synthetic tryptic peptides recorded in `characteristics[spiked compound]`, at the dilution each run used.
## What would resolve it
Either a gate rule that accepts a label-free sample carrying a heavy-label search modification when `characteristics[spiked compound]` documents a labelled spike-in, or guidance on how such a spike-in should be encoded instead. Both sheets pass `parse_sdrf validate-sdrf`.
