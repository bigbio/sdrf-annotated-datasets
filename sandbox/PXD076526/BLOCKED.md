# PXD076526 — BLOCKED

`PXD076526` is held in `sandbox/PXD076526/` (CI-exempt) because its annotation is blocked at the curated-corpus `sdrf-tools rules` organism-part check and is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **991 rows × 36 columns** (`ms-proteomics@2.0.0`, `plants@1.1.0`); spec/structure/check/reconcile/schema/manifest-scope/provenance all pass, but `sdrf-tools rules` exits **1** with an `organism-part` BLOCKER: `not available` is not an organism part for these multicellular crop plants.
- **Missing tissue map:** the 165 Crop Proteome Atlas sample IDs (six fractions each, plus one rescue re-injection) have no deposited per-sample tissue/organism-part mapping in PRIDE, paper, supplements, linked repositories, mzML sourceFile paths, or raw headers. The paper only states proteins came from "multiple tissues across nine crop species". Tissue values were not fabricated.
- **Needed to unblock:** author/Crop Proteome Atlas sample-ID-to-tissue table (or manual curation with that table), then rebuild `characteristics[organism part]` and rerun validation/rules.
- **Other documented issues:** unresolved fragment-tolerance conflict (20 ppm majority vs 15 ppm batch-6713 reference mzIDs); instrument conflicts resolved from raw headers (Q Exactive HF-X / Orbitrap Eclipse / Orbitrap Exploris 480 vs paper Orbitrap Eclipse); no biological-replicate design. Full details in the draft report and evidence manifest.

## Files

- `sandbox/PXD076526/BLOCKED.md` — this note
- `sandbox/PXD076526/PXD076526.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD076526/PXD076526.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD076526/PXD076526.provenance.json` — local provenance record (annotate entry), preserved for reference only
