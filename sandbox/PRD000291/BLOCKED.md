# PRD000291 — BLOCKED

`PRD000291` is held in `sandbox/PRD000291/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: PRIDE deposit holds only 25 generated MGF peak lists, 25 PRIDE XML result/spectra files and 25 mzTab identification files for 25 legacy assays (13942–13966; 0 vendor raw / mzML / mzXML; peak lists forbidden in `comment[data file]`); no native raw filenames and no sample/condition-to-run map (all 25 XML/mzTab sampleName = "Human Lung Tissue", each assay labelled only with a protein ShortLabel under "In Gel Protein Digestion", no subject/PAH-vs-control/fraction mapping); PRIDE protocols "Not available"; publication Abdul-Salam et al. Circulation 2010 (PMID 21041689, DOI 10.1161/CIRCULATIONAHA.110.972745) is closed access with no PMCID and abstract only (AHA Cloudflare 403, Unpaywall/OpenAlex closed, Spiral CAPTCHA), so full text/supplement unavailable; 8 PAH vs 8 control design known only from abstract and cannot be mapped to the 25 protein-labelled assays. Legacy mzTab modification conflict (no fixed mods; variable iodoacetamide-site C on 20/25 assays vs DTT/iodoacetamide/Trypsin preparation steps). Held in sandbox. Full report: `annotations/PRD000291.report.md`.

## Files

- `sandbox/PRD000291/BLOCKED.md` — this note
- No SDRF was built (see reason above).
