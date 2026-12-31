# PRD000620 — BLOCKED

`PRD000620` is held in `sandbox/PRD000620/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: PRIDE deposit holds only 12 generated MGF peak lists, 12 PRIDE XML result/spectra files and 12 mzTab identification files for 12 legacy assays (20946–20957; 0 vendor raw / mzML / mzXML; peak lists forbidden in `comment[data file]`); no native raw filenames or per-run acquisition files. Primary publication Deighton et al. J Neurooncol 2014 (PMID 24728830, PMC4048470, DOI 10.1007/s11060-014-1430-5) and reanalysis PLoS ONE 2016 (PMID 27571357, PMC5003355, DOI 10.1371/journal.pone.0161828) both read, plus all 7 Springer supplements and all 3 PLoS supplements (S1 clinical table, S2 trait/state mapping, S1 Table protein quant). 6 GBM tumour vs 6 peritumoural-control brain mitochondrial fractions; sample metadata and age/sex/pathology recoverable, but no raw files and no explicit PRIDE assay→clinical sample key; instrument (paper LTQ-Orbitrap XL vs archive LTQ-Orbitrap) and modification-role (paper fixed carbamidomethyl vs mzTab variable iodoacetamide-site C / no fixed mods) conflicts unresolved without raw/parameter files. Held in sandbox. Full report: `annotations/PRD000620.report.md`.

## Files

- `sandbox/PRD000620/BLOCKED.md` — this note
- No SDRF was built (see reason above).
