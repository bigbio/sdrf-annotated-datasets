# PXD074869 / IPX0007980000 - BLOCKED

**Project:** Proteomic characteristics of adipose tissue in vitamin D receptor knockout (VDRKO) mice.
**Subproject IPX0007980002:** mouse adipose tissue, Q Exactive HF, TMT.

## What the deposit contains
- Eighteen RAW runs named only `1.raw` ... `18.raw`, plus `5187TQ.mgf`, `F002899.dat`, `combined.zip` and the XML.
- Project description: proteome of adipose tissue from VDRKO versus WT mice.
- Paper PMID 41883410 / PMC13008667: six male mice (3 WT, 3 VDRKO), each biological sample trypsin-digested and labelled in duplicate with two different TMT-10-plex channels; samples randomized across two TMT 10-plex sets; a pooled bridge channel was injected every five runs.

## Why no SDRF is proposed
The experiment is a TMT design, but the deposit gives no channel map: it does not state which TMT set each of the 18 runs belongs to, which channels hold the three WT and three VDRKO samples (or their technical duplicates), which channel is the bridge, or how the 18 runs relate to the two 10-plex sets. The RAW files carry only sequential numbers, and the subproject text is partly copied from an unrelated Plasmodium/human-database study, so it cannot supply the design either.

An SDRF needs one row per (sample, TMT channel, run) with `comment[label]`. With 18 unlabelled runs and no channel table, any WT/VDRKO/channel assignment or run-to-plex grouping would be invented.

## What would unblock it
The TMT design: plex size/kit, the channel -> (WT / VDRKO, biological replicate, technical duplicate) map for each TMT set, the bridge channel identity, and which RAW runs belong to which set (and whether any runs are fractions).
