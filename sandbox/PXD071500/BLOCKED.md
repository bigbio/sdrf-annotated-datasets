# PXD071500 — BLOCKED

`PXD071500` is held in `sandbox/PXD071500/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Review status and next step

**Review status: pending maintainer review.** This producer did not run `review-gate track`, did not dispatch an independent reviewer, did not append any `review` entry, and did not commit/push or open a PR. Independent adversarial review (`producer`) and the `review-gate` must run before any contribution; contribution is not recommended yet (Step 11 recommendation withheld pending review). The maintainer review should also confirm the Step 0.5 absence check (local `sdrf-tools curated` failed on a truncated GitHub listing) and consider whether the mixed DIA/DDA deposition should be split into two SDRFs.

## Values marked `not available` / `not applicable` (open items)

`not available` cells:
- Row 5 (HMC3): `characteristics[disease]`, `characteristics[age]`, `characteristics[sex]`, `characteristics[developmental stage]`, `factor value[disease]` (mirrors disease), `comment[reduction reagent]`, `comment[alkylation reagent]`.
- Cellosaurus CVCL_II76 gives age **8-10FW** (fetal weeks; not representable by the SDRF age pattern `{Number}{Y/M/W/D}`), sex **unspecified**, no disease line (transformed cell line), and HMC3 donor demographics are absent from the paper/PRIDE.
- HMC3 reduction/alkylation reagents are not named in the HMC3 method; fixed Carbamidomethyl in the deposited DDA search implies alkylation was performed.

`not applicable` cells:
- `characteristics[cell type]` rows 1–4 (bulk brain tissue, not a sorted cell type).
- `characteristics[tissue mass]` row 5 (HMC3 cell line, not tiss

## Files

- `sandbox/PXD071500/BLOCKED.md` — this note
- `sandbox/PXD071500/PXD071500.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD071500/PXD071500.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD071500/PXD071500.provenance.json` — local draft artifact, preserved for reference only
