# BLOCKED: IPX0004772000 (PXD035517) — TMT channel → sample map does not exist

No SDRF is deposited for this dataset.

## Deposit

- Subproject IPX0004772001, "Study on glycine regulation of serum resistance of Vibrio
  alginolyticus".
- 12 Thermo `.raw` files `1-TMT-f01` … `1-TMT-f12` (one TMT experiment, 12 fractions),
  Q Exactive HF-X.
- MaxQuant `protein_groups SEARCH.xlsx` and the subproject XML.

## What is documented

`dataProcessingProtocol` states MaxQuant 1.6.15.0 with **reporter ion MS2 with TMT10 specific
to Lys (K) and unmodified N-terminus**, trypsin/P, Carbamidomethyl (C) fixed, Oxidation (M) /
Acetyl (protein N-term) / Deamidation (N, NQ) variable, 10 ppm precursor and 20 ppm fragment.

The MaxQuant protein table names four quantification groups: `Control-1`, `Control-2`,
`Glysine-1`, `Glysine-2`.

## Blocker

`comment[label]` must name exactly one TMT channel per row. The MaxQuant experiment names give
the biological groups but not the reporter channels: MaxQuant's `proteinGroups.txt`/`.xlsx`
does not record which channel was assigned to which experiment, and no `mqpar.xml`,
`experimentalDesignTemplate.txt` or Proteome Discoverer study is deposited. The 12 raw runs
are also not decomposed into plexes versus fractions by any artefact.

Choosing channels 126-129 (or any other four of the ten) for Control/Glysine would fabricate
the channel-to-sample map for every row, so no SDRF was built.

## Unblock

The MaxQuant `mqpar.xml` (or the experimental design template) that maps reporter channels to
the Control/Glysine experiments, plus confirmation of how the 12 runs split into fractions.
