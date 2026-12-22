# BLOCKED: IPX0001567000 (PXD013377) — PTM identity and SILAC design ambiguous

No SDRF is provided. The deposit mixes several lysine acyl-PTMs and two bacterial species without a sample table that pins down what each run measures.

## What the deposit contains

- Subproject 1 "Quantitative analysis lysine 2-hyroxyisobutyrylome in E. coli": 10 SILAC runs `Ecoli-SILAC-HIB-Enrichment-0..9.raw` (0-9 look like fractions). Protocol: WT E. coli labelled with 13C6-lysine and CobB KO with unlabelled lysine, mixed, digested, high-pH RP fractionated, then "acetylated peptides were enriched using anti-acetyl lysine antibody".
- Subproject 2 "Identification of lysine acetylome and succinylaome in Proteus mirabilis": 10 runs `P.m-acetylation-0..9.raw`, while the protocol describes an acetylation assay (fractionated) and a separate succinylation assay that was not fractionated.
- Publication: PMID 31328167, but the iProX record gives no per-file design and no modification table.

## Why no SDRF

The PTM actually measured per run is contradictory: subproject 1 is titled 2-hydroxyisobutyrylome while its protocol says anti-acetyl-lysine enrichment; subproject 2 is titled acetylome *and* succinylome but only acetylation-named raw files are deposited, with succinylation described as a separate non-fractionated assay whose files are absent. The SILAC channel state (heavy WT vs light KO) is stated at cohort level but there is no per-run channel/sample map beyond the fraction number, and the modification parameters (HIB, acetyl, succinyl) cannot be assigned to specific runs. An SDRF would have to guess both the PTM and the channel layout.

## Unblock

A per-run table giving species/strain, SILAC label, PTM target (HIB / acetyl / succinyl) and fraction, plus the antibody/enrichment used for each series.
