# PXD056333 — BLOCKED

`PXD056333` is held in `sandbox/PXD056333/` (CI-exempt) because its TMT 6-plex channel-to-sample map is missing and the annotation is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **144 rows × 40 columns** (`ms-proteomics@2.0.0`, `plants@1.1.0`), 24 raw files × 6 TMT channels; deterministic validation passes, but biological channel identities cannot be annotated and no review/PASS is claimed.
- **Missing TMT channel-to-sample map:** PRIDE record/files, paper, author dissertation, deposited mzTab/search archives and accessible supplements do not state which of TMT126–131 belongs to wild-type NIES 144 versus mutant KREMS 23D-3, or which biological replicate. Draft source names are channel-keyed placeholders (`PXD056333_channel_TMT126`…), `characteristics[strain or breed]` is `not available`, `characteristics[biological replicate]` is omitted (replicate assignment unknown), and no factor-value column is invented.
- **Other documented notes:** technical replicate 1/2 marks Total-unenriched vs FeNTA phospho-enriched series from the same TMT pool (inferred workflow discriminator); `comment[chromatography duration]` is `not available` (full raw spectra not parsed; programmed 150 min gradient not used); mzTab fixed-mod metadata omits TMT while paper/PRIDE explicitly configure TMT at K and peptide N-term as fixed (resolved conflict under search); Wiley supplement was blocked by Cloudflare and Europe PMC full text unavailable, so the NOAA accepted manuscript and UMD dissertation were used.
- **Needed to unblock:** author TMT6plex channel-to-genotype/replicate map for the pigmentation mutant comparison; then rebuild the SDRF without placeholder channel identities and revalidate/re-review.

## Files

- `sandbox/PXD056333/BLOCKED.md` — this note
- `sandbox/PXD056333/PXD056333.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD056333/PXD056333.evidence.json` — local draft evidence manifest, preserved for reference only
- `sandbox/PXD056333/PXD056333.provenance.json` — local provenance record (initial annotate entry), preserved for reference only
