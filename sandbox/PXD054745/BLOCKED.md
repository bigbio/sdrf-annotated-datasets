# PXD054745 — BLOCKED

`PXD054745` is held in `sandbox/PXD054745/` (CI-exempt) because its TMT16plex channel-to-sample map is missing and the annotation is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **384 rows × 34 columns** (`ms-proteomics@2.0.0`, `vertebrates@1.1.0`), 24 raw files × 16 TMTpro placeholder channels; deterministic validation passes, but biological channel identities cannot be annotated and no review/PASS is claimed.
- **Missing TMT channel-to-sample map:** the deposit contains 24 raw files and 24 mzIdentML search files, but no deposited source maps TMTpro channels to NT (n=4), D1/D4/D8/D12 conditions, biological replicates, or study factors. Paper and Supplementary `mmc1`/`mmc2` contain DAP and scRNA-seq DEG tables only; cited repositories contain no layout. Source names in the draft are channel-keyed placeholders (`PXD054745_TMT126`…`TMT134N`), and no factor-value or biological-replicate columns are asserted.
- **Additional design conflicts documented:** PRIDE prose describes 24-fraction depletion with every other 12 fractions analyzed, while the deposit has 24 raw files in two 12-run acquisition series with different FAIMS CV sets and method dates; mzIdentML peptide-set overlap pairs them as two technical replicate series of nominal fractions 1–12. Raw-header instrument is Orbitrap Eclipse vs PRIDE prose Orbitrap Fusion Lumos; fragment tolerance 0.9 Da from mzIdentML vs unset 0.0000; TMTpro UNIMOD:2016 vs PRIDE identifiedPTMStrings TMT6plex-126. `comment[chromatography duration]`, reduction and alkylation reagents are `not available`.
- **Needed to unblock:** author TMTpro channel-to-sample/condition layout and fraction/FAIMS series mapping for the 24 raw files; then rebuild the SDRF without placeholder channel identities and revalidate/re-review.

## Files

- `sandbox/PXD054745/BLOCKED.md` — this note
- `sandbox/PXD054745/PXD054745.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD054745/PXD054745.evidence.json` — local draft evidence manifest, preserved for reference only
- `sandbox/PXD054745/PXD054745.provenance.json` — local provenance record (initial annotate entry), preserved for reference only
