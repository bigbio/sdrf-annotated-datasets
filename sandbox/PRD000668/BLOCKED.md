# PRD000668 — BLOCKED

`PRD000668` is held in `sandbox/PRD000668/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: PRIDE deposit holds only 39 generated MGF peak lists, 39 PRIDE XML result/spectra files and 39 mzTab identification files for 39 legacy assays (22162–22200; 0 vendor raw / 0 mzML / 0 mzXML; peak lists forbidden in `comment[data file]`); no native raw filenames or run-to-sample/donor map. Primary publication Haudek-Prinz et al. J Proteomics 2012 (PMID 22813876, PMCID PMC3509337, DOI 10.1016/j.jprot.2012.07.012) full text read (Europe PMC fullTextXML 500; recovered via PMC HTML/NCBI eutils/PMC OA S3) and all 3 supplementary PDFs (Figure S2; Table S1 protein list; Table S2 PRIDE experiment map, with typo duplicate 22194 / missing 22197 resolved from mzTab titles); Table S2 maps the 39 assays to cytoplasm celltype/treatment/time groups. Search-modification conflict: paper fixed carbamidomethyl C + variable oxidation M vs legacy mzTab/XML "No fixed modifications searched" + variable carbamidomethyl (PRIDE XML converter limitation). Experiments 26890–26904 cited in paper not in this deposit. Held in sandbox. Full report: `annotations/PRD000668.report.md`.

## Files

- `sandbox/PRD000668/BLOCKED.md` — this note
- No SDRF was built (see reason above).
