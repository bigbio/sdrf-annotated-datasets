# PXD085751 — BLOCKED

`PXD085751` is held in `sandbox/PXD085751/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status:** `ANNOTATED` — draft pending independent review by the maintainer review. **Independent review round 1 returned FAIL** (`/tmp/opencode/PXD085751-review-report.json`: 1 blocker, 1 important, 1 minor); a repair `revise` entry was appended after fixing the important finding, deferring the corpus-rule blocker with documented evidence, and rejecting the minor advisory with counter-evidence. A fresh independent reviewer is still required. The producer did **not** run `review-gate track`, did **not** dispatch an independent reviewer, did **not** commit/push, and did **not** open a PR. The 

## Values marked `not available` / `anonymized` (open items)

| column | rows | reason |
|---|---:|---|
| `characteristics[disease]` | 28 `not available` | cohort includes family members with and without Parkinson's disease; individual clinical status confidential and cannot be broadcast from PRIDE's project-level `Parkinson's disease`. |
| `characteristics[ancestry category]` | 28 `not available` | no per-participant ancestry category published (family is described as Spanish, not an individual HANCESTRO term). |
| `comment[precursor mass tolerance]`, `comment[fragment mass tolerance]` | 28 each `not available` | targeted PRM, no database search; no search tolerances reported in paper/protocol; Skyline only stores extraction/matching settings (0.055 m/z match tolerance, 0.5 library ion-match tolerance), not database-search tolerances. |
| `comment[lot number]` | 28 `not available` | hea

## Files

- `sandbox/PXD085751/BLOCKED.md` — this note
- `sandbox/PXD085751/PXD085751.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD085751/PXD085751.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD085751/PXD085751.provenance.json` — local draft artifact, preserved for reference only
