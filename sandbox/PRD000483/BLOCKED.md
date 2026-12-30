# PRD000483 — BLOCKED

`PRD000483` is held in `sandbox/PRD000483/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: PRIDE deposit holds only 3 generated files — 1 MGF peak list, 1 PRIDE XML result file and 1 mzTab identification file (0 vendor raw / mzML / mzXML; peak lists forbidden in `comment[data file]`); all 53 ICAT fractions are collapsed into one assay/sample `18098` with no raw filenames or run mapping. Publication recovered (PMID 14709176, PMCID PMC395736, DOI 10.1186/gb-2003-5-1-r4; open access, full PDF/PMC XML read) and its 274-page Additional data file 1 (protein quantifications/panels only) read; PRIDE XML cites PeptideAtlas `PAe000051` (RAW/mzXML/Search_Results/sequest_params/README linked) but those files are not deposited in PRD000483 and could not be fetched (FTP TLS 530, HTTPS timeout, Wayback 429/no snapshot); old ICAT d0/d8 has no standard SDRF label channel and paper/mzTab search modifications conflict. Held in sandbox. Full report: `annotations/PRD000483.report.md`.

## Files

- `sandbox/PRD000483/BLOCKED.md` — this note
- No SDRF was built (see reason above).
