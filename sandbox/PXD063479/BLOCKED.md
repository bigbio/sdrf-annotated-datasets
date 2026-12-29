BLOCKED (sandbox draft preserved): PXD063479 — TMT channel-to-sample map incomplete.

A best-effort sandbox DRAFT SDRF/evidence/provenance set now exists for preservation (NOT for datasets/, an independent review recorded FAIL; no approval, no PASS). The depot remains blocked for full annotation.

Blockers / conflicts
- MaxQuant reports 4 active reporter channels per raw file (`Experiment=TMT_4Plex_JZ`, `Reporter intensity corrected 1-4` in `summary.txt`/`evidence.txt`/Supplementary Table 4).
- Supplementary Table 4 maps only 3 reporter channels via its normalized columns: reporter 1 = CTL/w/o, reporter 2 = L-Cys, reporter 3 = D-Cys (exact constant-offset match over 6,416 proteins). Reporter 4 is a real labeled signal (median 310,085 vs 320,700–362,080) but no source names its sample, condition or role; it is not an equal pool of reporters 1–3.
- Real TMT channel label names (e.g. TMT126...) and biological-replicate identities are not deposited anywhere.
- Plex conflict unresolved: MaxQuant `TMT_4Plex_JZ` with 4 reporter channels vs all 12 raw headers embedding method path `Reprosil_HF_150min_TMT_6Plex*.meth`.
- Cleavage conflict: preparation protocol/paper says Lys-C + Trypsin Gold; MaxQuant search summary says enzyme `Trypsin/P` (preparation column uses Lys-C + Trypsin; search rule recorded separately; conflict rule preparation).
- Draft represents all 12 raw runs x 4 reporter channels = 48 rows with clearly marked placeholders: source names `unmapped_reporter_1..4`, labels `unmapped reporter 1..4`. Sample/factor condition is `not available` for reporter 4; reporters 1–3 carry provisional `control`/`L-cysteine`/`D-cysteine` derived only from Supplementary Table 4 reporter-index mapping, tied to placeholder labels, not to verified TMT labels.

Exhausted sources
- Full paper (PMC12373508) + Methods + Extended Data Fig. 4 legend; MOESM1; all 17 BioStudies xlsx supplements including MOESM7/Supplementary Table 4 (all sheets, hidden columns/comments checked).
- PRIDE `files/all` (12 raw + txt.zip) and all 17 txt.zip entries; no `mqpar.xml`, `experimentalDesign`, sample sheet, or `StudyInformation`.
- Europe PMC supplementaryFiles endpoint (timed out after 16.5 MB; BioStudies S-EPMC12373508 fallback used).
- Zenodo record 15554232 (resolved from dead Data Availability link `zenodo.org/uploads/15569071`); supplementary table/manuscript/figures checked; no channel key.
- Raw headers of all 12 raw files (first 128 KB each; Fr01 first 2 MB): no channel/sample identity; only `TMT_6Plex` method path, QE_HF, NCE 32.
- In-house R scripts referenced in Methods are not deposited.

Needed to unblock
- Authors' MaxQuant `mqpar.xml`/`experimentalDesignTemplate.txt` and a sample-to-channel key naming all 4 (or 6 if TMT6plex) TMT channels, the real TMT channel labels, the identity/role of reporter 4, and the kit/plex used.

Draft artifacts (sandbox only)
- Note: only the SDRF, evidence manifest and provenance record are committed. The validation, report, `evidence/` and `support/` files named here and in the manifest are not in this folder.
- `PXD063479.sdrf.tsv` — 48 rows x 41 columns; templates `ms-proteomics@2.0.0`, `human@1.1.0`, `cell-lines@1.1.0`; built via `support/build_draft.py` calling `sdrf-tools` build function from `support/tables/samples.tsv` + `technical.tsv` (placeholder channel regex relaxed at runtime only; never hand-edited).
- `PXD063479.evidence.json` — schema-valid manifest with scoped claims, 3 conflicts (1 unresolved label/plex), uncertainties, unavailable sources, limitations.
- `PXD063479.provenance.json` — single initial `annotate` entry (agent sdrf-annotate, producer, model deepseek-v4.1-flash) with QC; the independent review added afterwards records FAIL.
- `PXD063479.validation.txt` — exact validation commands/outputs/exits including expected placeholder/precursor/chromatography advisories.
- `PXD063479.report.md` — detailed report; `evidence/` and `support/` hold sources, tables, scripts and analysis.
