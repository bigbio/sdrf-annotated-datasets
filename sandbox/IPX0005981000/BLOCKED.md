# PXD040378 / IPX0005981000 - BLOCKED

**Project:** Large-scale quantitative proteomics during somatic embryogenesis in *Larix olgensis*.
**Subproject IPX0005981002:** three stages (PEC, SEM, CE), Q Exactive, TMT10plex.

## What the deposit contains
- Nine RAW fractions `P20191001691_F1.raw` ... `_F9.raw` and one Proteome Discoverer `.msf`.
- Protocol: TMT10plex labelling of three developmental stages (primary embryogenic callus PEC, single embryo SEM, cotyledon embryo CE); Mascot/PD search; TMT10plex fixed and variable modifications.

## Why no SDRF is proposed
The nine RAW files are LC fractions, not samples. The deposit gives no TMT channel map: it does not state which of the ten TMT10plex channels hold PEC, SEM and CE (or their replicates), nor how the three stages are distributed across the 10-plex. The `.msf` is a search-result database with generic reporter channels, and the run names carry only F1-F9.

An SDRF for TMT needs one row per (sample, TMT channel) with `comment[label]`; with three stages, no replicate count and no channel table, any channel assignment would be fabricated.

## What would unblock it
The TMT10plex design: channel -> (PEC / SEM / CE, biological replicate) map, plex count, and confirmation that F1-F9 are fractions of that plex.
