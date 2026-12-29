# PXD048271: 70 annotated runs wait for a curator decision
`PXD048271-HeLa.sdrf.tsv` (66 runs) and `PXD048271-PDAC.sdrf.tsv` (4 runs) are held in `sandbox/` because they do not pass the repository review gate. `BLOCKED.md` covers the one run that is not annotated.
## Blocker
Both sheets: the gate reports `label_free_with_label_modification`. The samples are label free. The `Label:13C(6)` modification on K and R belongs to the heavy synthetic peptides recorded in `characteristics[spiked compound]`, which were added as standards.
## What would resolve it
A decision by a curator, either:
- a gate rule that accepts a label-free sample with a heavy-label search modification, or
- guidance on how such samples should be encoded instead.

The same question is open for `sandbox/PXD012797` and `sandbox/PXD024809`. The annotation is otherwise complete, was reviewed by an independent agent and passes `parse_sdrf validate-sdrf`.
