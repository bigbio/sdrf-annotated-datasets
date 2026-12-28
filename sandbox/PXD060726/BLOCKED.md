# PXD060726: blocked

Reason: not-ms-proteomics. The deposit is Olink Target 96 Inflammation data (proximity extension assay on plasma, NPX values), not mass spectrometry. No SDRF was written.

Unblock: A maintainer decides that affinity (Olink) deposits are in scope for this batch. The dataset can then be annotated with the affinity-proteomics template instead of ms-proteomics.

## Checked

- PRIDE project record: experiment type "Olink affinity proteomics", instrument "affinity proteomics", human blood plasma, submission type PARTIAL.
- PRIDE file list (5 CSV files), all downloaded and read:
  - TIMEPOINT_OLINK_passedQC_C1D1.csv: NPX table, 19 samples.
  - TIMEPOINT_Olink_metadata.csv: 19 samples with tumour type and response.
  - OUTREACH_C1D1_inflammation_pride.csv: NPX table, 19 samples.
  - OUTREACH_Olink_metadata.csv: 19 rows with visit, best response, phase and treatment.
  - OlinkTarget96Inflammation-2025-01-27.csv: 92-protein panel list.
- Europe PMC record and abstract of the linked paper (PMID 40168999, PMC12047497).

## Notes for a later affinity annotation

- The NPX tables hold many samples per file, so several rows would share one data file.
- OUTREACH sample identifiers include X0001.0013C1D1, X0001.0013C1D1.1 and X0001.0013C1D1m. Whether these are one patient sampled or assayed more than once was not established.
- The record also links GEO GSE233860; it was not examined.
