# BLOCKED: IPX0005917000 (PXD040137) — layer tokens and design undefined

No SDRF is provided. The 12 runs carry `LQ`/`LPSc` and `AF293`/`ITR_AF` tokens that the deposit never defines.

## What the deposit contains

- 12 Bruker `.d.zip` runs: `ZD069LQ_{AF293,ITR_AF}_*` and `ZD069LPSc_{AF293,ITR_AF}_*`, three each.
- Description: first lysine succinylome screen in Aspergillus fumigatus and triazole resistance; PX XML timsTOF Pro, PMID 37138872.
- Protocol describes LC-MS only; no sample sheet, no definition of LQ vs LPSc, and no statement of which runs are proteome vs succinylome, nor of the itraconazole treatment scheme.

## Why no SDRF

`LQ`/`LPSc` look like two layers (proteome vs succinyl-proteome) but are not defined, and `ITR_AF` presumably itraconazole-treated AF293 but is not stated. Without a design table the factor, enrichment and modification columns cannot be assigned per run.

## Unblock

Definitions of LQ/LPSc and AF293/ITR_AF, the treatment scheme, and the enrichment/modification used for each layer.
