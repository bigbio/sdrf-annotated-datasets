# IPX0008786000 annotation scope

This annotation covers the **proteomics subprojects** of iProX **IPX0008786000** only:

- `IPX0008786000.sdrf.tsv` — DIA arm: the 12 `HFX_DIA_A202_*.raw` runs
  (proerythroblast / basophilic / polychromatophilic / orthochromatic erythroblasts,
  3 mice each), validated against `ms-proteomics@1.1.0` + `vertebrates@1.1.0` +
  `dia-acquisition@1.1.0`.
- `IPX0008786000_library-DDA.sdrf.tsv` — DDA spectral-library arm: the 6
  `HFX_DDA_A202_F1..F6.raw` high-pH fractions of the pooled sample, validated against
  `ms-proteomics@1.1.0` + `vertebrates@1.1.0`.

That is **18 of the 46 deposited vendor `.raw` files**.

The other **28 vendor raws belong to subproject IPX0008786001 (metabolomics)** and are
**NOT annotated here**. They are small-molecule LC-MS data (positive/negative ESI); the
correct template set is `ms-metabolomics@1.0.0-dev` + `lc-ms-metabolomics@1.0.0-dev`,
split by polarity. Do **not** force them into `ms-proteomics`. A worked precedent with
601 rows on exactly those templates is `datasets/IPX0013095000` in this repository.

The four non-raw deposit entries (two sample-information spreadsheets and two subproject
XMLs) are not `comment[data file]` values.
