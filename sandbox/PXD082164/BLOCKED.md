# PXD082164 — BLOCKED

`PXD082164` is held in `sandbox/PXD082164/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status: ANNOTATED** — 63 rows × 35 columns; templates `ms-proteomics@2.0.0` + `human@1.1.0`; validation results below; independent review is pending the maintainer review (not performed in this task).

## Uncertain values / open items (for review and manual curation)

1. **Five unresolved deposit codes** (`000GGU`, `000GKX`, `000IJY`, `000JED`, `000LVG`) — source names kept as codes; organism part, cell type, disease, material type and sample group identity `not available`; likely correspond to four missing named tumoroids (MaxNB182, MaxNB272, MaxNB293, MaxNB400) plus one extra sample, but the mapping is not evidenced. This also causes the `sdrf-tools rules` organism-part BLOCKER on rows 4-12 and 16-21.
2. **Fibroblast codes 000DBE and 000JEA** — Supplementary Table 1 labels both "(Fibroblasts)"; which is MaxFIB293 (matched with MaxNB293) and which is MaxFIB272 (matched with MaxNB272) is not stated.
3. **DMEM_control** — not listed in Supplementary Table 1; annotated as cell-free medium control from the raw token `DMEM`, `proteinGroups` label `DMEM_control`, and the preprint's empty-DM

## Files

- `sandbox/PXD082164/BLOCKED.md` — this note
- `sandbox/PXD082164/PXD082164.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD082164/PXD082164.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD082164/PXD082164.provenance.json` — local draft artifact, preserved for reference only
