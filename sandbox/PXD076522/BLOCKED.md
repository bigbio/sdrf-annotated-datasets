# PXD076522: not ready for datasets/

**Why it is held:** held: 19 MS1-only HDX rows need an acquisition method term the spec does not provide (review FAIL)

The text below is the annotating agent's report from before review.

# PXD076522 (HDX-MS, VPS13C-CaM +/- Ca2+): REVIEW_PENDING_EXTERNAL

21 rows x 30 columns. Templates: ms-proteomics 2.0.0, human 1.1.0, cell-lines 1.1.0.
Sample groups: dATG2C complex in Ca2+ or EGTA at 3, 30, 300 s (3 exchange replicates each, 18 rows);
non-deuterated dATG2C (run 019 and the 054 MSMS run); non-deuterated full-length complex (PM4 MSMS run).
Validation: parse_sdrf (online and cache-only), structure, convert-openms, rules, schema-check, coverage pass.
Warnings: no biological replicate column; Expi293F not in CLO/BTO/EFO.
reconcile: PepsinA not named in the PRIDE record; it comes from the paper (immobilized pepsin column).

Open items for the reviewer:
- The 19 HDX data files are folders inside EWHDX13_Samples.zip (not separately deposited files).
- HDX rows use the parent acquisition term PRIDE:0000659: they are MS1 only and PRIDE has no child term for that.
- Full-length construct of the PM4 MSMS run is inferred from names.
- Search tolerances and modifications are omitted (see manifest limitations).
- EWPM4_VPS13C_CaM_Peptides.csv was refused with HTTP 403 and was not retried.
- The deposited community SDRF was not opened.
