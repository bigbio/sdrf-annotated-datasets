# PXD075792 — BLOCKED

`PXD075792` is held in `sandbox/PXD075792/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Review status

Round 1 FAIL repaired and recorded; **re-review pending** in the maintainer review. The evidence manifest passes `schema-check --schema evidence-manifest` and `manifest-coverage`; the provenance record contains `annotate`, `review` and `revise` entries. No review-gate tracking, new reviewer dispatch, approval, commit or PR was performed by this producer.

## Uncertainties / inferred values / limitations (open items)

- `comment[ms2 mass analyzer] = time-of-flight` is inferred from the Bruker timsTOF Pro 2 instrument ); the Methods do not state the analyzer separately.
- **Tooling conflict on `comment[fraction identifier]` (review finding 1:0, rejected with structural counter-evidence).** The paper performed no chromatographic fractionation (one digest per sample split into a global LFQ aliquot and a diGly-enriched remainder), so nominally fraction 1 applies to both. Setting `comment[fraction identifier]` = 1 on all 18 rows was probed in `scratchpad/PXD075792/probe_samples_fraction1.tsv`: `sdrf-tools build` refuses it (`two rows for source 'SC_1' share biological replicate '1', technical replicate 1 and fraction 1`), and the corresponding probe SDRF is rejected by `sdrf-tools structure` with `duplicate-row-coordinate` for 9 source coordina

## Files

- `sandbox/PXD075792/BLOCKED.md` — this note
- `sandbox/PXD075792/PXD075792.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD075792/PXD075792.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD075792/PXD075792.provenance.json` — local draft artifact, preserved for reference only
