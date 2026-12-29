# PXD049995-dimethyl

Dimethyl proteome with label swap: 2 runs x 2 channels, TblncRNA-23 overexpression against wild type, Proteome Discoverer 2.4. OpenMS conversion fails because the converter does not know DIMETHYL labels. The SDRF was built with sdrf-tools build with its channel pattern extended to DIMETHYL labels (build_dimethyl.py).

Status: REVIEW_PENDING_EXTERNAL; dataset BLOCKED (partial annotation, see BLOCKED.md).
Template: ms-proteomics v2.0.0 (no organism template fits a protist).
Publication: PMID 40251171, doi 10.1038/s41467-025-58979-w. Data: https://www.ebi.ac.uk/pride/archive/projects/PXD049995
Checks: parse_sdrf validate-sdrf fails on one point, biological replicate 'not available' on the WT rows (left unresolved on purpose); evidence manifest schema-check and manifest-coverage passed; sdrf-tools rules no finding; artifact_sha256 equals sdrf-tools digest.

4 rows x 32 columns.

| source name | data file | label |
|---|---|---|
| TblncRNA23_OE_R1 | Seq76475_HFX.raw | NT=DIMETHYL0;AC=PRIDE:0000848 |
| WT_Seq76475 | Seq76475_HFX.raw | NT=DIMETHYL6;AC=PRIDE:0000851 |
| WT_Seq76476 | Seq76476_HFX.raw | NT=DIMETHYL0;AC=PRIDE:0000848 |
| TblncRNA23_OE_R2 | Seq76476_HFX.raw | NT=DIMETHYL6;AC=PRIDE:0000851 |

## Open items

- Seq71388_HF.raw and Seq71389_HF.raw are labelled only "R3 Rajan" and "R4 Rajan" in the deposited MaxQuant summary; the sample they hold is not stated anywhere, so they are not annotated.
- Seq81197_QE2.raw to Seq81200_QE2.raw (Q Exactive Plus, 2 h method) appear in no deposited search output, the paper or the supplement; they are not annotated.
- Seq87377_HFX.raw appears in no deposited search summary. Only the file name 88495-500-proteinGroups-genes_87377-85.txt, with columns "Tb23 BirA 150mM R5" and "R6", hints at its identity; which column is this run is not stated, so it is not annotated.
- This SDRF covers the dimethyl proteome runs only. The msf study also defines factor options TB23-SL-C-minus and TB23-SL-C-plus for runs that are not deposited.
- The paper states Proteome Discoverer 1.4, a database of TriTrypDB v35 and a 1:50 trypsin digest with iodoacetamide; the deposited msf files were written by Proteome Discoverer 2.4, which the supplement also names.
- sdrf-pipelines convert-openms does not recognise the DIMETHYL0/DIMETHYL6 labels, so OpenMS conversion was not tested.
- sdrf-tools build does not treat dimethyl labels as channels; it was run with its channel pattern extended to DIMETHYL labels.
- The deposit does not say whether the WT samples of the two runs are separate cultures; their biological replicate is not available and their per-run source names do not assert independence.
