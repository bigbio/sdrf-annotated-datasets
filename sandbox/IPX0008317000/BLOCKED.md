# PXD050346 / IPX0008317000 - BLOCKED

**Project:** Proteomic analysis of SPAG6 in the AML cell line THP-1.
**Subproject IPX0008317001:** human THP-1 cells, Q Exactive HF, TMT quantitative proteomics.

## What the deposit contains
- Ten RAW runs `HFX2_FFRA22H004709-1A` ... `004718-1A` and one Proteome Discoverer `.msf` (HFX2_FFRA22H0047).
- Subproject text: "TMT quantitative proteomics ... 6519 proteins were identified in 6 samples ... SPAG6_KD.vs.Control".
- Project description: SPAG6-KD and control THP-1 cells; no publication.

## Why no SDRF is proposed
The text says six samples were quantified by TMT (SPAG6 knockdown vs control), but the deposit gives ten RAW runs and no TMT channel map. It is not stated whether the ten runs are ten fractions of one TMT plex, two plexes, or ten separate samples, nor which TMT channel(s) hold SPAG6-KD and which hold control. The `.msf` is a search-output database, not a sample sheet, and the XML only says "No PTMs are included".

An SDRF for a TMT experiment needs one row per (sample, TMT channel) with `comment[label]` naming the channel and the knockdown/control assignment. With six samples, ten runs and no channel table, any channel assignment or run-to-fraction grouping would be invented.

## What would unblock it
The TMT design: plex size/kit, the channel -> (SPAG6-KD / control, biological replicate) map, and whether the ten RAW files are fractions of one plex or multiple runs/plexes.
