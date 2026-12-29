# PXD035842 annotation report
Status: BLOCKED (run-to-condition mapping cannot be established). No SDRF built.

- Deposit: 62 single-shot diaPASEF files (A_01..A_31, B_01..B_31; A and B share autosampler positions) and 24 library fraction files (R1/R2 x F01-F12, pool of all samples).
- Paper design: HUVEC (pooled donors, PromoCell), 8 groups (control, JQ1, TNFalpha, TNFalpha+JQ1, each with and without shear stress), 4 biological replicates each = 32 samples. Only sample numbers 01-31 are deposited.
- No source links a sample number to a group: PRIDE record and protocols, paper text and figure legends, Spectronaut report (column headers are file names only), readable parts of the Spectronaut .sne (first 20 MB and last 20 MB of 9.6 GB).
- The deposited report also has columns C_24 and D_24 (not deposited as raw) and lacks B_24 (deposited), so the run set itself is not fully consistent.
- Protein markers in the report do not separate 8 groups of 4; a data-derived assignment would be a guess.
- Supplement: the paper lists Figures S1-S5 and result tables. MDPI returned HTTP 403; Europe PMC supplementaryFiles returned HTTP 500 and then timed out with partial data.
- Unblock: the authors' sample sheet mapping A/B_01-31 to condition and replicate (and which of the 32 is missing).
