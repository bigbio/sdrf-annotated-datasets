# PXD046441 — annotation blocked

## Blocking issue

The study (Govender et al., Clin Proteomics 2024;21:13, PMC10893729) is a case-control comparison within the ARK cohort. Its Table 1 has 24 cases with hypertension-associated albuminuria and 49 normotensive controls. The deposit holds 81 SCIEX TripleTOF 5600 SWATH runs named only by participant ID (`ARK0001.wiff` … ). No source says which ARK ID is a case and which a control, and 81 runs vs 73 participants leaves 8 runs unexplained. The disease/condition factor and the per-participant demographics (age, sex) cannot be assigned without guessing, so the accession is blocked.

## Sources checked

1. **Paper full text and Table 1** (`annotations/evidence/PXD046441/manuscript.txt`; PMC10893729 XML). These give only group-level characteristics, and no ARK identifiers appear anywhere in the text.
2. **Supplementary Material 1** (`12014_2024_9458_MOESM1_ESM.docx`, via Europe PMC supplementaryFiles). It holds differential-protein tables only, with no per-participant table.
3. **PRIDE record and files.** The sample and data protocols give no run map. The only search file is `ARK_Study_Melanie.sne` (Spectronaut, 5.7 GB, proprietary). A range-read of its first 4 MB and last 6 MB found no run names or condition labels.
4. **Data availability.** Only PXD046441 is cited.

## Evidence needed

A table mapping each `ARK####` run to case/control status (plus age and sex), for example the Spectronaut condition setup exported as text, or an author-supplied sample sheet. The table should also explain the 8 runs beyond the 73 participants.
