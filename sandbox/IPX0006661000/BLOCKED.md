# BLOCKED: IPX0006661000 — instrument conflict and undefined group tokens

No SDRF is provided. The deposit disagrees on the instrument, and the `ConT`/`LT` tokens are not defined.

## What the deposit contains

- 6 raw files `TEclipse_FAIMS_LFQ_QYW004_ConT_1/2/3` and `_LT_1/2/3`.
- iProX lists the instrument as an Orbitrap Eclipse, while the sample and data protocols describe a Q Exactive HF-X.
- Protocol: mouse endothelial cell-derived EVs under inflammatory stimulation vs control; DTT reduction and trypsin digestion.

## Why no SDRF

The instrument cannot be stated unambiguously from the conflicting sources, and `ConT`/`LT` are not defined anywhere in the record, so the factor values would be guesses.

## Unblock

The actual acquisition instrument, the definition of `ConT` and `LT`, and a per-file condition table.
