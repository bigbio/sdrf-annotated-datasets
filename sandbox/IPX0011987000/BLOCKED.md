# PXD064405 / IPX0011987000 - BLOCKED

**Project:** Proteomic study of hepatopancreas in early-maturing Chinese mitten crab (*Eriocheir sinensis*).
**Subproject IPX0011987002:** precocious (PE) vs normal (NE) female crabs, hepatopancreas, Orbitrap Astral, DIA.

## What the deposit contains
- Ten RAW archives `M2581143aP1` ... `M2581153aP1` (one number absent), all named only by instrument/sample IDs.
- DIA-NN `report.pg_matrix.tsv` / `pr_matrix.tsv` whose column names are the same run IDs/paths.
- Protocol: five biological replicates of PE and five of NE hepatopancreas.

## Why no SDRF is proposed
The design is 5 PE + 5 NE, but the deposit never maps the ten numbered runs to the two groups: no sample sheet, no group labels, no README, and the DIA-NN columns are run IDs without condition names. It is not stated which five runs are precocious and which five are normal, nor whether any run is a replicate/technical injection.

An SDRF would need the run-to-group map. Any 5/5 split (e.g. first five vs last five) would be fabricated.

## What would unblock it
A run-to-sample sheet giving, for each M25811xx ID, the group (PE vs NE), biological replicate number, and confirmation that all ten are hepatopancreas DIA runs.
