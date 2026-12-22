# PXD016899 / IPX0001927000 - BLOCKED

**Project:** Proteome sequencing and analysis of *Hirsutella sinensis* isolated from *Cordyceps sinensis*.
**Subproject IPX0001927001:** *Ophiocordyceps sinensis*, TripleTOF 5600, iTRAQ.

## What the deposit contains
- Five `Rawdata_1..5.tar.gz` archives, MGF and Mascot result archives, XML.
- Protocol describes iTRAQ data acquisition and a proteome comparison with differentially expressed proteins, but gives no sample groups or channel table.

## Why no SDRF is proposed
The five Rawdata files are iTRAQ runs/fractions, but the deposit gives no iTRAQ channel map and no experimental design: it does not state how many samples/conditions were compared, which channels hold them, or whether Rawdata_1-5 are fractions of one labelled pool. The run names are sequential. The organism field also conflicts (*Hirsutella sinensis* in the title vs *Ophiocordyceps sinensis* in the structured species).

An SDRF for iTRAQ needs one row per (sample, channel) with `comment[label]`; with no design or channel table, any assignment would be fabricated.

## What would unblock it
The iTRAQ design (plex size, channel -> sample/group map, replicate structure), confirmation that Rawdata_1-5 are fractions, and the correct organism identity.
