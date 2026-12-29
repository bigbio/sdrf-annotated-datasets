# PXD052479: held in sandbox after two failed independent reviews

The SDRF here is complete and passes validation, but it has not passed review. The changes made after
the second round have **not been independently reviewed**.

## Review round 1 (FAIL)

- Important: by the deposited Spectronaut quantities, the runs named HLE_Rep1 and HLF_Rep1 behave as the
  other line. Not reassigned; recorded as unresolved conflicts (see below).
- Important: PH5CH has a Cellosaurus record (CVCL_VK96) that was reported as not available. Fixed.
- Minor: cell type and ancestry columns were missing; the paper labels the SNU182 line as Snu172. Addressed.

## Review round 2 (FAIL)

- Important: donor ancestry was `not available` for the ten tumour lines although the sdrf-skills cell-line
  table records it. Fixed after this round (not reviewed).
- Minor: the paper's Methods name the subclone HepG2/C3A. Recorded as a limitation (not reviewed).
- Minor: the cell-line table gives cell types for HLE and HLF that were not used. Recorded as a limitation
  (not reviewed).

## Open question for the submitter

**Were the files `OTEX2_220204_21-044_FG_BH_FH_72_HLE_Rep1.raw` and
`OTEX2_220204_21-044_FG_BH_FH_82_HLF_Rep1.raw` exchanged?**

In the deposited report.csv (log2 PG.Quantity, 7440 protein groups complete across the six HLE and HLF runs):

| run | r with HLE_Rep2 / Rep3 | r with HLF_Rep2 / Rep3 |
|---|---|---|
| HLE_Rep1 | 0.946 / 0.929 | 0.986 / 0.981 |
| HLF_Rep1 | 0.979 / 0.960 | 0.939 / 0.931 |

The SDRF keeps the file-name labels, which are unverified for these two runs.

## What would unblock it

1. The submitter confirms or corrects the two runs.
2. An independent review of the current SDRF passes.
