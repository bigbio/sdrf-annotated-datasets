# PXD032962 — BLOCKED

`PXD032962` is held in `sandbox/PXD032962/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: 121 deposited PRIDE RAW zips are Bruker Flex XMASS packages for 121 excised 2D-DIGE gel protein spots (121 SCC S2 Table spots), not MS runs of the 21 SCC tissue samples (7 patients x Control/Center/Margin, 11 DIGE gels); no source maps a spot run to its gel, patient, tissue region or condition (S2 gives only per-spot group-level fold changes; S4 gives only gel dye scheme; raw paths name a shared acquisition folder), and the 21 biological samples have no deposited MS files. Also secondary MALDI-TOF/TOF LIFT row-modeling/acquisition-method convention and search-parameter conflicts (0.7 vs 0.5 Da fragment tolerance, 1 vs 2 missed cleavages, DB date, autoflex vs AutoFlex Speed); S4 duplicates Control 7; spot_1430.dat prefix differs. No SDRF/provenance produced; report at `annotations/PXD032962.report.md`.

## Files

- `sandbox/PXD032962/BLOCKED.md` — this note
- No SDRF was built (see reason above).
