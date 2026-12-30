# PXD025230: not annotated

Reason: one TMT 11-plex set (`wp-esf_091`, 24 fractions, esf_2547.raw to esf_2570.raw) without a channel map. No public source says which channel
carries which treatment and replicate, nor which cell line(s) (MV4;11, MOLM13, OCI-AML2) and pretreatment(s) (DMSO or VTP-50469) the set holds.

Unblock: the submitters give the cell line(s), the pretreatment(s) and the 11-channel table (channel, treatment, replicate) for this accession.

Checked:

- PRIDE record and file list: no design file. PXD025227 to PXD025231 share one protocol text; PXD025232 (Jurkat, TMT), PXD025271 and PXD025272 (BioID) have their own.
  Community-annotated SDRF files exist for PXD025227, PXD025232, PXD025271 and PXD025272; the two opened (PXD025227, PXD025232) give no map for this set.
- Paper (PMC9404532), Methods, legends and Data Availability: accessions listed together, no channel table.
- Supplementary Tables 1-8 and all source data xlsx files: Supplementary Table 2 holds limma results only, without channels or accessions.
- Deposited pep.xml (start and end): search settings and the 24 raw names, no sample names.
- Raw headers of 10 of the 24 files: sample id `wp-esf_091`, vial positions, no treatment or cell line.

The siblings PXD025228, PXD025229 and PXD025231 are in the sandbox for the same reason; one answer from the submitters could unblock all.

Search and acquisition settings for a later annotation are in `limitations` of `PXD025230.evidence.json`.
