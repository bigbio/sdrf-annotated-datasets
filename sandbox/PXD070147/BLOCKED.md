# PXD070147 — BLOCKED

`PXD070147` is held in `sandbox/PXD070147/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status:** Repaired after independent review FAIL (review entry 1). Re-review is required; no review-gate tracking, no reviewer dispatch and no PR/commit was performed by this producer.

## Uncertain / open items (for reviewer and user)
1. The run-to-sample mapping of the 18 analysed runs is inferred from deposited proteomics profiles and Supplementary Table 3/repository column labels; no authors' run sheet was deposited.
2. The biological identity of the 15 extra runs is unresolved; their `organism part = lung` comes only from the project-level PRIDE title/description/Methods (unresolved conflict recorded; kept because curated rules block `not available`). Author-provided sample metadata is needed.
3. Digestion enzyme is not named in the paper or PRIDE protocol (inferred Trypsin from deposited DIA-NN tryptic-cleavage metric 0.058–0.135 and tryptic peptides); reconcile minor remains.
4. Carbamidomethyl `Fixed` vs `Variable` role and the search configuration are not explicitly documented; PRIDE identifiedPTMStrings supports iodoacetamide-derived cysteine alkylation, so `c

## Files

- `sandbox/PXD070147/BLOCKED.md` — this note
- `sandbox/PXD070147/PXD070147.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD070147/PXD070147.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD070147/PXD070147.provenance.json` — local draft artifact, preserved for reference only
