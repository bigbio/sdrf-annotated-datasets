# BLOCKED: IPX0019880000 — no data processing protocol and unclear design

No SDRF is provided. The PA interactome runs are present, but the processing protocol is empty and the conditions are not mapped.

## What the deposit contains

- 5 raw files `ZC24_duplication_1/2`, `SN13_duplication_1`, `1226_duplication_1`, plus per-run peptide CSVs, on an electrospray instrument.
- Protocol: NPTr cells infected with G1 or G4 EA H1N1 virus, nuclear fractions, anti-PA immunoprecipitation.
- dataProcessingProtocol is empty; the `ZC24`/`SN13`/`1226` tokens and the duplication numbering are not defined.

## Why no SDRF

No enzyme or search settings are deposited, and the five runs cannot be assigned to virus strain/time point/duplicate without guessing.

## Unblock

The LC-MS/MS search protocol and a per-file table of virus strain, time point and replicate.
