# PXD023156 / IPX0002668000 - BLOCKED

**Project:** Bacterial proteins of *Yersinia pestis* mutant ΔyscI.
**Subproject IPX0002668001:** same title (Yersinia pestis CO92, Q Exactive, TMT, Proteome Discoverer).
**Linked paper:** "Secretome and Comparative Proteomics of Yersinia pestis Identify Two Novel E3 Ubiquitin Ligases That Contribute to Plague Pathogenesis", Mol Cell Proteomics 2021 (PMC7994543).

## What the deposit contains
- Six RAW files `MS201014-4-1.raw` ... `MS201014-4-6.raw` (one TMT experiment, 12 fractions per the protocol; the six files are the deposited run series).
- Proteome Discoverer outputs (`MS201014-4.msf`, `.pdStudy`, `.xlsx`): a TMT6plex experiment with channels 126-131.
- The PD study names the channels only as `MS201014-4- - [126]` ... `[131]`; channel 126 is flagged "Control" and 127-131 "Sample" - no strain, fraction or condition names.
- The paper describes a TMT comparative proteomics of the secretome (P_CS) of *Y. pestis* 201 versus ΔyscI under the Mh condition, with three independent biological replicates, but neither the paper text nor the deposited PD study gives the channel-to-sample table.

## Why no SDRF is proposed
The design is a 6-plex TMT comparison of two strains with three biological replicates, but **which TMT channel holds which strain/replicate is not stated in the deposit, the PD study file or the paper text**. Filling `comment[label]` (TMT126 ... TMT131) and the strain/replicate characteristics would therefore be a guess that determines every downstream comparison. The `.msf` that might carry the sample definitions is 4 GB and its SQLite sample table was not retrievable without a full download.

## What would unblock it
The TMT6plex channel table (126-131 -> strain 201 / ΔyscI and replicate 1-3), plus confirmation of whether the six RAW files are fractions of one 6-plex experiment or six separate runs.
