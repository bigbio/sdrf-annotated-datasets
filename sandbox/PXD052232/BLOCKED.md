# PXD052232 — BLOCKED

`PXD052232` is held in `sandbox/PXD052232/` (CI-exempt) because its annotation is blocked at independent review and is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **36 rows × 40 columns** (`ms-proteomics@2.0.0`, `plants@1.1.0`), 18 deposited raw files; deterministic validation passes, but independent adversarial review returned **FAIL** with important `sample_assignment` / `design_structure` findings.
- **Missing TMT channel-to-sample map:** the deposit contains two TMT10plex raw files (`Zelda_210712_P1733_MR_MR_IP_TMT9_fr1/fr2.raw`) and six Mascot `.dat` search outputs, but no deposited sample sheet, PRIDE metadata, paper/supplement, PD result, GitHub repository, or Zenodo record maps any TMT10plex channel to a biological sample or even establishes which channels were occupied. Emitting ten `TMT9_TMT126_unmapped` … `TMT9_TMT131_unmapped` placeholder channel rows would create synthetic samples; this is not acceptable for `datasets/` without the author channel map.
- **Missing 2019 genotype map:** the six 2019 raw files (`20190627_FJ_LHB_Mathias_23/24/25/29/30/31.raw`) belong to the documented ECT2-mCh WT vs ECT2-ΔN8 comparison (paper Fig. 1F; Dataset EV1 sheet `ECT2-mCh_WT vs. DeltaN8`), but no deposited source maps the individual 2019 files to WT versus deltaN8. With the genotype-dependent source/group/factor fields left `not available`, the multi-group comparison cannot be encoded without guessing; reviewers require either the per-file genotype map or a sandbox block.
- **Other documented decisions:** 2023 LFQ sample labels are recovered from the deposited pdResult/WorkflowInputFiles; `comment[chromatography duration]` is `not available` (only programmed method durations are deposited, not observed RT spans); TMT organism part is recorded as the broadest valid anatomy term `multicellular organism` (curation rules reject `not available` for multicellular Arabidopsis), while TMT cell type, reduction, alkylation and sample group remain `not available`; `characteristics[biological replicate]` is omitted because no verified replicate design is deposited (the paper states biological triplicates while five 2023 runs per group are deposited).
- **Needed to unblock:** author TMT10plex channel-to-sample sheet for Proteomics Core project P1733 (and occupied-channel map), plus the per-file genotype map for the six 2019 runs (or updated PRIDE metadata); then rebuild the SDRF without placeholder channel samples and revalidate/re-review.
- **Review reports:** review 1 FAIL (artifact_sha256 `3a43f32a6579549955569be6f1f2adab655f92f4fdcd70be229ff1e74e384fb0`), review 2 FAIL (artifact_sha256 `eadcc465bbf1dcdf72efbce0ca824dfdd9a9dea197bde0d4781bc218cfeb97e7`); stored locally in the campaign review directory and recorded in the provenance record; not included in this sandbox contribution.

## Files

- `sandbox/PXD052232/BLOCKED.md` — this note
- `sandbox/PXD052232/PXD052232.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD052232/PXD052232.evidence.json` — local draft evidence manifest, preserved for reference only
- `sandbox/PXD052232/PXD052232.provenance.json` — local provenance record (annotate, review FAIL, revise, review FAIL), preserved for reference only
