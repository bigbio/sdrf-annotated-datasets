# SCOPE — IPX0000036000 / PXD043831 (Mouse liver tissue IEF)

Status: ANNOTATED (review pending an independent reviewer; this producer does not approve its own file).

## Deposit
- iProX IPX0000036000, subproject IPX0000036001, ProteomeXchange PXD043831 (iProX-only; PRIDE API 404).
- Title: "Mouse liver tissue"; subproject subtitle "Mouse liver tissue IEF".
- Publication: Wu P, Zhang H, Lin W, Hao Y, Ren L, Zhang C, Li N, Wei H, Jiang Y, He F.
  Discovery of novel genes and gene isoforms by integrating transcriptomic and proteomic profiling
  from mouse liver. J Proteome Res. 2014;13(5):2409-2419. PMID 24717071. DOI 10.1021/pr4012206.
- 52 Thermo `.raw` files (17.92 GB), one subproject, LTQ Orbitrap Velos, EASY-nLC.

## Templates
- `ms-proteomics@1.1.0` — MS proteomics technology layer.
- `vertebrates@1.1.0` — non-human vertebrate organism layer (Mus musculus).
No `dia-acquisition` (DDA), no `cell-lines` (tissue), no clinical/oncology layer.

## What the SDRF says (52 rows x 33 columns)
- One source `mouse liver`, biological replicate 1, label free, 52 IEF fractions.
- organism `Mus musculus` (NCBITaxon:10090), organism part `liver` (BTO:0000759), material type `tissue`.
- instrument MS:1001742 (LTQ Orbitrap Velos), acquisition PRIDE:0000627 (DDA),
  dissociation MS:1000133 (CID), MS2 analyser MS:1000264 (ion trap), collision energy `35 NCE`,
  fractionation PRIDE:0000553 (isoelectric focusing), cleavage agent MS:1001251 (Trypsin).
- modification parameters = MS:1002864 "No PTMs are included in the dataset" (the only source that
  names any modification; no search-parameter file and the paper Methods is paywalled).

## Open items / limitations
- Paper full text paywalled (Cloudflare/403); only abstract + Supporting Information retrieved.
- Tolerances and reduction/alkylation reagents `not available`; `parse_sdrf convert-openms` therefore
  cannot convert the file (stops on `not available` precursor tolerance).
- Only 4 of 52 raw headers opened (p1_3, p3_12 TOP10-30sEXCT, p1_IEF_2h, p1_IEF_DR1); all shared
  LTQ Orbitrap Velos + CID + 35.0 NCE, with different run times/top-N.
- `sdrf-tools reconcile` MINOR cleavage_agent_unsupported is a tool limitation: it reads the
  abbreviated record.json, not the iProX subproject detail that names Trypsin (MS:1001251).

## Artifact
`datasets/IPX0000036000/IPX0000036000.sdrf.tsv`
lf-normalised sha256 `0716a9f1bcc0ce6e531261b5918fa7717a5f59a055a5eaf209a7d590cc245392`
