# PXD081846 / IPX0018673000 - BLOCKED

**Project:** Proteomic response of *Enterobacter kobei* to pentavalent vanadium during wheat straw-supported bioreduction.
**Subproject IPX0018673002:** *E. kobei*, Orbitrap Astral, DIA.

## What the deposit contains
- One `protein.rar` (declared 8.37 GB) containing the RAW files, and a reference FASTA.
- The subproject description fully defines the design: whole-cell DIA proteomics with wheat straw, absence vs presence of 500 mg/L V(V), three biological replicates per treatment.

## Why no SDRF is proposed
The six RAW files exist only inside `protein.rar`; no separate file list is deposited. The archive cannot be enumerated from the deposit: repeated ranged downloads stopped at ~4.6 GB and the RAR header stream is truncated (CRC error), so only the first member name (`St_M_V500_3.raw`) is recoverable. The names of the other five runs (presumably St_M_1-3 and St_M_V500_1-2) are not verifiable, and an SDRF must name every file exactly.

The experimental design itself is clear; the blocker is file-level provenance.

## What would unblock it
A complete `protein.rar` or a plain list of the six RAW member names (St_M and St_M_V500, replicates 1-3).
