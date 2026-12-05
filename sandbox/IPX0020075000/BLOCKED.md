# PXD085341 / IPX0020075000 - BLOCKED

**Project:** Proteome of *Paracoccus denitrificans* SD1 under low C/N, sufficient C/N, and low C/N with mycelia addition.
**Subproject IPX0020075001:** same title (Orbitrap Astral, DIA-PASEF).

## What the deposit contains
- One 13.7 GB archive `raw data.d.zip` containing nine Bruker `.d` runs:
  `MKK2606431_P1_1_B-H4`, `MKK2606432_P2_2_B-H5`, ..., `MKK2606439_P9_9_B-H12`.
- A `peptides.zip` search output.
- No run-level files are exposed outside the archive.

## Why no SDRF is proposed
The nine run names carry only `P1`-`P9` and `B-H4`-`B-H12`, with no condition label. The project names three conditions (low C/N, sufficient C/N, low C/N + mycelia) but does not say which runs belong to which condition, how many replicates exist, or what `P`/`B-H` mean. The inner `SampleInfo.xml` files are the only possible source, but no sample sheet or group table is deposited.

With 9 runs and 3 conditions, any 3+3+3 assignment (sequential, interleaved, etc.) would be a guess.

## What would unblock it
A run-to-condition table for the nine `.d` runs (low C/N / sufficient C/N / low C/N + mycelia, replicates), or the sample metadata from `SampleInfo.xml`.
