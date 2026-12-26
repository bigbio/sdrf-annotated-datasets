# PXD073783 — BLOCKED

`PXD073783` is held in `sandbox/PXD073783/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Uncertainties and open items (also in the manifest)

1. **EcN-1/2/3 group assignment (rows 16–18):** these three runs lack the `M-` prefix used by the 25 mouse-tumour runs and were acquired on 2024-09-18, a later batch than the 2024-09-11 to 13 runs. Their assignment to the `EcN` group rested on run/sample names (`YAS202408010023-1-EcN-1..3`) and PRIDE's statement that samples were derived from mouse xenograft tumour tissues; S2 Table group averages include only the five `M-` runs per group. After review-1 repair their `characteristics[sample group]` and `factor value[sample group]` are `not available`, their `characteristics[biological replicate]` carry local indices 1–3 (integer required by the template; not EcN replicates 6–8), and all three deposited files remain represented. An authors' sample sheet would settle their exact sample type/group.
2. **Organism part:** values correcte

## Files

- `sandbox/PXD073783/BLOCKED.md` — this note
- `sandbox/PXD073783/PXD073783.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD073783/PXD073783.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD073783/PXD073783.provenance.json` — local draft artifact, preserved for reference only
