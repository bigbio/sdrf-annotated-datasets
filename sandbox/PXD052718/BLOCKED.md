# PXD052718 — BLOCKED

`PXD052718` is held in `sandbox/PXD052718/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: TMTpro-16plex channel-to-sample map absent from PRIDE record (no publication linked, references empty), publication (Soula et al., Nature 2024, PMID 39112706, PMCID PMC11892728, DOI 10.1038/s41586-024-07787-1), all 20 Nature supplementary files, BioStudies/Europe PMC/PMC supplements, and cited repositories (GSE270660 is scRNA-seq only); deposit = 35 vendor `.raw` files (26 MS227393 + 8 MS237921 HpH + 1 MS237921QEHF Labelcheck) + 2 Perseus/PD result `.xlsx` with 30 and 12 named sample columns but no channel/raw-file/fraction mapping and no `.msf`/design file; MS227393's 30 samples require ≥2 TMTpro sets and its 12-file/Run `S75`/`S600`/`Concat` layout and conditions are undescribed in the paper.

## Files

- `sandbox/PXD052718/BLOCKED.md` — this note
- `sandbox/PXD052718/PXD052718.evidence.json` — the blocker in machine-readable form
- No SDRF was built (see reason above).
