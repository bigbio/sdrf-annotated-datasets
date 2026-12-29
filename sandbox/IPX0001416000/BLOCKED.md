# BLOCKED: IPX0001416000 (PXD017528) — iTRAQ 4-plex channel/plex → sample map does not exist

No SDRF is deposited for this dataset.

## Deposit

- Subproject IPX0001416002, "Chloroplast proteomics of wheat under drought".
- 30 Thermo `.raw` files named `P192-01-1` … `P192-10-3` (10 stems x 3), plus `.msf` search
  databases and the Mascot exports `Wheat_proteomics_iTRAQ_peptides.xml` /
  `Wheat_proteomics_iTRAQ_proteins.xml`.

## What is documented

The peptide export's column headers do give the biological design: four conditions
(`CK正常` control/normal, `CK干旱` control/drought, `ALA正常` ALA/normal, `ALA干旱`
ALA/drought) in three replicates (`A4`, `B4`, `C4`), each reported as a ratio against a
reference channel. The peptide rows carry `N-Term(iTRAQ4plex)` and `K18(iTRAQ4plex)`, so the
experiment is iTRAQ 4-plex.

## Blocker

`comment[label]` must name exactly one iTRAQ channel per row, and each run carries four
channels. Nothing in the deposit states:

- which channel (114-117) holds which of the four conditions within a plex, or
- what the three suffixes of `P192-xx-y` mean (three plexes? three fractions of one plex?
  three replicate injections?), or
- which stem `P192-01..10` is a fraction versus a sample.

The subproject XML has no sample list; the `.msf` files are per-run search databases; the
record prose describes the drought/ALA treatment but not the iTRAQ design. The ratio table
names the conditions and replicate letters but not the channel or run they sit in.

Writing 12 named samples x fractions with `iTRAQ114`-`iTRAQ117` would therefore fabricate the
channel and plex assignment for every row.

## Unblock

The iTRAQ experimental design (channel -> condition, plex -> replicate, run -> fraction),
e.g. a Proteome Discoverer study file or the search input table.
