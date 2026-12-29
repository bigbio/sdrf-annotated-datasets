# IPX0016368000 / PXD076236 — partial scope (DIA arm only; 8 of 11 deposited raw files)

## What is shipped

`datasets/IPX0016368000/IPX0016368000.sdrf.tsv` — 8 rows × 44 cols, templates
`ms-proteomics@1.1.0`, `dia-acquisition@1.1.0`, `human@1.1.0`,
`clinical-metadata@1.0.0`, `oncology-metadata@1.0.0` — covers subproject
**IPX0016368002**: the eight timsTOF Pro 2 DIA `.d.zip` runs (51 × 12 m/z windows,
measured outer edges 471.7708784296218–1078.770878429622, CE 27/45 eV;
Carbamidomethyl/Oxidation/Acetyl from the deposited DIA-NN search tokens;
Trypsin/P from peptide termini). Each of the eight files is claimed exactly once.

## What is NOT shipped, and why

Subproject **IPX0016368001** deposits three Thermo `.raw` files for an IP-MS
(DDA) arm — `ZY-8024-IgG.raw`, `ZY-97H-antiHSPA6.raw`, `ZY-8024-antiHSPA6.raw`
(Q Exactive, dd-MS2, HCD 30 NCE, 65 min from the raw headers) — that are not
claimed in this DIA SDRF because a mixed DDA+DIA SDRF is structurally invalid.
A separate `ms-proteomics` DDA SDRF for that arm is **blocked**: the required
`comment[cleavage agent details]` has no source — the deposited search CSVs
`F004517`–`F004519` return HTTP 404 on download.iprox.cn (all encodings),
subproject metadata fields are empty, and the publication is subscription-only
(Europe PMC `inPMC=N`, AACR 403).

Coverage: 8 of 11 deposited vendor raw files (fraction 0.727). The DIA arm is
complete and independently verified; the 3 IP-MS raws are declared out of scope
here and blocked on an enzyme source. If an enzyme source for IPX0016368001
appears, add a separate ms-proteomics DDA SDRF for those three files.
