# IPX0005386000 / PXD038124 — SCOPE

**Status: REVIEW_PENDING (annotated, awaiting independent review).**
**Not BLOCKED.** Every value is evidenced; the two open items below are cache gaps and
coverage limits, not missing evidence.

- SDRF: `datasets/IPX0005386000/IPX0005386000.sdrf.tsv` — 18 rows x 37 columns
- sha256 (lf-normalised): `25f841f0f861360b3a8ee7febeb0421a2b870332c5d957b7fec282cd7a379bd5`
- Templates: `ms-proteomics@1.1.0` (technology layer only; no organism layer applies to
  a bacterium, and `metaproteomics` is for microbial communities, not a clonal culture)
- Design: *Yersinia pestis* 91001 WT / cobB / yfiQ x Fv / Mh x 3 biological replicates,
  label-free DDA on an Orbitrap Fusion Lumos
- Validation: `parse_sdrf` exit 0 (2 OLS-cache warnings), local spec 1.1.0 registry
  0 errors, `structure` OK, `check --offline` CLEAN, `reconcile` clean,
  `convert-openms` SUCCESS, `score` 100/100, repo CI 1/1 clean
- Review gate: tracked

## Step 0.5 stop gate

`git cat-file -e origin/main:datasets/IPX0005386000` and
`origin/main:datasets/PXD038124` both exit 128 (path absent); no `*.sdrf.tsv` for
either accession anywhere in the `origin/main` tree. Nothing was re-annotated and no
write/commit/checkout/restore/stash/rm was run in `D:\github\sdrf-annotated-datasets`.

## Scratch

`D:\github\sdrf-skills\annotations\iprox-liang\scratchpad\IPX0005386000\` holds
`samples.tsv`, `technical.tsv`, `files.json`, `record.json`, `iprox_all.json`,
`manuscript.xml`/`paper.txt`, `desc.xlsx`, `No.1-Fv-peptides.xlsx`,
`raw_method_subset.json`, the validation log and the evidence manifest.

## Open items (see `IPX0005386000.report.md`)

1. `study sample` (PRIDE:0001013) and the PRIDE:0000627 parent edge are absent from the
   offline OLS cache; both values are correct and were kept.
2. 6 of 18 raw headers were read (all share one method file); the other 12 were not.
3. Precursor/fragment tolerances rest on the paper (no MaxQuant parameter file deposited).
4. The stepped-CE expansion 28.5/30/31.5 NCE is the judgement call most worth attacking.
