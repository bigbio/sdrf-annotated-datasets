# PXD012821: BLOCKED (draft SDRF held)

Reason: the public sources label biological replicates R1-R3 within each of the four HUNTER experiments, but do not establish that R1 (or R2, R3) is the same biological sample across experiments. The draft SDRF in this folder uses three source names (`Ath_Col8_leaf_R1` to `R3`) for all 40 runs, which assumes that identity. Giving each experiment its own names would instead assert independent samples, which is not established either.

## What was checked
- PRIDE record and files: https://www.ebi.ac.uk/pride/archive/projects/PXD012821
- The publication (PMID 31471496), the deposited sample sheets, MaxQuant settings, search summaries and method files read from the raw archives. A sample-sheet note ("from 200ug experiment") may support some shared aliquots, but not all four relationships.

## What would unblock it
The submitters stating, for each run, which leaf preparation it came from. The SDRF can then be corrected if needed and moved to `datasets/PXD012821/`.

## Draft
`PXD012821.sdrf.tsv` (40 rows) passes `parse_sdrf validate-sdrf`. Its evidence and provenance files are kept beside it. The provenance record holds an agent review that passed the draft with this assumption listed as a minor finding; do not read that as resolving the point above. Do not use `source name` here for paired analysis across experiments.
