# PXD054170 annotation report

**Status: BLOCKED.** No SDRF was built. See `annotations/PXD054170.BLOCKED.md` for every source checked.

## Why

The study (Khoza et al., Int J Mol Sci 2025;26:1740, PMC11855517) compares urinary proteomes across eGFR stages in 81 Black South African ARK-cohort participants: Stage G1 n = 36, G2 n = 35, G3-G5 n = 10 (Table 1). The deposit holds 197 SCIEX TripleTOF 5600 SWATH runs named only by participant ID (`ARK0022.wiff` … ). No source maps any ARK ID to its eGFR stage, albuminuria status, age or sex, and 197 runs vs 81 participants means more than half the runs are unexplained (other cohort members, replicates or QC). Every factor value would have to be guessed, so the accession is blocked.

## What would unblock it

A run-level sample sheet linking each `ARK####.wiff` to eGFR stage (and age, sex, uACR), stating which of the 197 runs belong to the 81 analysed participants.

Evidence copies: `annotations/evidence/PXD054170/`. Not committed.
