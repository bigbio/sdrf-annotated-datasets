# IPX0009047000 (PXD053097) — scope of this annotation

Annotated: 12 rows x 32 columns, `ms-proteomics@1.1.0` + `metaproteomics@1.0.0`.
Artifact: `datasets/IPX0009047000/IPX0009047000.sdrf.tsv`
(lf-normalised sha256 `f21a2c6e1e88a81294c9e7ebc625d31f7a245f63d0d138eccf01b291b5942926`).

## What the deposit is

Gut-microbiota metaproteomics of Tibetan minipig colon contents/feces: 12 label-free
DDA runs, Orbitrap Exploris 480, 90 min, MaxQuant 1.6.5. Deposit: 1 subproject
(IPX0009047001), 12 vendor `.raw` + `maxquant_search.rar` + the PX XML. Paper:
Research Square preprint DOI 10.21203/rs.3.rs-5878913/v1 (Europe PMC PPR971670).

## Covered

- All 12 deposited `.raw` files, each claimed exactly once, names verbatim from the deposit.
- Sample scheme: `Sus scrofa`, organism part `feces`, environmental medium
  `fecal material`, microbiome source = gut microbiota, per-sample depositor code.
- Technical: instrument, HCD (MS:1000422) with NCE 28, DDA, Trypsin, fixed
  Carbamidomethyl (C), 4.5 ppm / 20 ppm, label free, DTT/IAA.
- One factor, `factor value[treatment]`, with the deposit's two six-file arm codes.

## Not covered / open

- The arm codes `FN` / `FM` are **not** decoded to NC vs AS: the deposit maps each file to
  one code but nothing deposited says which letter is which arm. They stay as levels;
  `characteristics[disease]` is deliberately absent rather than broadcast.
- The paper's metaproteomics paragraph says Q Exactive / MetaLab 2.3; raw headers say
  Exploris 480 and the deposit ships a MaxQuant search. Raw + search output win.
- Metabolomics half of the study is not in this deposit.
- No per-sample age/sex (cohort-level only, and the metaproteomics scheme has no such column).

Full reasoning: the points above are the complete decision record shipped with this
annotation; the working report and evidence manifest are local review artifacts and are
not part of this repository.
