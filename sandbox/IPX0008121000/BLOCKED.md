# BLOCKED: IPX0008121000 (PXD049461) — iTRAQ channel map missing

No SDRF is provided. The subproject is an 8-plex iTRAQ experiment with no deposited channel-to-group map.

## What the deposit contains

- 45 raw runs, 3 experiments x 15 SCX fractions: `P17081_1_F1..F15`, `P17081_2_F1..F15`, `P17081_3_F1..F15`.
- Raw header: Q Exactive (Orbitrap), method `PID_gradient_UDP_column_60min_300ulmin_foriTRAQ.meth`.
- Protocol: peptides labelled with the 8-plex iTRAQ reagent, SCX-fractionated, Q Exactive DDA.
- Paper (PMID 38396823, IJMS 2024): five groups (control, model, AEE, ASA, Eug); liver samples pooled from three rats per group, giving three biological replicates. It states the 8-plex labelling but never gives the channel assignment, and its proteomics search section names MASCOT/Proteome Discoverer rather than a per-channel design.
- The deposited search files are Proteome Discoverer `.msf` bundles; the subproject has no sample sheet, design table or channel map.

## Why no SDRF

An iTRAQ SDRF row is one reporter channel of one run, so each experiment needs its 113-121 channel-to-group map (and the role of the unused channels). The deposit gives no basis for assigning control/model/AEE/ASA/Eug to specific channels in `P17081_1/2/3`, and guessing would fabricate the design.

## Unblock

An iTRAQ design table for each of the three experiments: reporter channel -> group, which channels were used/unused, and confirmation that the three experiments are the three biological replicates.
