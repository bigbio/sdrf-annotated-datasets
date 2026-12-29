# BLOCKED: IPX0008429000 — iTRAQ channel labels are placeholders

No SDRF is provided. The iTRAQ scheme is stated but the sample names in the channel table are literally `xxx`.

## What the deposit contains

- 15 raw/search files from `20210601_PR1_21050013_3iTRAQ_f1` … on a Q Exactive Plus.
- Protocol: *Enterobacter* sp. Z1, trypsin digestion, iTRAQ Reagent-8 plex labelling, LC-MS/MS.
- The labelling line reads: `xxx,113; xxx, 114; xxx, 115; xxx, 116; xxx, 117; xxx, 118`, i.e. all sample names are placeholders.

## Why no SDRF

An iTRAQ row is one reporter channel. Channels 113–118 are listed but their sample identities and groups are missing, so no biological annotation can be attached to any channel.

## Unblock

The channel-to-sample table with real sample names and the group design.
