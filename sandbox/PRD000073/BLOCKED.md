# PRD000073 — BLOCKED

`PRD000073` is held in `sandbox/PRD000073/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: PRIDE deposit holds only 445 generated mzTab result files, 445 PRIDE XML result files and 421 generated MGF peak lists across 445 assays (0 vendor raw / mzML / mzXML; peak lists forbidden in `comment[data file]`); no native raw filenames, no sample/run/fraction map. The 445 assays mix several studies (2006 trauma, 2005 N-glycoproteome, unpublished MARS-6 normal plasma, 40 YPRC profile assays, 32 plasma-sampling assays); 72 assays have no publication, 130 normal-plasma assays are labelled with the 2008 IgY12-SuperMix paper despite MARS-6/SCX 2004 metadata, and PRIDE trauma disease DOID:10429 must not be broadcast to normal assays. All three linked publication full texts read; 2006/2008 Elsevier supplementary zips read (protein/peptide lists and figures only, no sample/design table); 2005 ACS Supporting Information inaccessible (Cloudflare 403); PeptideAtlas has only aggregate mzXML (FTP unreachable); Tranche dead (links point to `*_pride.xml.gz` XML). Held in sandbox. Full report: `annotations/PRD000073.report.md`.

## Files

- `sandbox/PRD000073/BLOCKED.md` — this note
- No SDRF was built (see reason above).
