# PXD071589 — BLOCKED

`PXD071589` is held in `sandbox/PXD071589/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Review status

**Review 1 FAIL recorded; repair appended; fresh independent re-review pending.**

- Independent review round 1 verdict: **FAIL** (2 important, 1 minor), report `/tmp/opencode/PXD071589-review-report.json`, recorded as `entries[1]` of `annotations/PXD071589.provenance.json`.
- Findings and resolutions in `entries[2]` (`revise`, producer `producer`, ):
- Finding 0 (important, disease/omission) → **fixed**: `characteristics[disease]` set to `Rat Yolk Sac Carcinoma` (NCIT:C60530) from Cellosaurus CVCL_AW01; conflict and limitations updated.
- Finding 1 (important, cell_line_identity/record) → **fixed**: verified Cellosaurus CVCL_AW01 = BN/MSV; corrected the false no-record claim; set `characteristics[cell line]`/`[cellosaurus name]` = `BN/MSV`, `[cellosaurus accession]` = `CVCL_AW01`; manifest claims and limitations updated.
- Finding 2 (minor, spec_compliance/spec-format) → **fixed**: `characteristics[cell cycle phase]` set to TERMS fixed values `G1`/`M`, keeping finer condition labels in sample group/factor value.
- The `revise` entry records `--diff-from scratchpad/

## Values marked `not available` / `not applicable` (open items)

- `characteristics[developmental stage]` — `not available`: donor developmental stage not stated for the cell line.
- `characteristics[sex]` — `not available`: donor sex not stated.
- `comment[dissociation method]` — `not available`: not stated in paper, PRIDE protocol, deposited files or the analysis.tdf fields read. `convert-openms` warns it assumes HCD.
- `comment[reduction reagent]`, `comment[alkylation reagent]` — `not available`: reagent identities not stated, although the search standard settings include fixed Carbamidomethyl (C).
- `comment[fractionation method]` — `not applicable`: one in-gel band digest and one Evotip injection per sample; no LC fractionation described.
- `comment[technical replicate]`, `characteristics[strain or breed]`, `characteristics[passage number]`, `characteristics[sample storage temperat

## Files

- `sandbox/PXD071589/BLOCKED.md` — this note
- `sandbox/PXD071589/PXD071589.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD071589/PXD071589.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD071589/PXD071589.provenance.json` — local draft artifact, preserved for reference only
