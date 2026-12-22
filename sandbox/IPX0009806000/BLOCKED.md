# BLOCKED: IPX0009806000 — unreplicated enrichment runs with ambiguous controls

No SDRF is provided. Three singly-run enrichments are present, with no replicates and ambiguous naming.

## What the deposit contains

- 3 raw files `MS_Control_Kglu_enrich_240427.raw`, `MS_Control_Kmal_enrich_240418.raw`, `MS_Control_Ksucc_enrich_240422.raw` on an Orbitrap Fusion.
- Protocol: *Mycolicibacterium smegmatis*, three acidic-lysine acyl enrichments; MaxQuant with trypsin/P.
- Each enrichment has exactly one run; `Control` is not defined.

## Why no SDRF

The three runs are different enrichment chemistries rather than biological groups, and none is replicated. Whether `Control` means an unenriched control or the control for each acyl type is not stated, so the design cannot be represented without guessing.

## Unblock

A per-sample table defining the enrichment, the control and the replicate structure.
