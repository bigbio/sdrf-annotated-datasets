# PXD044473 / IPX0006889001 - BLOCKED

**Project:** Succinylation of SERCA2a at K352 in septic cardiomyopathy (rat heart, timsTOF Pro).
**Subproject IPX0006889001:** same title.

## What the deposit contains
- Four `T480_FAIMS..._Aa/Ab/Ba/Bb.raw` runs.
- Ten `QD065LPSc_{C1,C4,C10,C14,E1,E2,E9,E2_4.27,...}.d.zip` runs, with animal codes and run dates (4.13, 4.27, 4.30, 5.2).
- Two search archives; protocol: heart tissue from control (n=4) and LPS-treated (n=4) rats, label-free succinylome.

## Why no SDRF is proposed
The protocol describes 4 control + 4 LPS animals, but the deposited runs are 4 `T480` A/B runs plus 10 `QD065` C/E runs (including a second E2 on a different date). Nothing maps the C/E animal codes to the 4+4 design, says what the `T480_FAIMS` A/B runs are (proteome vs succinylome, or a second experiment), or explains the extra/duplicate runs.

Any grouping of 14 runs into control/LPS and assay types would be invented.

## What would unblock it
A run-to-sample table for all 14 files: which C/E/T480 runs are control vs LPS, which assay they belong to, and the replicate structure.
