# PXD004565 (secretome DDA runs): blocked

Reason: contradicting-evidence, failed-review.
Unblock: the submitters state the strain of the runs Sec_4 to Sec_9; then a new independent review.

The DIA runs and the DDA runs of cell samples are annotated in `datasets/PXD004565/`.

## Checked
- Supplemental Table S5 gives PS38 for Sec_4-6 and PG10 for Sec_7-9. The proteins in the deposited proteinGroups.txt show the
  opposite for 11 of the 13 runs (for example AhpC, deleted in PS38 only, and YvgN, deleted in PG10 only).
  The strain is `not available` for these runs in the draft.
- Growth phase: Table S5 names two phases, but not which run belongs to which.
- `151012_QEp_PK_Sec_6_DDA.raw` and `151012_QEp_PK_Sec_6_DIA.raw` are left out, because their sample is not clear.

Two independent reviews failed the draft. Their findings are repaired, but the file was not reviewed again.
