# PXD057946 - BLOCKED

Reason: no-sample-map - no consulted source states which cohort (LLS, RS or NTR), MetaboHealth group (case or control) or twin pair each of runs S001-S150 holds. The content of the 12 AMSBIO_batch runs is also not described.

Unblock: an author table mapping S001-S150 to cohort, case/control group and twin pair (with age and sex if shareable), and a statement of what the AMSBIO samples are and whether the samples are plasma or serum. The deposit also holds a file named SDRF.csv that was NOT opened, because the annotation rules forbid consulting a deposited SDRF; a maintainer should decide whether it may be used as an author sample sheet.

## Checked
- PRIDE project record and complete file list (186 files: 184 .d.zip, DIA-NN_report.tsv, SDRF.csv).
- Paper (PMID 40926231, PMC12418662) full text; supplementary PDF, DOCX and XLSX (XLSX holds association statistics only; sheet names and first rows inspected).
- First 30 MB of DIA-NN_report.tsv: run names carry S numbers only.
- Data availability: phenotypes on request from BBMRI-NL; no code repository linked in the text searched.

## Draft
PXD057946.sdrf.tsv (184 rows: 150 samples, 22 pooled QC, 12 AMSBIO) holds run-level and technical metadata only, without groups or factor values. It passes validate-sdrf with cached ontologies and has not been reviewed.
