# PXD035402: run list missing

*Prochlorococcus marinus* MED4, light or darkness with 0, 100 nM or 5 mM glucose, three replicates each (18 runs).

The raw files are only numbered (M1 to M18). Neither PRIDE nor the paper (PMC10100731) says which sample each one is.
The draft SDRF holds a **reconstructed** assignment: peptide areas of the runs were compared with the 18 named samples
of Tables S2 and S4. The best order is L, LGnM, LGmM, D, DGnM, DGmM for replicate 1, then 2, then 3.

Support in bootstrap samples:

| Data | Support |
| --- | --- |
| All pooled | 94 % |
| Time window 1 | 79-82 % |
| Time window 2 | 63-66 % |
| Marinobacter proteins only | 71-72 % |
| MED4 proteins only | 37-39 % |

The replicate blocks and the 5 mM runs are firm. Light with 100 nM glucose and darkness without glucose are easily
exchanged, and swapping M2 and M16 slightly raises the total score.

**To unblock:** the authors give the condition and replicate of each file M1 to M18. All other values of the draft passed
an independent review.
