# BLOCKED: IPX0007335000 (PXD046302) — digestion enzyme not stated

No SDRF is provided. The design is clear (Bacillus pumilus CK vs TSNAs, 3 replicates each, DIA on a timsTOF Pro2) but the required digestion enzyme is absent.

## What the deposit contains

- Six zips, one per run: `CK-1..3.zip`, `TSNAs-1..3.zip`, each containing a Bruker `.d` (`analysis.tdf`, method files, SampleInfo.xml).
- Protocol: bacteria cultured in TSNAs medium, harvested at log phase for protein extraction; DIA data analysed with DIA-NN v1.8.1 library-free against the B. pumilus proteome. DPP names no protease, and the SPP stops at cell harvest — no digestion, reduction or alkylation step is described.
- PX XML: timsTOF Pro2; no publication id.

## Why no SDRF

`comment[cleavage agent details]` is required and permits only `not applicable` as a reserved word, so it cannot be `not available`. No source states the protease, so the column cannot be filled honestly. The group/replicate design itself is unambiguous.

## Unblock

The digestion protocol (enzyme and missed cleavages), plus confirmation that each zip is one run.
