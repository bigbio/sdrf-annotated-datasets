# PXD063440: not ready for `datasets/`

The SDRF (47 rows) failed its second independent review, after one repair pass. It covers all 47 run directories in the three deposited zips.

**Open important findings**

1. Rows 6 to 41 number the 12 flow-rate runs of each protein as technical replicates 1 to 12. These are different acquisition conditions. Fix: set `comment[technical replicate]` to 1 on all rows, keep `factor value[flow rate]` and one source name per protein. `sdrf-tools structure` will then report `duplicate-row-coordinate`, and `sdrf-tools build` refuses this layout.
2. Rows 30 to 41 (protein mix) have `characteristics[organism]` `not applicable` although the species are known. Fix: three `characteristics[organism]` columns (*Saccharomyces cerevisiae* first, then *Homo sapiens*, *Bos taurus*), which `sdrf-tools build` cannot write.

Minor findings: the mix-row buffer, the use of `spiked compound` columns for the sample's own proteins, and a stale limitation sentence.

**What would unblock it:** apply the fixes (or a maintainer decides how to lay out rows that the build tool rejects), then pass a new independent review.
