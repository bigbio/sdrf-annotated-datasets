# PXD058178 — BLOCKED

`PXD058178` is held in `sandbox/PXD058178/` (CI-exempt) because its annotation is blocked by a missing TMTpro 16plex channel-to-sample map and is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **96 rows × 32 columns** (`ms-proteomics@2.0.0`, `vertebrates@1.1.0`), six TMTpro raw files expanded to 16 canonical TMTpro placeholder channel rows each; deterministic validation passes, but the biological channel assignment is unknown and no review/PASS is claimed.
- **Missing TMTpro channel-to-sample map:** the deposit contains six TMTpro 16plex raw files (`Griffiths_Plex1.raw`–`Griffiths_Plex6.raw`). The paper/PRIDE record states each plex contains 12 samples (3 rabbits × 4 timepoints Days 0/28/42/56 across Native BP, glutaraldehyde-fixed BP, and AR-BP ECM groups), but no channel table exists in the PRIDE record/files, paper, publisher supplement `mmc1.docx` (all text and tables parsed), raw/mzML/mgf/mzid files, or linked repositories. Reporter-ion reconstruction was not reliable enough to identify a documented channel assignment and was not used.
- **Placeholder rows only:** the draft uses explicit unmapped source names (`PXD058178_Plex<1-6>_unmapped_TMTpro_<channel>`) and omits all factor/replicate columns. Using this in `datasets/` would assert synthetic channel samples; the dataset must remain in sandbox until authors provide the channel-to-rabbit/timepoint/group map.
- **Verified companion notes (documented in manifest):** raw headers show Plex1–2 on Orbitrap Exploris 480 (153 min method) and Plex3–6 on Orbitrap Eclipse (200 min method), contradicting PRIDE/paper Eclipse-only; raw-header instrument precedence recorded. Cleavage preparation conflict (paper/PRIDE trypsin/Lys-C mix vs mzID Trypsin search) recorded under rule preparation. Supplement Table 3 lists five glutaraldehyde-fixed rabbits (160, 178, 187, 196, 205) while the paper states n=6/group and Tables 2/4 list six. `comment[chromatography duration]` is `not available` (mzML contains only 4415 identified MS2 spectra; no observed full-spectrum RT span computed).
- **Needed to unblock:** a deposited channel table/Proteome Discoverer study-sample layout or author confirmation mapping each used TMTpro channel in each Plex file to rabbit/individual, timepoint, and implantation group.

## Files

- `sandbox/PXD058178/BLOCKED.md` — this note
- `sandbox/PXD058178/PXD058178.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD058178/PXD058178.evidence.json` — local draft evidence manifest, preserved for reference only
- `sandbox/PXD058178/PXD058178.provenance.json` — local provenance record (initial annotate entry), preserved for reference only
