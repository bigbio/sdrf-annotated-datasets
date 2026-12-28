# PXD006427: partly blocked

Status: the mouse lung analysis (10 of the 16 runs) is blocked. The three A549 analyses passed independent review; a549-gluc-input was edited afterwards (comment[technical replicate] = 1 added) and passed a second review.

| SDRF | runs | state |
|---|---|---|
| PXD006427-a549-trypsin-ip.sdrf.tsv | 2 | passed review, unchanged |
| PXD006427-a549-gluc-ip.sdrf.tsv | 3 | passed review, unchanged |
| PXD006427-a549-gluc-input.sdrf.tsv | 1 | one column added after the first review; passed second review |
| PXD006427-mouse-lung-ip.sdrf.tsv | 10 | failed both reviews: blocked, kept unchanged, do not use its replicate numbers |

## Reason:

replicates-unknown. The relation between S1-S5.raw and T1-T5.raw is not established. The authors count five enrichment replicates of one nitrated mouse lung extract, each combining S_i and T_i. The raw sequence rows show all S runs from one vial position and all T runs from another, and the two series differ in composition (nitrated share of identified spectra). No source says whether they are two preparations, fractions or re-injections, so neither comment[technical replicate] 1-10 nor comment[fraction identifier] 1 is supported. No other assignment has been substituted.

Checked without finding an answer: the paper, its supporting PDF and supplemental tables, supplemental data S1 (no mouse lung spectra), the deposited .msf files, the raw headers and instrument methods (identical for S and T), and Europe PMC for other papers citing the accession.

## Unblock:

The submitter states what the S and T series are and how runs map to the five replicates (preparation, fraction, injection). At the same time, confirm that the lung came from the described male C57BL/6J cohort, with its treatment group and age. Then rebuild the mouse lung SDRF and have it reviewed again.

The second review also asks that sex, strain, age and developmental stage of the mouse lung rows be set to `not available` at the rebuild unless the submitter confirms them: they are inferred from the study's animal cohort.
