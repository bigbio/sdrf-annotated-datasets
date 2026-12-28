# PXD038929: CCHF virus convalescent immune cell proteomics (TMTpro)

Reason: no public map from TMTpro channels to samples (no-channel-map).
Unblock: the submitters supply, for each of the five runs, the sample in every channel (patient or healthy control ID as in Dataset S1) and what the 132C "Control" channel holds.

## Deposit
Five raw files, one per cell type (CD4+ T, CD8+ T, CD14+ monocytes, NK, B cells), each with one Proteome Discoverer protein table (xlsx).

## Checked
- PRIDE record and file list: no design or sample sheet.
- Paper (PMC10500270): PBMCs at the convalescent time point from 6 CCHF patients and 6 healthy controls; TMTpro labelling "in random order". It does not say which individuals were chosen.
- SI Appendix and Datasets S1-S10: S1 lists demographics for all 30 patients and 30 controls, with no channel or proteomics subset; the others are figures or analysis results.
- Protein tables: 13 channels (126, 127N, 127C, 129C, 130N, 130C, 131N, 131C, 132N, 132C, 133N, 133C, 134N). 132C is typed "Control", all others "Sample"; the group field is "n/a".
- GitHub neogilab/CCHF_GSMM: transcriptomics code only.
- Not read: the authors' doctoral thesis (openarchive.ki.se, handle 10616/48491), which returned an empty response.
