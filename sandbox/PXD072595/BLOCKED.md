# PXD072595 — BLOCKED

`PXD072595` is held in `sandbox/PXD072595/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Status

**ANNOTATED (draft) — independent review is pending the maintainer review.**

- Accession: **PXD072595** — *A targeted mass spectrometric assay for quantitative detection of fibrinogen in plasma* (Chavan et al., Res Pract Thromb Haemost 2026; PMID 42999907; PMCID PMC13744374; DOI 10.1016/j.rpth.2026.106974).
- **Step 0.5 existing-annotation gate:** `datasets/PXD072595` and `sandbox/PXD072595` in `bigbio/sdrf-annotated-datasets` returned 404; this is a **new annotation**.
- The producer did **not** run `review-gate track`, did **not** dispatch an independent reviewer, did **not** approve its own SDRF, and did **not** commit, push or open a PR. The maintainer review handles review and the gate.
- Files produced:
- `annotations/PXD072595.sdrf.tsv` (built only with `python3 -m tools build`)
- `annotations/PXD072595.validation.txt`
- `annotations/PXD072595.evidence.json`
- `annotations/PXD072595.provenance.json` (one `annotate` entry with QC metrics; schema_version 3)
- `annotations/PXD072595.report.md` (this file)
- Working files: `scratchpad/PXD072595/` (`samples.tsv`, `techn

## Open items, uncertainties and limitations

- **Clinical file-to-blind-ID mapping absent:** Supplementary Table S6/paper Table 1 list per-sample sex/age/clinical history for MayoFib01–31, but no deposited file or supplement maps those blind IDs to `042525_FBA_FBG_CalCurve_Sample_01–20` / `042525_Fibrinogen_samples01–11`. Those 31 clinical sources keep generic source names and their age/sex/disease are `not available`; the 20+11=31 clinical-test grouping is inferred from file names and cohort count (recorded under `uncertainties`).
- **NVD11, NVD12, NVD24** have raw files but are absent from Table S5 (47 reported donors); age/sex/disease kept `not available`.
- **Streptokinase pairs:** `ADL_01–10` do not state which are streptokinase-treated vs untreated; treatment status is not annotated.
- **Bivalirudin interference samples** (Table 3: 0.5, 1.0, 2.0 ng/mL) have no identifiable raw-fil

## Files

- `sandbox/PXD072595/BLOCKED.md` — this note
- `sandbox/PXD072595/PXD072595.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD072595/PXD072595.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD072595/PXD072595.provenance.json` — local draft artifact, preserved for reference only
