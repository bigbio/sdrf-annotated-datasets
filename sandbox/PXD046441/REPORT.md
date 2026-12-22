# PXD046441 annotation report

**Status: BLOCKED.** No SDRF was built. See `annotations/PXD046441.BLOCKED.md` for every source checked.

## Why

The study (Govender et al., Clin Proteomics 2024;21:13, PMC10893729) is a case-control comparison within the ARK cohort. Its Table 1 has 24 cases with hypertension-associated albuminuria and 49 normotensive controls. The deposit holds 81 SCIEX TripleTOF 5600 SWATH runs named only by participant ID (`ARK0001.wiff` … ). No source says which ARK ID is a case and which a control, and 81 runs vs 73 participants leaves 8 runs unexplained. The disease/condition factor and the per-participant demographics (age, sex) cannot be assigned without guessing, so the accession is blocked.

## What would unblock it

A table mapping each `ARK####` run to case/control status (plus age and sex), for example the Spectronaut condition setup exported as text, or an author-supplied sample sheet. The table should also explain the 8 runs beyond the 73 participants.

Evidence copies: `annotations/evidence/PXD046441/`. Not committed.
