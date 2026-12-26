# PXD007781 - BLOCKED (no TMT10 channel-to-sample map)

72 Orbitrap Fusion .raw files (TMT10plex, high-pH fractions; global set and IMAC set), BRAF-mutant colon cancer cells, CSK knockout plus drug conditions (from file names). "PARTIAL" submission, no publication linked.

Why no SDRF: no source states which sample is in which TMT channel.

Tried:
- PRIDE record, protocols, file list; `sdrf-tools channel-evidence` (only the record).
- Europe PMC searches for the accession and title: no matching paper found.
- Headers of the deposited PD exports (Proteins, PeptideGroups, PSMs): channels are labelled only "126, Control" and "127N...131, Sample".
- Not opened: .msf and .pdResult (10-29 GB SQLite). The exports carry no sample names, so they are unlikely to, but this was not verified.

Unblock: a channel table from the submitter (J. Wright, ICR/Sanger) or the publication of this study.
