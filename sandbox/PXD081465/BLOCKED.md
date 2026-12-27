# PXD081465 — BLOCKED

`PXD081465` is held in `sandbox/PXD081465/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- **Status:** independent review round 1 returned **FAIL**; repaired by producer (see 'Repair after independent review' below); fresh re-review is **pending the maintainer review** (this producer subagent did not run `review-gate track`, did not dispatch a reviewer, and did not commit/push)

## Uncertain values / judgement calls to attack in review

- **W1_1ul mapping:** `W1_1ul.raw` is deposited and `LCMS_code.docx` states W = WT HeLa cells, 4 biological samples 1-4, but `W1_1ul` is absent from the abundance columns of `second_LCMS_result.csv` (which has `W2_1ul`, `W3_1ul`, `W4_1ul`). Assigned as wild-type biological replicate 1 from the docx code legend and raw filename; no result-table column supports it.
- **Disease ontology (resolved in repair):** Cellosaurus CVCL_0030 disease is NCIt C27677 `Human papillomavirus-related endocervical adenocarcinoma`; SDRF contract allows MONDO/EFO/DOID/PATO, so now recorded as the more specific allowed term **MONDO:0000554 `endocervical adenocarcinoma`** (OLS-verified child of MONDO:0005153 `cervical adenocarcinoma`). PRIDE structured disease DOID:2893 `cervix carcinoma` is coarser.
- **IP code typo and condition label:** docx legend sa

## Files

- `sandbox/PXD081465/BLOCKED.md` — this note
- `sandbox/PXD081465/PXD081465.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD081465/PXD081465.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD081465/PXD081465.provenance.json` — local draft artifact, preserved for reference only
