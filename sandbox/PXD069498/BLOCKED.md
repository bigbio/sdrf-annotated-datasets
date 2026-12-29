# PXD069498 — BLOCKED

`PXD069498` is held in `sandbox/PXD069498/` (CI-exempt) because independent review found a corpus-rule blocker caused by conflicting PRIDE metadata, so the draft is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **32 rows × 32 columns** (`ms-proteomics@2.0.0`), label-free; independent adversarial review returned **FAIL** (`important`, `label` / corpus rules blocker).
- **PRIDE structured label conflict:** PRIDE `quantificationMethods` reports TMT (`PRIDE:0000314`) and `identifiedPTMStrings` includes TMT6plex-126, so `sdrf-tools rules` exits 1 with a BLOCKER and `sdrf-tools reconcile` exits 1 with `labelled_annotated_as_label_free`. However, the deposited Mascot/Proteome Discoverer search configuration contains no TMT/reporter method, observed PSM modifications contain no TMT, and the paper Methods describe unlabelled analysis. The truthful SDRF is label-free (`NT=label free sample;AC=MS:2038`) with a resolved search conflict, but downstream corpus rules read the PRIDE structured fields and reject it. Reviewer correction: correct PRIDE metadata, obtain a curator exception, or route to sandbox/manual curation (do not change the label to TMT).
- **Other documented issues:** `comment[chromatography duration]` is `not available` (observed RT span not computed from raw; msf has only MS2 RTs); PD `AnalysisDefinition.xml` lists one sample S1 with 32 fractions while paper/filenames indicate two biological samples PK1/PK1_BIS with 16 fractions each; gel lanes/pools 15 vs 16 raw files discrepancy unresolved; no supplementary files available; reduction reagent `not available`; no technical replicate/design factors.
- **Needed to unblock:** correction of PRIDE structured quantification/PTM metadata (or curator-approved exception) and resolution of the 15-vs-16 fraction/pool discrepancy; then recompute chromatography duration/align fraction metadata and revalidate/re-review.

## Files

- `sandbox/PXD069498/BLOCKED.md` — this note
- `sandbox/PXD069498/PXD069498.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD069498/PXD069498.evidence.json` — local draft evidence manifest, preserved for reference only
- `sandbox/PXD069498/PXD069498.provenance.json` — local provenance record (annotate + FAIL review entries), preserved for reference only
