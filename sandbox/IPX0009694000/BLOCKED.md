# BLOCKED: IPX0009694000 (PXD055792) — TMT channel map and group assignment missing

No SDRF is provided. The study is TMT 10-plex but the deposit gives neither channels nor the low/high drip-loss assignment.

## What the deposit contains

- 10 raw files `HFX1_pig_muscle_1..10.raw` on a Q Exactive HF-X.
- Description: comparative proteomics of longissimus thoracis et lumborum from Duroc pigs with extremely low vs high drip loss.
- Protocol: TMT 10-plex labelling, 120-min gradient, HCD fragmentation. No sample sheet, no channel map, no statement of how many animals per group or which run/channel belongs to which group.

## Why no SDRF

A TMT SDRF row is one reporter channel per run, so each run needs its 10-plex channel-to-sample map. The deposit provides neither the channel assignment nor the low/high drip-loss grouping, and it is unclear whether the ten files are ten TMT experiments, fractions, or something else.

## Unblock

The TMT plex and channel-to-sample table for each run, the low/high drip-loss group of each sample, and confirmation of what the ten files represent.
