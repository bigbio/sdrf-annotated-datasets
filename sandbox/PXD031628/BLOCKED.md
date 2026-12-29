# PXD031628: BLOCKED (not mass-spectrometry proteomics)

## Reason
The dataset contains no MS runs and no raw files. The deposit holds two Olink Inflammation Panel
result tables (proximity extension assay, NPX values) and a README:
`200HIV_NPX.csv` (people with HIV), `300BCG_NPX.csv` (healthy controls), `READ_ME.rtf`.

- PRIDE sample processing protocol: "The experiment type is PCR-based targeted proteomics (instead of
  top-down proteomics as stated at "Experiment type"). Also the instrument is not "Thermo Finnigan LTQ"."
- README: NPX values "obtained by PCR-based targeted proteomics performed by Olink (Inflammation Panel)".
- Paper (PMID 35794176), Methods: plasma analysed with the Olink Inflammation Panel. The CCR5+ T cells
  were measured by flow cytometry. The metabolomics used flow-injection TOF MS; it is not proteomics
  and its data are not in this deposit.

The PRIDE fields "LTQ", "Top-down proteomics" and "APEX" are wrong, as the submitters state for each.
The "2 runs" are the two CSV tables, one per cohort.

## What would unblock it
Only a decision to take affinity (Olink) datasets into scope. This would be a separate SDRF with the
`affinity-proteomics` template (the repository already holds such files under PAD accessions), with one
row per plasma sample in each table. No MS SDRF can be made.
