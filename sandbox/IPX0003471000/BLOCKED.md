# BLOCKED: IPX0003471000 (PXD028213) — sample labels undefined

No SDRF is provided. The 15 boar-sperm DIA runs use three unrelated naming schemes that the deposit never defines.

## What the deposit contains

- `0098_DIA_E0_1..3`, `0098_DIA_E3_1..3` — 6 runs.
- `14736-CB1..3` — 3 runs.
- `0098-e0s1`, `e0s2`, `e0s4`, `e3s1`, `e3s2`, `e3s4` — 6 runs (the series skips `s3`).
- One Spectronaut `.sne` search file (`LM2020-0098-E.sne`); no sample sheet, no design table, no publication (PX XML has no PubMed id and the record is a bare "DIA of boar sperm with different treatment" with the single tag "capacitation").
- Protocol: reduced/alkylated, trypsin digest, DIA on Q Exactive HF; informatics: Spectronaut, Trypsin, Carbamidomethyl (C) fixed.

## Why no SDRF

The deposit never says what `E0` / `E3` mean (capacitation time points?), what `CB` is, what the `s1/s2/s4` series is, or how the three naming schemes relate to the same animals. Neither the raw headers nor the `.sne` expose sample/condition metadata, and the `e0s/e3s` series skips `s3`, so replicate numbering cannot be reconstructed. A factor value built from these tokens would be meaningless, and mapping them to capacitation states would be guessing.

## Unblock

A sample sheet giving the meaning of E0/E3, CB and the e0s/e3s series, the animal/replicate behind each file (including why s3 is missing), and confirmation of which runs belong to one experiment.
