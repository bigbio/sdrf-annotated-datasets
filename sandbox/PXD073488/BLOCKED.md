# PXD073488: BLOCKED (incomplete: 18 of 34 runs not annotated)

## Annotated
16 global-proteome runs (HepG2 and HT-1080, DMSO vs NCGC-6782, 4 runs each):
datasets/PXD073488/PXD073488.sdrf.tsv

## Not annotated
DMSO_NCGC1607_{100nM,1uM}_6uL_{1-3}.raw, DMSO_noCpd_6uL_{1-3}.raw,
KRASi_NCGC1607_{100nM,1uM}_6uL_{1-3}.raw, KRASi_noCpd_6uL_{1-3}.raw
(ActivX ATP-probe chemoproteomic runs; the deposited Spectronaut report has Biotin:Thermo-88310 peptides).

## Reason
- The paper and SI describe one chemoproteomic experiment: HEK293LX lysate with DMSO or NCGC-6782 at 0.1 and 1 uM.
  Neither mentions NCGC1607 or a "KRASi" arm.
- The deposited report shows no LATS1 inhibition in any NCGC1607 sample, whereas Dataset S3 reports 80% (0.1 uM)
  and 96% (1 uM) for NCGC-6782. These runs are not the source of Dataset S3.
- Raw headers: project folder "20250617_Michelle_Kinativ", Aurora Ultimate 90-min DIA method (the same as the
  global runs); the SI chemoproteomic method uses a different (CoAnn 30 cm) column.
- The record's HEK293LX statement therefore cannot safely be applied. Cell line or lysate source and the
  meaning of "KRASi" (cell pretreatment, lysate additive, or a KRAS-mutant line) are not stated anywhere read.

## What would unblock it
The submitter states, for the 18 runs: the cell line or lysate source; what "KRASi" is (compound, dose, duration,
cells or lysate); the identity of NCGC1607; the digest and ATP-probe conditions; and which replicates are biological.
Alternatively the submitter replaces them with the NCGC-6782 runs behind Dataset S3.
