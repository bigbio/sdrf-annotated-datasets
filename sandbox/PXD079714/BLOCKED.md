# PXD079714 — BLOCKED

`PXD079714` is held in `sandbox/PXD079714/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- **Status**: **ANNOTATED (draft)** — 42 data rows × 40 columns. **Review is pending the maintainer review**; this producer did not dispatch an independent reviewer, did not run `review-gate track`, did not commit/push and did not open a PR.

## Uncertainties / reviewer attack points

1. **BioID treatment rows 1–6 set to `not applicable`** — paper BioID Methods describe no DMSO/HMBB arm, but supplement Table S3 MaxQuant column headers append `_DMSO_` (`BF_only_DMSO_A..C`, `PHB2-BF_DMSO_A..C`); whether cells received DMSO vehicle is not stated.
2. **Modifications** — fixed Carbamidomethyl for BioID inferred from MaxQuant 1.5.8.3 default (no `mqpar.xml`/`parameters.txt` deposited); for TurboID only stated variable Oxidation annotated, but no DIA-NN config/log exists to prove fixed-mod configuration or other variable modifications.
3. **TurboID `comment[ms2 mass analyzer]` = time-of-flight** — inferred from timsTOF Flex instrument identity; no timsTOF `.d` header/`analysis.tdf` was read from the 22.6 GB archive.
4. **`characteristics[age]` = `not available`** — Cellosaurus reports `Fetus` (not numeric) and no verified exact EFO

## Files

- `sandbox/PXD079714/BLOCKED.md` — this note
- `sandbox/PXD079714/PXD079714.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD079714/PXD079714.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD079714/PXD079714.provenance.json` — local draft artifact, preserved for reference only
