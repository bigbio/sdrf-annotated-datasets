# BLOCKED: IPX0006135000 — digestion enzyme not stated

No SDRF is provided. The Flag-IP comparison is clear, but the protease is absent.

## What the deposit contains

- 2 raw files `20221109_NO_Faims150um_S1.raw` and `S5.raw` on an Orbitrap Exploris 480.
- Protocol: HEK293T cells expressing Flag-EV or Flag-DHODH, anti-FLAG M2 immunoprecipitation, FLAG-peptide elution, then 'the elutes were digested and analyzed by LC-MS/MS'.
- No enzyme, modifications, tolerances or search engine are stated.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; the protocol does not name the protease. The S1/S5 file names also do not identify which is EV and which is DHODH.

## Unblock

The digestion and search protocol, and the file-to-construct mapping.
