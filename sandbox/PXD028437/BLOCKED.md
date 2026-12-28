# PXD028437: annotated, but one file did not pass review

Reason: failed-review. PXD028437-peptide-moiety failed the second independent review on one evidence-record finding. The claim run-613-1001 marks its conflict as resolved although it takes the lower-ranked source: the sample sheet and Table S2 give peptide run 4363, while the only deposited folder and its SampleInfo give 4364. No SDRF value is disputed.
Unblock: set that conflict to unresolved, list comment[data file] under uncertainties or limitations, record the revision and have the file reviewed again. A curator can do this from the files here.

## State

All deposited acquisitions with data are annotated (289 of 290 `.d` folders; VIR_Entero_z23 run 1190 has no `analysis.baf`).

| file | rows x columns | second review |
|---|---|---|
| PXD028437-glycan-moiety.sdrf.tsv | 133 x 47 | PASS |
| PXD028437-peptide-moiety.sdrf.tsv | 133 x 47 | FAIL (evidence record, above) |
| PXD028437-pools-z2z3.sdrf.tsv | 11 x 47 | PASS |
| PXD028437-pools-z3z6.sdrf.tsv | 12 x 47 | PASS |

The first review failed all four because the glycopeptide enrichment was not annotated; it was added before the second review. Both rounds stay in the provenance records.

## Open minor findings

- Peptide file: the manifest does not record that 107-1079 (Tray02-A8, sheet says 2_E11) and G5057 (Tray02-B1, sheet says 1_E12) were injected from other wells than the sheet gives.
- Cohort files: PICU severity, antibiotics, neutrophil count and symptoms from the sheet are not in the SDRF; the young/adult control grouping is only in `characteristics[developmental stage]`, and replicate numbers repeat between the two groups.
- Pool files: infectious agent, developmental stage and source-name grouping rest on folder names only; `uncertainties` says so for disease alone.
