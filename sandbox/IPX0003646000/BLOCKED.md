# PXD029554 / IPX0003646000 - BLOCKED

**Project:** TMT proteomic analysis of *Haloferax mediterranei* ATCC 33500 (salinity / magnetic-field response, PHA/EPS production).
**Subproject IPX0003646001:** "TMT proteomic analysis of Haloferax mediterranei-1".

## What the deposit contains
- Ten RAW fractions `Ed06GZL_bjhb1_1.raw` ... `_10.raw`, plus PD `.pep.xml`/`.prot.xml` search outputs.
- Protocol: TMT-labelled peptides, Orbitrap Exploris 480, DDA, PD 2.4; TMT on N-terminus and lysine as fixed modification.
- Project description: proteomic response to salinity / magnetic-field conditions.

## Why no SDRF is proposed
The ten files are fractions of one TMT experiment. The deposit gives **no TMT plex size and no channel-to-sample table**: it is not stated which TMT channel holds which salinity or magnetic-field condition, how many conditions there are, or how replicates are arranged. The search outputs do not define the channel map either.

An SDRF would need one row per TMT channel per fraction with `comment[label]` and the condition assignment; both are absent.

## What would unblock it
The TMT design (plex size, channel -> condition/replicate) and confirmation that bjhb1_1..10 are fractions of that plex.
