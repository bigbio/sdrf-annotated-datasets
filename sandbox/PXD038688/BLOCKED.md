# PXD038688: not ready for datasets/

The text below is the annotating agent's report.

# PXD038688: BLOCKED (no SDRF built)

Study: Li et al., New Phytologist 2025, doi 10.1111/nph.70192 (PMC12177273). Arabidopsis thaliana RAF24.

Deposit: 12 DDA phosphoproteome runs (20170418_*_p_{phx1_2,phx2_1,phx4_2,WT1}) and 16 TAP-HUB2 AP-MS BoxCar DIA runs
(20201016_HUB2tap_*; wt and pxk4, two time labels 14 and 23).

Reason: the replicate design of the phosphoproteome runs is not established by any source.
- Dataset S2 names three intensity columns per genotype (pxk1_2_1..3, pxk2_1_1..3, pxk4_2_1..3, WT_1..3); this
  counts runs as samples but does not say they are independent biological replicates.
- Methods and PRIDE state a data completeness filter of 5/8 samples, which does not fit 3 runs per genotype.
- No legend or method text gives n for the phosphoproteome. (n = 4 in Fig. 6 applies to the AP-MS pull-downs only.)

Sources read: PRIDE record and file list, Europe PMC full text, supplementary PDF and Datasets S1-S5.
Resolved: PXK1 = RAF18, PXK2 = RAF20, PXK4 = RAF24 (Dataset S2 readme).
To unblock: the authors' statement of how the 12 phosphoproteome samples were grown and prepared, and what the
14/23 labels of the AP-MS runs are (PRIDE protocol says seedlings harvested at ZT22).
