# PXD051751 / IPX0008680000 - BLOCKED

**Project:** Proteome sequencing of *Zanthoxylum armatum* at different developmental stages (fruits).
**Subproject IPX0008680001:** *Z. armatum*, Q Exactive HF, TMT.

## What the deposit contains
- Ten RAW runs `480_FFRA21H003711-1A` ... `_3720-1A`, plus PeptideGroups/Proteins txt and XML.
- Protocols: samples collected once a month for five collections; PD 2.4; structured fields say `sampleVal=15`, `replicateVal=3`, TMT.

## Why no SDRF is proposed
The structured design says 15 samples (five monthly stages x three replicates) analysed with TMT, but only ten RAW runs are deposited, and there is no TMT channel map or run-to-stage/plex table. It is not stated which channels hold which monthly stage/replicate, how 15 samples fit into the TMT plex(es), or whether the ten runs are fractions, separate plexes, or a subset.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`; with a 15-vs-10 mismatch and no channel table, any annotation would be fabricated.

## What would unblock it
The TMT design: plex size(s), channel -> (monthly stage, replicate) map, and how the ten RAW runs correspond to the plexes/fractions, reconciling the stated 15 samples.
