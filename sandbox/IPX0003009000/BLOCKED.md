# Not annotated: IPX0003009000 (PXD025609)

TMT-labelled proteomics of DOHH2 cells (GBD-9 vs DMSO, 3 biological replicates per group), 12
deposited `.raw` runs, one PD peptide export and the XML.

A TMT SDRF needs one row per (run, reporter channel), and no channel map exists: the XML has no
sample entries, the PD export has numeric columns only, the prose never maps a channel to a
condition or a run, and no `.pdStudy`/`mqpar.xml` with the design is deposited. The 12 runs also do
not resolve into plexes (6 samples vs 12 acquisitions). Building the file would invent sample
identity, so none was produced. See `PXD025609.report.md`.
