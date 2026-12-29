# PXD063413 — BLOCKED

`PXD063413` is held in `sandbox/PXD063413/` (CI-exempt) because its TMT10plex channel-to-sample map is missing and the annotation is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **250 rows × 44 columns** (`ms-proteomics@2.0.0`, `human@1.1.0`), 25 raw fractions F01–F25 × 10 canonical TMT10plex placeholder channels; no review/PASS claimed.
- **Missing TMT10plex channel-to-sample map:** PRIDE record/files, paper, all three supplementary files, GEO GSE297482, PubChem references, and deposited pepXML/TSV outputs contain no channel assignment or unused-channel declaration. The PRIDE description names four treatment arms in duplicate (0 nM mivebresib, 500 nM mivebresib, 500 nM dactolisib, 1000 nM LCL161, 24 h in AML194 cells), which cannot account for all ten channels. Draft sources are explicit placeholders `AML194_unmapped_TMT126`…`TMT131` with condition/factor fields `not available`; no biological identities or factors are fabricated.
- **Other documented conflicts/limitations:** supplement Methods says Orbitrap Exploris 480 while raw headers/PRIDE protocol name Orbitrap Eclipse (raw header wins); paper/MOESM3 says 24 peptide pools while deposit has 25 raw files F01–F25 (unresolved discrepancy); preparation Lys-C+Trypsin vs deposited MSFragger `stricttrypsin` search (rule preparation); `AML194` absent from Cellosaurus so cell-lines template omitted; supplementary material accessed via PMC OA S3 mirror after endpoint/rate-limit failures. Draft `sdrf-tools structure` reports exit 1 because placeholder factor columns are intentionally `not available`; this is preserved only as a reference draft, not a datasets-ready artifact.
- **Needed to unblock:** author TMT10plex channel-to-sample map for the 25 fractions (including unused channels) and clarification of the 24-vs-25 fraction discrepancy.

## Files

- `sandbox/PXD063413/BLOCKED.md` — this note
- `sandbox/PXD063413/PXD063413.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD063413/PXD063413.evidence.json` — local draft evidence manifest, preserved for reference only
- `sandbox/PXD063413/PXD063413.provenance.json` — local provenance record (initial annotate entry), preserved for reference only
