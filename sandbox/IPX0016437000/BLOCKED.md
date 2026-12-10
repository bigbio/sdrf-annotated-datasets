# BLOCKED: IPX0016437000 (PXD076434) — archived runs are mislabelled and two platforms are mixed

No SDRF is provided. Six of the 27 runs are delivered as RAR archives whose internal run names do not match the archive labels, and the dataset mixes two instrument platforms.

## What the deposit contains

- 27 intended runs: ctrl / crs / sd x {brain, btf, serum} x 3 replicates.
- 21 are Thermo `.raw` files on an Orbitrap Exploris 480 (raw header method `...Exploris03200...`, FAIMS method). 6 are RAR archives (`ctrl-btf-1..3.rar`, `ctrl-serum-1..3.rar`) containing Bruker `.d` directories acquired 2024-11-16 on a timsTOF (`HT-SKY-ZZCCZF-20241111-...d`).
- The archive labels contradict their contents: `ctrl-btf-1.rar` contains `...ctrl-btf2_Slot1-14_1_4392.d`, while `ctrl-btf-2.rar` contains `...ctrl-btf1_Slot1-13_1_4391.d`. The `ctrl-serum` archives expose no `.d` name in the readable header region.
- The protocol defines ctrl vs chronic restraint stress (CRS) vs sleep deprivation (SD) and says "brain tissues as well as tissue fluids were collected", but never defines the `btf` compartment, and the deposit has no sample sheet.

## Why no SDRF

A row needs one identifiable raw run per sample. For six samples the only deposited object is a RAR whose internal run name is swapped relative to the archive name (or not readable), and those six also come from a different instrument/acquisition batch than the other 21. Assigning `ctrl-btf-1.rar` to sample ctrl-btf-1 would contradict its contents, and mapping the two platforms into one 3 x 3 x 3 design would be guesswork. The `btf` tissue also has no definition in the deposit.

## Unblock

The six ctrl archives unpacked to their individual `.d` runs with correct sample labels, confirmation of which platform each of the 27 samples was acquired on (and whether the two platforms are comparable), and a definition of `btf` (brain tissue fluid / interstitial fluid?).
