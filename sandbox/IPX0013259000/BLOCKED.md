# BLOCKED: IPX0013259000 (PXD068440) — file labels undefined and the PC12 layer is not uploaded

No SDRF is provided. The three subprojects mix an undefined mouse file-numbering scheme with a PC12 layer whose raw files are almost all zero-byte placeholders.

## What the deposit contains

- IPX0013259002 — CH peptide composition: 6 MCX fractions (`MCX-1..6.raw`), PEAKS de novo search. No groups.
- IPX0013259003 — APP/PS1 mice injected with CH: protocol defines WT-vehicle, APP/PS1-vehicle and APP/PS1-CH groups in hippocampal tissue; 11 raw files are named only `1-0.raw`, `1-1.raw` ... `1-10.raw`, with no mapping from file number to group/replicate.
- IPX0013259004 — PC12 cells: protocol defines CON, MOD, MOD-CH and MOD-KAPGLLPR groups; 33 raw entries named `20230429-PC12-{CON,CBL,K,MK}{1..3}-{1,2}` (plus duplicate-looking re-export names), of which 29 are zero-byte. The filenames' `CBL`/`K`/`MK` tokens are not defined in the protocol, and no mapping to CON/MOD/CH/KAPGLLPR is given.
- PX XML: two different instruments listed across subprojects; no publication found for this dataset.

## Why no SDRF

The proteomics layers cannot be expressed: in the mouse layer the 11 files cannot be assigned to the three groups, and in the PC12 layer most runs have no data and the group tokens do not match the protocol's group names. Only the CH peptide-composition layer (6 MCX fractions of one hydrolysate) is complete, but submitting only that would misrepresent a study whose other two layers are missing.

## Unblock

The file-number -> group/replicate map for the APP/PS1 layer, the meaning of CBL/K/MK and the full set of PC12 raw files (or confirmation of which runs remain), plus the enzyme/digestion protocol for each layer.
