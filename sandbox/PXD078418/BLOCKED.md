# PXD078418 — BLOCKED

`PXD078418` is held in `sandbox/PXD078418/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Status

**ANNOTATED** — SDRF built with `sdrf-tools build`, reconciled, validated, and accompanied by an evidence manifest and provenance record. One curation-rules blocker remains open (unknown cell-line tissue of origin; `characteristics[organism part] = not available`), and the sample-to-condition mapping is partly inferred because no publication exists (see Open items / Limitations).

**Review status: pending maintainer review.** In accordance with the task instructions, no independent reviewer was dispatched, `review-gate track` was not run, no review entry was appended, and no commit/push/PR was performed. The provenance record currently contains only the producer `annotate` entry; the content is a draft until the maintainer review runs the adversarial review and review gate.

## Uncertainties and limitations (open items; full list in manifest)

1. **No publication/preprint/supplement exists or was found.** PRIDE `references: []`, publication pending; Europe PMC/PubMed/Crossref/OpenAlex/web/UCD repository searches found no dataset-specific paper; no supplementary files to download. Search log in `evidence/PXD078418/publication_search_log.txt`. Full Methods/design could not be read; what would settle it is the published paper or author sample table.
2. **Deposited SDRF not used.** The deposit includes `PXD078418_RashmiAPMS_SDRF.sdrf.tsv` (EXPERIMENTAL DESIGN); per task instruction it was not used as evidence and is not cited. A reviewer should not treat it as a source; all claims rest on the PRIDE record/protocol, deposited DIA-NN outputs, raw archive metadata and ontologies.
3. **Cell line / organism part unknown.** `sdrf-tools rules` blocker for `characterist

## Files

- `sandbox/PXD078418/BLOCKED.md` — this note
- `sandbox/PXD078418/PXD078418.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD078418/PXD078418.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD078418/PXD078418.provenance.json` — local draft artifact, preserved for reference only
