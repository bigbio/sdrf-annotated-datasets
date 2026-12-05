# PXD043416 / IPX0006650000 - BLOCKED

**Project:** Huangxueyishen formula attenuates chronic renal failure via p38/MAPK (rat kidney, label-free proteomics, Orbitrap Fusion Lumos).
**Subproject IPX0006650001:** same title.

## What the deposit contains
- Ten RAW files named only `1.raw` ... `8.raw`, `29.raw` and `BLANK.raw`, plus a Proteome Discoverer `.msf`.
- Protocol: kidney tissue lysis, DTT/IAA reduction-alkylation, trypsin digestion, label-free LC-MS/MS.
- Project summary: HXYS treatment of chronic renal failure rats.

## Why no SDRF is proposed
The run names are bare numbers; nothing maps `1`-`8`/`29` to control, CRF model or HXYS-treated groups, states how many groups/replicates exist, or says what `BLANK` is (injection blank vs biological sample). The `.msf` is the only search output and is not exposed as a table.

With three plausible arms and 9 numbered runs plus a blank, any group assignment would be invented.

## What would unblock it
A run-to-group table (control / CRF / HXYS, with replicates) and the meaning of `BLANK.raw`.
