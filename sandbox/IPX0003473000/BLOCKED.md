# BLOCKED: IPX0003473000 — undefined sample tokens across two subprojects

No SDRF is provided. Three runs across two subprojects carry tokens (`H3`, `HN1`) that the record does not define.

## What the deposit contains

- Subproject 1: `20210322_CaoXinyi_E05_2uL_02_H3.raw`, `20210322_CaoXinyi_E02_2uL_01_HN1.raw` (LTQ Orbitrap).
- Subproject 2: `20210403CXY-E4_NGI.raw` (Orbitrap Fusion).
- Protocol: Huh7 nascent glycoproteome with AHA labelling, NGI-1 vs DMSO, on-bead trypsin digestion.
- `H3` and `HN1` are not defined, and the three runs do not give a complete NGI-1/DMSO replicate set.

## Why no SDRF

The group identity of each run cannot be established from the tokens, and the subprojects use different instruments. Mapping them to NGI-1/DMSO would be guesswork.

## Unblock

The definition of `H3`/`HN1`, the treatment of each run, and the replicate structure.
