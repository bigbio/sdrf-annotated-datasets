# PXD069645 / IPX0013767000 - BLOCKED

**Project:** Regulation of enrofloxacin resistance in bovine *Pasteurella multocida* by quorum-sensing C6 acyl-homoserine lactone.
**Subproject IPX0013767001:** *P. multocida* subsp. *multocida* Anand1_cattle, lung, Orbitrap Astral, DIA.

## What the deposit contains
- Fifteen RAW zip runs and a `README.md` mapping them to sample names and five groups:
  - Pm_YQ_1..3 (runs 217-219)
  - Pm_E1_1..3 (runs 223-225)
  - Pm_E2_1..3 (runs 229-231)
  - Pm_G1_1..3 (runs 235-237)
  - Pm_G2_1..3 (runs 241-243)
- Project description and the linked paper (PMID 41668883 / PMC12883784) define only three groups: Pm-YQ (control), Pm-E1 (0.125 ug/mL enrofloxacin), Pm-E2 (0.5 ug/mL enrofloxacin + 200 uM C6), each with three biological replicates.

## Why no SDRF is proposed
Two of the five deposited groups, Pm_G1 and Pm_G2, are not defined anywhere: the README gives only the labels, and neither the project description nor the paper mentions G1/G2. It is not stated what treatment or condition they represent, nor whether they belong to this experiment at all. Six of the fifteen runs therefore have no assignable experimental variable.

The three defined groups (YQ, E1, E2) could be annotated, but an SDRF covering only 9 of the 15 deposited runs would misrepresent the file set, and including G1/G2 as opaque "G1"/"G2" factor levels would not tell a reuser what was compared.

## What would unblock it
The definition of Pm_G1 and Pm_G2 (treatment/condition and replicate structure), or confirmation that they belong to a different experiment and should be excluded — in which case the YQ/E1/E2 SDRF can be completed for the remaining nine runs.
