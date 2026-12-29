# PXD071610 — BLOCKED

`PXD071610` is held in `sandbox/PXD071610/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Status

**ANNOTATED (repaired after independent review round 1 FAIL; draft, awaiting fresh independent review).**

- Dataset: **PXD071610** — *CUT&ID for 8 targets in HCT116 cells*.
- Publication: Nordin A, Cantù C. *CUT&ID for simultaneous profiling of protein–DNA and protein–protein interactions*. **Nucleic Acids Research 2026;54(18):gkag943**; PMID **42813370**; PMCID **PMC13624661**; DOI **10.1093/nar/gkag943**.
- Files produced:
- `annotations/PXD071610.sdrf.tsv` — **55 rows × 56 columns**, built only with `python3 -m tools build`.
- `annotations/PXD071610.validation.txt` — validation commands, outputs and exit codes (repair round).
- `annotations/PXD071610.evidence.json` — evidence manifest (schema-check valid, 3 conflicts (0 unresolved), 3 uncertainties; manifest-coverage 40/40 value-bearing columns).
- `annotations/PXD071610.provenance.json` — entries: `annotate` (producer, , schema_version 4 with qc/1), `review` (independent FAIL), `revise` (repair round 1, 451 cells changed with reasons, schema_version 4 with qc/1).
- `annotations/PXD071610.report.md` — this report.
- Wo

## Open items / limitations / uncertainties (unattended mode)

**Not available cells (330):**
- `characteristics[individual]` — 55; `characteristics[passage number]` — 55; `characteristics[sample storage temperature]` — 55; `comment[dissociation method]` — 55; `comment[precursor mass tolerance]` — 55; `comment[fragment mass tolerance]` — 55.

**Uncertain values:**
1. `characteristics[biological replicate]` and `comment[technical replicate]` for CTCF_1–4, SMARCA4_1–4 and IgG1_1/2/4: SampleIDs `C1–C4`, `S1–S4`, `I1/I2/I4` do not explicitly mark biological vs technical replicate pairs; pairing consecutive runs as bio1 tech1/2 and bio2 tech1/2 rests on the paper's "two technical replicates for each biological replicate" statement plus consecutive numbering. (Other batches have explicit `N A`/`N B` pair prefixes.)
2. `comment[technical replicate]` for IgG1_4: `IgG1_3.d.zip` is absent from PRI

## Files

- `sandbox/PXD071610/BLOCKED.md` — this note
- `sandbox/PXD071610/PXD071610.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD071610/PXD071610.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD071610/PXD071610.provenance.json` — local draft artifact, preserved for reference only
