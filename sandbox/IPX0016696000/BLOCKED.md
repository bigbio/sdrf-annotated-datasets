# PXD077365 / IPX0016696000 - BLOCKED

**Project:** Molecular glue degraders of HuR to treat BRAF-mutant colorectal cancer.
**Subproject IPX0016696001:** TMT MS of HuR degrader (pool MS), Q Exactive HF-X.

## What the deposit contains
- Twelve RAW fractions `CangYong_QE_HFX_20210916_50cm_120min_16TMT_J1.raw` ... `_J12.raw`.
- Two TMT result tables `J-original.xlsx`, `J_normalization.xlsx`.
- No protocol text, no sample sheet, no channel table.

## Why no SDRF is proposed
The data are a TMT experiment split into 12 fractions. The deposit gives **no TMT plex design and no channel-to-sample table**: it is not stated which channels hold which HuR-degrader treatment, vehicle or cell line, how many conditions exist, or how replicates are arranged. The run names carry only fraction numbers J1-J12.

An SDRF would need one row per TMT channel per fraction with `comment[label]` and the treatment assignment; both are absent.

## What would unblock it
The TMT design (plex size, channel -> sample/treatment/replicate) and confirmation that J1-J12 are fractions of that plex.
