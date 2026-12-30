# PRD000749 — BLOCKED

`PRD000749` is held in `sandbox/PRD000749/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: PRIDE deposit holds only 36 PRIDE XML result files (`PRIDE_Exp_Complete_Ac_27667..27702.xml.gz`, RESULT; embedded spectra converted from `.raw.mgf` peak lists; 0 vendor raw / 0 mzML / 0 mzXML / 0 standalone MGF; peak lists forbidden in `comment[data file]`); original raw basenames `VELOS02_*.raw` appear only in XML `pathToFile`, not deposited. Publication Siekmann et al., Blood Adv. 2018 (PMID 30301811, PMC6177654, DOI 10.1182/bloodadvances.2018020693) full text read from PMC HTML; all 5 supplementary files (PDF + XLS + 3 XLSX, all sheets) obtained from BioStudies `S-EPMC6177654` and read; they give the design (4 PDX-ligand experiments × 3 replicates × 3 TiO2 elutions; iTRAQ 4-plex 114/115/116/117 = 0/10/30/60 min) and search settings but no raw files or run map. No PXD alias (PXD000749 is unrelated). Held in sandbox. Full report: `annotations/PRD000749.report.md`.

## Files

- `sandbox/PRD000749/BLOCKED.md` — this note
- No SDRF was built (see reason above).
