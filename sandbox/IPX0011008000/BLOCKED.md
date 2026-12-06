# PXD061297 / IPX0011008000 - BLOCKED

**Project:** Kasumi-1 differentiation by PMA and G-CSF.
**Subproject IPX0011008001:** Kasumi-1 cells, Q Exactive, TMT.

## What the deposit contains
- Three raw archives `raw1/raw2/raw3 H1807043A.zip` and a TMT proteomics report.
- The report's `all proteins.csv` has only three corrected reporter channels and three group labels (O, P, PG), with no replicate columns; comparisons are O-P, O-PG, P-PG.

## Why no SDRF is proposed
The TMT design is not defined: the deposit does not state whether the three raw archives are three fractions of one TMT run or three separate runs, which reporter channel corresponds to O, P and PG, or whether O/P/PG (presumably control/PMA/PMA+G-CSF) have any biological replication. The report's three channels have one value per group and no replicate structure.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`. With three unlabelled raw archives and no channel table, any assignment would be fabricated.

## What would unblock it
The TMT channel map (which channel is O/P/PG), the number of biological replicates and how they were multiplexed, confirmation of what O/P/PG mean, and whether raw1-3 are fractions or separate runs.
