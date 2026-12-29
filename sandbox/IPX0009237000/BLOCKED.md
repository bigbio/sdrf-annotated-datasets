# PXD053965 / IPX0009237000 - BLOCKED

**Project:** Analysis of alfalfa (*Medicago sativa*) TMT proteome.
**Subproject IPX0009237001:** alfalfa, Q Exactive HF, TMT.

## What the deposit contains
- Ten RAW runs `HFX1_FFRA22H001207-1A` ... `_216-1A`, a `propep.zip` search archive, and XML.
- The subproject text is only "Alfalfa proteome sequencing"; no protocol, sample groups, treatment or design.

## Why no SDRF is proposed
The files are TMT runs, but the deposit gives no TMT channel map, no group definitions and no run-to-sample table. It is not stated how many samples/conditions were analysed, which channels hold which sample, or whether the ten runs are fractions of one plex or separate runs. The RAW names are sequential instrument IDs.

An SDRF for TMT needs one row per (sample, channel) with `comment[label]`; with no design or channel table, any annotation would be fabricated.

## What would unblock it
The TMT design (plex size, channel -> sample/group map, replicate structure) and a description of the alfalfa material/treatment.
