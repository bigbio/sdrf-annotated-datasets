# PXD060882 BLOCKED

Reason: one deposited patient run, 201-035_PATS129_S2-A10_1_10067.d.ZIP, has no stated sample status (pre- or post-transfusion). PATS129 is absent from Supplementary Table 2 and from the quantification sheets of the supplement. The file name gives the patient and sample number only. The run was searched with the other patient runs (DIA-NN log).
Unblock: the submitter states the status (pre_transf or post_transf), date and treatment context of PATS129, or states why it was left out of the analysis.

## Checked
- PRIDE record and file list (414 run archives, ProcessedData.zip).
- Full text (PMC12531923), supplementary appendix (docx, including Tables 1 and 2, which are embedded EMF images) and Table S3 workbook.
- ProcessedData.zip: file listing; PATS and DIVA DIA-NN logs, fragger.params and experiment_annotation.tsv. No sample annotation file was seen in the listing.

## What is already established (draft_runs.tsv, not an SDRF)
- DIVA cohort: 251 runs (36 inclusions, 7 time points; 1010_T48 not deposited). Supplementary Table 1 gives person, sex, age, inclusion number, LPS group and platelet group for all 36 inclusions. It agrees with sheet J of the workbook.
- PATS cohort: 54 of 55 runs have sex, age and pre/post status in Supplementary Table 2.
- Other runs: 12 Pool runs (quality-control plasma pool) and 96 spectral-library fraction runs (DDA-PASEF, 48 per cohort).
- When unblocked, the DIA analyses of the two cohorts and the library runs belong in separate SDRF files.
