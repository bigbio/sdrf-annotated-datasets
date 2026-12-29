# PXD079272 — BLOCKED

`PXD079272` is held in `sandbox/PXD079272/` (CI-exempt) because its annotation is blocked at independent review and is not ready for contribution to `datasets/`.

## Reason

- **Status:** ANNOTATED (draft) — **16 rows × 29 columns** (`ms-proteomics@2.0.0`); validation clean except the design gaps below; independent adversarial review returned **FAIL** (`important`, `design_structure`).
- **Missing run-to-group map:** the deposit contains 16 raw archives isolated as `UH_1`–`UH_15` (`UH_1` has a second run), while the 15 `.xlsx` search exports are labelled `wt_1..3`, `sdhA_1..3`, `crp_1..3`, `atpA_1..3`, `succ_1..3`. No deposited sample sheet, PRIDE record, paper/supplement, raw header, or search export maps any `UH_n` run to those strain/group labels or replicate numbers. The paper compares WT vs ΔsdhA, but the mapping cannot be reconstructed without guessing.
- **Consequence:** SDRF rows omit `characteristics[biological replicate]` and all `factor value[...]` columns; strain/sample group cannot be encoded. Per the independent review, the accession should be blocked until the authors' sample/run sheet is available, or re-annotated once a deposit map exists.
- **Other documentation notes:** manifest minor findings on illustrative modification counts and on recording the PRIDE `identifiedPTMStrings` conflict for oxidation/deamidation as well as carbamidomethyl; no SDRF cell changes were made after review.
- **Review report:** FAIL verdict (artifact_sha256 `8fa41588a55dbdf4effdc27843a4c79e91c297d794be889cb19e7405571e9f8a`), stored locally in the campaign review directory; not included in this sandbox contribution.

## Files

- `sandbox/PXD079272/BLOCKED.md` — this note
- `sandbox/PXD079272/PXD079272.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD079272/PXD079272.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD079272/PXD079272.provenance.json` — local provenance record (annotate + FAIL review), preserved for reference only
