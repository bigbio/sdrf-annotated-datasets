# BLOCKED: IPX0018229000 (PXD080786) — sandbox draft, run→group map missing

This folder holds a draft SDRF for the transport-stress longissimus dorsi proteomics dataset.
It passes `parse_sdrf validate-sdrf`, `sdrf-tools structure`, `check --offline`, `score` 83/100,
`convert-openms` and independent adversarial review, but it must not be promoted to `datasets/`
until the sample-to-group map is obtained.

## Why

- The subproject protocol says proteins were compared in "two sample groups".
- The deposited DIA-NN protein-group matrix (`result.pg_matrix.csv`) has 18 sample columns in three
  groups of six: `21110306_ZQ_YCK-LD-1..6`, `YAP-LD-1..6`, `YEO-LD-1..6`.
- Only 12 raw files are deposited (`21110306_ZQ_146..151` and `158..163`), and no deposited record
  maps run numbers to group names.

The SDRF therefore annotates all 12 runs with verified sample/technical metadata, leaves
`characteristics[treatment]` = `not available`, and declares no factor value rather than guessing
the group split from run numbering.

## Verified content

| item | value | source |
|---|---|---|
| organism | Bos taurus (Holstein, female, adult) | iProX title/subproject |
| organ | longissimus muscle | iProX title |
| instrument | Q Exactive HF-X (MS:1002877) | raw method header; iProX field says Exploris 480 |
| acquisition | DIA, `DIA_60min_350-1250_40vw_overlap1` | raw method header |
| MS1 / DIA | 60,000 @ 350–1250 m/z / 30,000, NCE 28 | raw method header |
| search | DIA-NN 1.7.16 | iProX informatics protocol |
| modifications | Carbamidomethyl (C) fixed; Oxidation (M), Acetyl (N-term) variable | iProX MOD terms (split disclosed) |

## Unblock

A submitter sample sheet mapping `21110306_ZQ_146..163` to YCK/YAP/YEO and stating which two groups
this subproject covers. Then the factor value can be added and the file moved to `datasets/`.
