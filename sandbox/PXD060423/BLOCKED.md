# PXD060423 — BLOCKED

`PXD060423` is held in `sandbox/PXD060423/` (CI-exempt) because its TMTpro16 channel-to-sample map is missing and the annotation is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **384 rows × 35 columns** (`ms-proteomics@2.0.0`, `vertebrates@1.1.0`), two TMTpro16 experiments repA/repB × 12 fractions × 16 canonical channels; deterministic validation passes, but biological channel identities cannot be annotated and no review/PASS is claimed.
- **Missing TMTpro16 channel-to-sample map:** PRIDE/PX record, paper, supplementary files, MaxQuant outputs and cited repositories give only generic `Reporter intensity corrected 1..16` columns; no sample sheet maps channels to biological sources, treatments, or replicates. Draft uses 32 explicit unmapped placeholder sources (`PXD060423_<rep>_unmapped_TMTpro_<channel>`); no factor-value, biological-replicate or technical-replicate columns are fabricated.
- **Other documented conflicts/notes:** paper preparation Lys-C+trypsin vs MaxQuant search Trypsin (recorded under rule preparation); paper organism part `lung tissue foci biopsies`/`lung` vs PRIDE structured `Epithelial cell` (paper chosen); PRIDE PARTIAL deposit; reconcile minor advisory because vehicle controls are also B16F10 tumour-bearing lung foci; precursor tolerance and dissociation method unrecorded; TMTpro modifications rely on reagent chemistry and MaxQuant recognition rather than an explicit deposited search config.
- **Needed to unblock:** author MaxQuant design/sample sheet mapping each TMTpro16 channel in repA/repB to sample/treatment/replicate; then replace placeholder sources and annotate factors/replicates.

## Files

- `sandbox/PXD060423/BLOCKED.md` — this note
- `sandbox/PXD060423/PXD060423.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD060423/PXD060423.evidence.json` — local draft evidence manifest, preserved for reference only
- `sandbox/PXD060423/PXD060423.provenance.json` — local provenance record (initial annotate entry), preserved for reference only
