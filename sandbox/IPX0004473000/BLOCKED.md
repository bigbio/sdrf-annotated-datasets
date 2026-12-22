# BLOCKED: IPX0004473000 — TMT channel map missing

No SDRF is provided. The three-group organoid design is clear, but the TMT channel assignment is not deposited.

## What the deposit contains

- 1 raw file `S8357TQ_03_7.zip` (plus `search.zip` and the project XML) on an LCQ Deca XP Plus.
- Protocol: mouse intestinal organoids infected with virulent (group D) and attenuated (group F) *Listeria monocytogenes* and a control (group B), three replicates per group; trypsin digestion, TMT labelling, LC-MS/MS.
- No TMT plex size and no channel-to-sample table.

## Why no SDRF

TMT rows are per channel. The deposit gives three groups x three replicates but neither the plex nor which reporter channel holds which sample, so nine sample rows cannot be assigned to the run's channels without guessing.

## Unblock

The TMT plex and the channel-to-sample table for the run, with the group of each channel.
