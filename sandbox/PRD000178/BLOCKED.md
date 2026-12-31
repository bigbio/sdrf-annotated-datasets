# PRD000178 — BLOCKED

`PRD000178` is held in `sandbox/PRD000178/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: PRIDE deposit holds only 4 generated MGF peak lists, 4 PRIDE XML result/spectra files and 4 mzTab identification files for 4 legacy assays (10639 duplicate/earlier Rep 1, 10885 Rep 2, 10886 Rep 3, 10887 Rep 1; 0 vendor raw / mzML / mzXML; peak lists forbidden in `comment[data file]`); no native raw filenames or search-parameter file. Deposited XML/mzTab give the iTRAQ 4-plex channel map (114/115/116/117 = 0/6/12/24 h IGF-1) and variable mods (iTRAQ4plex, MMTS, phospho; no fixed mods), but 10639 and 10887 have identical MGF spectra after TITLE removal and conflicting mod descriptors/sample metadata, and 10639 is a "Test sample" duplicate of Rep 1. Publication Murphy & Pinto, Proteomics 2010 (PMID 20213678, DOI 10.1002/pmic.200900711) is closed access with no PMCID (abstract only; Unpaywall/OpenAlex closed, Wiley HTTP 403/TDM 400, NRC metadata only), so Methods/supplement (enzyme, tolerances, 2-D LC fractions) are unavailable. Held in sandbox. Full report: `annotations/PRD000178.report.md`.

## Files

- `sandbox/PRD000178/BLOCKED.md` — this note
- No SDRF was built (see reason above).
