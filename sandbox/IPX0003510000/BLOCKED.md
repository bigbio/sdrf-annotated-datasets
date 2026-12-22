# BLOCKED: IPX0003510000 — sandbox draft, do not promote yet

Work-in-progress SDRFs for PXD028624 (iProX IPX0003510000): DIA proteomics of tobacco root tip
(*Nicotiana tabacum*). Both pair files pass `parse_sdrf validate-sdrf`, `structure`, `check` and
`score`, but the independent reviews found a design-mapping blocker.

## Files

| file | content | shape |
|---|---|---|
| `IPX0003510000-dia.sdrf.tsv` | 18 sample runs (6 file IDs x 3) + 4 QC | 22 rows x 31 columns |
| `IPX0003510000-dda-library.sdrf.tsv` | 11 `F1..F11` runs annotated as a DDA spectral library | 11 rows x 29 columns |

Excluded (documented): 3 BLANK runs, the `26-2 (2)` re-run, and the 3 `.sne` search/library files.

## Verified from the accessible record / paper

- *Nicotiana tabacum* root tip; three biological replicates; Q Exactive HF-X.
- Paper (Frontiers 2022, PMC9096834): four varieties (K326, Va116, Basma, Qinggeng) x 3 biological
  replicates + pooled QC; DDA library searched with MaxQuant and used in Spectronaut.
- Every `comment[data file]` matches a deposited raw name verbatim (including the literal space in
  `P201901818-11-1 .raw`).

## Blocker (unresolved)

The raw files use **six internal IDs (1, 2, 11, 12, 18, 26)** but the paper reports **four
varieties**; no accessible source maps the IDs to K326/Va116/Basma/Qinggeng. The DIA SDRF therefore
carries the submitter's file IDs in `characteristics[genotype]` — which the reviewer correctly flags
as not a genotype. The 18 runs (six ID groups) and QC5 are also unexplained against the paper's
12 samples + QC.

## Other important / open items

1. `F1..F11` are annotated as a **DDA spectral-library** (the paper says a MaxQuant DDA library was
   built), but the paper never names F1-F11 and the prior local annotation labelled them DIA. The
   DDA/DIA role and fractionation of F1-F11 need confirmation.
2. `characteristics[biological replicate]` for the pooled library should be `pooled` (currently 1).
3. `characteristics[strain or breed]` (cultivar) is `not available` although the four variety names
   are known; the plants template expects the cultivar there, not a `genotype` column.
4. `developmental stage` is `not available` although the paper states day 75 / flowering.
5. Trypsin and label-free are provisional (prior annotation); modifications and mass tolerances are
   `not available`.

## Independent review

- `IPX0003510000-dia.sdrf.tsv` — **FAIL**: 1 blocker (file-ID genotype) + 4 important.
- `IPX0003510000-dda-library.sdrf.tsv` — **FAIL**: 3 important (pooled replicate, unsupported DDA-library
  role of F1-F11, manifest inconsistency); no blocker.

Spec compliance, ontology integrity, file mapping and deterministic validation passed.

## What would unblock

The iProX sample sheet or submitter sample map (ID -> variety; F1-F11 role), or a search/settings
file, or the paper's sample table if it maps the file IDs. Then correct the genotype/cultivar,
F-series role, replicate/pooled fields and search parameters, re-validate, dispatch fresh reviews
and promote the files to `datasets/`.
