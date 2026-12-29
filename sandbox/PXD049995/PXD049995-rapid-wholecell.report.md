# PXD049995-rapid-wholecell

RaPID, whole cell extract, 150 mM KCl: 2 TblncRNA-23-boxB and 2 BirA-only control purifications, label free, MaxQuant 2.1.3.0.

Status: REVIEW_PENDING_EXTERNAL; dataset BLOCKED (partial annotation, see BLOCKED.md).
Template: ms-proteomics v2.0.0 (no organism template fits a protist).
Publication: PMID 40251171, doi 10.1038/s41467-025-58979-w. Data: https://www.ebi.ac.uk/pride/archive/projects/PXD049995
Checks: parse_sdrf validate-sdrf passed with warnings (no technical replicate column; offline ontology parent check); evidence manifest schema-check and manifest-coverage passed; sdrf-tools rules no finding; artifact_sha256 equals sdrf-tools digest.

4 rows x 30 columns.

| source name | data file | label |
|---|---|---|
| BirA_control_WCE_R3 | Seq88499_SCX_HFX.raw | label free sample |
| BirA_control_WCE_R4 | Seq88500_SCX_HFX.raw | label free sample |
| TblncRNA23_boxB_WCE_R4 | Seq88495_SCX_HFX.raw | label free sample |
| TblncRNA23_boxB_WCE_R5 | Seq88496_SCX_HFX.raw | label free sample |

## Open items

- Seq71388_HF.raw and Seq71389_HF.raw are labelled only "R3 Rajan" and "R4 Rajan" in the deposited MaxQuant summary; the sample they hold is not stated anywhere, so they are not annotated.
- Seq81197_QE2.raw to Seq81200_QE2.raw (Q Exactive Plus, 2 h method) appear in no deposited search output, the paper or the supplement; they are not annotated.
- Seq87377_HFX.raw appears in no deposited search summary. Only the file name 88495-500-proteinGroups-genes_87377-85.txt, with columns "Tb23 BirA 150mM R5" and "R6", hints at its identity; which column is this run is not stated, so it is not annotated.
- Precursor mass tolerance is not recorded in the MaxQuant parameters.txt and is left out.
- This SDRF covers one analysis of the dataset, not the whole deposit.
- sdrf-tools reconcile reports a label-free contradiction because the project record also describes reductive dimethylation; that labelling applies to the separate proteome runs (Seq76475/76476), while the MaxQuant summary of these runs gives multiplicity 1 and no labels.
- The search also held Seq88497/88498 (a different bait, "Grumpy"), which are not deposited. Paper replicates R1 (Seq80199 and controls Seq80197/80198) and R3 are not among the annotated runs.
- The run names carry "SCX"; the deposit does not say what SCX step was applied, so no fractionation method is given.
