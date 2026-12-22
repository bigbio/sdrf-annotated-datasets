# BLOCKED: IPX0004090000 (PXD031599) — TMT channel map missing

No SDRF is provided. The subproject is a single TMT experiment split into 10 fractions, with no channel-to-sample map.

## What the deposit contains

- 10 raw files `P20201003387_F1..F10.raw` — 10 LC-MS fractions of one TMT-labelled pepper-fruit sample set.
- Description: "TMT-labelled proteome of pepper fruits treated with Heat stress"; Q Exactive per PX XML, but the experiment/informatics protocol fields of the record are empty.

## Why no SDRF

A TMT SDRF needs one row per reporter channel per run, so each run requires a channel-to-sample table. The deposit gives no TMT plex, no sample sheet and no channel assignment; the 10 files are fractions of the same labelled pool, and the heat-stress vs control channel layout cannot be reconstructed from the file names.

## Unblock

The TMT plex and channel map (which channel is each control/heat-stress sample and replicate) plus the fractionation chemistry.
