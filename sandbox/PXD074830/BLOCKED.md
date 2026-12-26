# PXD074830 — BLOCKED

`PXD074830` is held in `sandbox/PXD074830/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Review status

**REVIEW_FAILED_REVISED_PENDING_RE_REVIEW** — round 1 independent review was FAIL; this revision repairs the findings and appends a `revise` provenance entry targeting review entry 1. A fresh independent review was not dispatched by this subagent and `review-gate track` was not run, per the task instructions; no commit, push or PR was made. The SDRF remains a draft pending a new independent re-review and gate.

## Uncertain / open items

All uncertainties are recorded in the manifest; summary:

1. **ELN377338/ELN451941 donor/condition sample mapping:** no dataset-specific sample sheet is deposited. `ELN377338/MetaData.xlsx` is byte-identical to ELN351177 MetaData; `ELN451941_queue.xls` has only well IDs and methods. Values were downgraded to `not available` for 1,079 study rows rather than inferred from the shared plate layouts; source names use only deposited SampleID/well and material.
2. **ELN377338 Proteome HeLa SPD:** not established without a queue/header; left `not available` (8 rows).
3. **`characteristics[sample material]`:** cell lysate vs secretome derived from deposited folder names and paper Methods.
4. **`comment[instrument]` conflict:** raw HyStarMetadata.xml headers and paper Methods say **timsTOF Pro**, PRIDE structured instruments says timsTOF HT; resolved to `NT=timsTOF Pro;A

## Files

- `sandbox/PXD074830/BLOCKED.md` — this note
- `sandbox/PXD074830/PXD074830.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD074830/PXD074830.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD074830/PXD074830.provenance.json` — local draft artifact, preserved for reference only
