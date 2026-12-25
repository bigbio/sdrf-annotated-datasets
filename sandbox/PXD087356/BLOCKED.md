# PXD087356 - human heart failure vs non-failing donor hearts (DIA)
Status: BLOCKED - run-to-group assignment conflicts between sources.
- 22 raw files, 22 donors. The deposited Spectronaut setup labels runs 01-06 "Control" and 07-22 "HFpEF+HFrEF" (6 vs 16).
- The paper (Table 1, Figure 1 legend) and the PRIDE description state 8 controls and 14 heart failure.
- The deposited Candidates.tsv has 358 proteins at p<0.05, the number the paper reports, so the published analysis used 6 vs 16.
- Which two of runs 07-22 would be the other controls is not stated; no run-to-donor map is deposited, so Table 1 demographics cannot be joined to runs either (Y-protein detection does not follow the table order).
- To unblock: submitter confirms the group of each run (ideally the donor number per raw file).
- Sources: PRIDE record and file list, Europe PMC full text PMC13859322 (incl. Table 1), Spectronaut setup.txt, protein pivot, Candidates.tsv. Not read: supplement zip, .sne.
