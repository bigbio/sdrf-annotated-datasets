# PXD054170 — annotation blocked

## Blocking issue

The study (Khoza et al., Int J Mol Sci 2025;26:1740, PMC11855517) compares urinary proteomes across eGFR stages in 81 Black South African ARK-cohort participants: Stage G1 n = 36, G2 n = 35, G3-G5 n = 10 (Table 1). The deposit holds 197 SCIEX TripleTOF 5600 SWATH runs named only by participant ID (`ARK0022.wiff` … ). No source maps any ARK ID to its eGFR stage, albuminuria status, age or sex, and 197 runs vs 81 participants means more than half the runs are unexplained (other cohort members, replicates or QC). Every factor value would have to be guessed, so the accession is blocked.

## Sources checked

1. **Paper full text and Tables 1-2** (`annotations/evidence/PXD054170/manuscript.txt`; PMC11855517 XML). These give group summaries only, and no ARK identifiers appear.
2. **Supplementary file** (`ijms-26-01740-s001.zip` → `ijms-3422874-supplementary.pdf`, via Europe PMC supplementaryFiles). Tables S1-S4 hold differential proteins, Dunn's tests, correlations and pathways, with no per-participant table.
3. **PRIDE record and files.** The protocols give no run map. The only search file is `20221114_ARK_All_Patients.sne` (Spectronaut, proprietary binary). The same format in the sibling deposit PXD046441 exposed no run conditions in readable byte ranges.
4. **Data availability.** Only PXD054170 is cited.

## Evidence needed

A run-level sample sheet linking each `ARK####.wiff` to eGFR stage (and age, sex, uACR), stating which of the 197 runs belong to the 81 analysed participants.
