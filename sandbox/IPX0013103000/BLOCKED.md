# PXD067515 / IPX0013103000 - BLOCKED

**Project:** DIA proteomic analysis of protein expression alterations induced by *Brucella* 16M LPS treatment in goat male germline stem cells.
**Subproject IPX0013103001:** *Capra hircus*, Orbitrap Astral, DIA.

## What the deposit contains
- Eight RAW runs: `Astral-1_8_FPEP24H000241-1A/-2A`, `000242-1A/-2A`, `000243-1A/-2A`, `000244-1A/-2A`.
- DIA-NN `report.pg_matrix.tsv` and `report.pr_matrix.tsv` whose eight sample columns are exactly those run names.
- Project description: "OeBLOC1S1 or CAG mGSCs-I-SB cells were treated with 16M LPS or left untreated for 24 h. Protein samples were collected for sequencing (n=2)."

## Why no SDRF is proposed
The description implies four conditions (OeBLOC1S1 vs CAG, each with LPS vs untreated) with n=2, and the eight runs form four numbered pairs (241-244, each `-1A`/`-2A`). But the deposit never states which of 241/242/243/244 is which condition: it is not said whether 241 is OeBLOC1S1+LPS and 242 OeBLOC1S1-untreated (or the reverse), nor whether 243/244 are the CAG pair, nor in what order. The DIA-NN report columns carry only run IDs.

An SDRF needs one row per run with a genotype/treatment assignment. Any mapping of the four pairs to the four conditions would be a guess among 24 possible assignments, and the factor values of every row would be fabricated.

## What would unblock it
A run-to-condition sheet: for 000241-000244, the cell background (OeBLOC1S1 or CAG), LPS treatment (treated/untreated), and which of `-1A`/`-2A` is replicate 1 vs 2 (or whether they are technical injections).
