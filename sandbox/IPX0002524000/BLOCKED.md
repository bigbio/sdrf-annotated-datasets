# BLOCKED: IPX0002524000 (PXD021957) — group tokens Con/Hit/TAC undefined

This folder holds two sandbox draft SDRFs, one per acquisition layer. They pass `parse_sdrf validate-sdrf`,
`sdrf-tools structure`, `check --offline`, `score` 95/100 and `parse_sdrf convert-openms`, but they must not
be promoted to `datasets/` until the experimental groups are defined.

## Why

The subproject deposits 18 Bruker `.d` runs in two MaxQuant-searched layers:

- `IPX0002524000-SA185LQ.sdrf.tsv` — 9 runs, proteome layer (MaxQuant 1.6.6.0; Oxidation (M) + Acetyl
  (protein N-term); 2 missed cleavages), acquired 2020-06-29/30.
- `IPX0002524000-SA185LPAc.sdrf.tsv` — 9 runs, acetylome layer (MaxQuant 1.6.1.0; adds Acetyl (K);
  4 missed cleavages, matching the informatics protocol's PTM104 acetyl-resin enrichment), acquired
  2020-07-02/03.

Each layer has the same three group tokens with three runs each: `Con_1..3`, `Hit_1..3`, `TAC_1..3`.
The deposit states neither what `Con` / `Hit` / `TAC` mean, nor whether the two layers profile the same
animals. The publication (PMID 33176578, *Circ Res* 2021) is paywalled; the article page and all six
supplemental PDFs return HTTP 403/Cloudflare, so the design could not be read from it. There is no sample
sheet, group field or supplementary table in the iProX record, and the protocol only says "3 hearts in each
animal group (2 male and 1 female)" without naming the groups or mapping files to sex.

Because a factor value must mirror a characteristic that the evidence supports, the drafts declare no
factor rather than guessing that `Hit` is the HFpEF model and `TAC` is transverse aortic constriction.

## What is verified in the drafts

- exact 9/9 run mapping per layer (all 18 deposited raw archives), no duplicates;
- Mus musculus heart tissue; timsTOF Pro, ddaPASEF DDA (`TIMS-DDA` in mqpar, PASEF MS/MS scheduler in the
  Bruker method); Trypsin/P; label-free; 20 ppm precursor/fragment; collision-energy ramp 20-59 eV;
- layer-specific modifications and acquisition dates from the deposited mqpar files and `.d` folder
  timestamps inside each archive.

## Unblock

A sample sheet or paper methods/figure legends that define Con/Hit/TAC, state whether the proteome and
acetylome runs share the same animals, and give the per-sample sex and age. With that, the drafts can gain
`factor value[]` columns and the per-sample characteristics and move to `datasets/`.
