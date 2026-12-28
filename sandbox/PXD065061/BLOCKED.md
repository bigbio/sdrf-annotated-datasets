# PXD065061 — BLOCKED

`PXD065061` is held in `sandbox/PXD065061/` (CI-exempt) because its annotation is blocked at the design/run-mapping step and is not ready for contribution to `datasets/`.

## Reason

- **Status:** draft SDRF **9 rows × 28 columns** (`ms-proteomics@2.0.0`); validation/manifest/provenance checks pass, but no run-to-sample map exists.
- **Missing raw-to-strain map:** the three deposited RAW tar archives contain nine Thermo `.raw` files (`24NP05390001`–`24NP05390009`), while `File_codes.txt` and the seven `*-proSummary.txt` files define seven strain/construct groups (APEX2 control, PGI1-, FBA1-, PGK1-, ENO2-, CDC19-, THR4-APEX2). No deposited file, raw header, paper section, supplement, or linked repository maps the nine raw files to these seven sample codes; two raw files are unexplained relative to the seven outputs. Strain/sample group, genotype factor, and biological/technical replication cannot be asserted without guessing.
- **Other documented conflicts:** raw headers/method blocks establish Orbitrap Exploris 480, DDA, HCD 30% NCE, Orbitrap MS2, 65 min, contradicting paper/PRIDE prose (Orbitrap Fusion Lumos, DIA); raw-header values were used. No search parameter export is deposited.
- **Needed to unblock:** authors' raw-file-to-strain/sample sheet for the nine runs (or updated PRIDE sample metadata), then rebuild factor/group annotation and revalidate/review.

## Files

- `sandbox/PXD065061/BLOCKED.md` — this note
- `sandbox/PXD065061/PXD065061.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD065061/PXD065061.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD065061/PXD065061.provenance.json` — local provenance record (annotate entry), preserved for reference only
