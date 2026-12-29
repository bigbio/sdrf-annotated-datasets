# IPX0004355000 / PXD033657 annotation scope

This annotation covers the whole deposit: **one SDRF**, `datasets/IPX0004355000/IPX0004355000.sdrf.tsv`,
validated against `ms-proteomics@1.1.0`.

- Study: *Metarhizium anisopliae* wild-type parent vs the UV-induced hypervirulent mutant
  MaUV-HV (Huang et al., Microbiol Spectr 2022, PMC9769655).
- Design: **one TMT 6-plex experiment**; 15 SCX fractions `P20180700448_F1..F15.raw`;
  6 channels (TMT126/127/128 = wild type, TMT129/130/131 = MaUV-HV, three biological
  replicates each) x 15 fractions = **90 rows**.
- Every one of the 15 deposited vendor `.raw` files is claimed exactly once per channel
  (15 x 6 = 90 `comment[data file]` cells over 15 distinct names).
- `P20180700448.msf` (Proteome Discoverer 1.4.1.14, SQLite) and `IPX0004355001.xml` are not
  `comment[data file]` values.
- Subproject: only IPX0004355001 exists and it is the whole deposit; no subaccession is
  annotated separately.
- No organism layer applies: the pinned spec has no fungal layer; `ms-proteomics@1.1.0`
  alone (never 1.2.0).

Nothing in this deposit is left unannotated.
