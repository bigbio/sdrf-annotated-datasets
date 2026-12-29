# BLOCKED: IPX0014765000 (PXD072196) — TMT channel → sample map does not exist

No SDRF is deposited for this dataset.

## Deposit

- Subproject IPX0014765001, Lantern proximity-labeling study.
- 16 Thermo `.raw` files: `23-419_ZF1227_L1..L4`/`S1..S4` and
  `24-219_ZF0603_L1..L4`/`S1..S4` (Orbitrap Fusion Lumos), plus four MaxQuant
  `proteinGroups_*.txt` result tables.
- Both protocol fields are empty.

## Blocker

The deposited MaxQuant tables prove the experiment is **TMT-labelled**, not label-free:
the proteinGroups header carries `Reporter intensity corrected 1` … `10` and
`Reporter intensity 1` … `10` columns with non-zero intensities (e.g. 206710, 74745 in the
first row), and an `Oxidation (M) site positions` column. `comment[label]` must therefore name
one TMT channel per row.

Nothing in the deposit maps a channel to a sample:

- no `mqpar.xml`, experimental design template, MaxQuant `experimentalDesignTemplate.txt` or
  Proteome Discoverer study is deposited;
- the proteinGroups columns are numbered 1-10, not named 126/127N/…/131, so even the channel
  identities depend on MaxQuant defaults;
- the record and run names give only the construct (ZF1227, ZF0603), an unexpanded L/S token
  and four replicates — not the plex/channel assignment or how 16 runs relate to fractions
  (the table also shows `Fraction 1..4` columns).

Writing TMT labels and 160 potential rows would fabricate both the channel identities and the
run/plex decomposition.

## Unblock

The MaxQuant `mqpar.xml` (with the TMT label assignment and fraction mapping) or a design table
naming the channels and the run/plex layout.
