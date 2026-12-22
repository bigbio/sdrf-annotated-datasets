# BLOCKED: IPX0007753000 (PXD047887) — TMT channel map missing

No SDRF is provided. The subproject is a TMT experiment with no deposited channel-to-group map.

## What the deposit contains

- 45 Thermo `.raw` runs in one subproject:
  - `F9272TQ_01_1..9`, `F9272TQ_02_1..9`, `F9272TQ_03_1..9` — 3 experiments x 9 fractions (proteome).
  - `F9272TPST01_1..6`, `F9272TPST02_1..6`, `F9272TPST03_1..6` — 3 experiments x 6 fractions (phosphoproteome).
- The raw header (`F9272TQ_01_1.raw`) names the method `homemade_Lumos_TMT_60min_OTOT_2uL_Top20.meth` and the instrument Orbitrap Fusion (Lumos), but the deposited MaxQuant output has no label definitions: `summary.txt` reports `Multiplicity 1` and empty `Labels0`, while `evidence.txt` carries only five reporter columns (`Reporter intensity 0..4`) and `MS/MS Identified (ISO) = 0`.
- The publication is open access (PMID 38509878, Heliyon 2024, PMC10951462). Its animal experiment defines five groups (normal control, alpha-syn model, low/middle/high-dose Baichanting, n = 8) and lists a TMT labeling kit among the chemicals, but the methods do not state the TMT plex, the channel assignment, which groups were labelled, or how the three experiment prefixes relate to biological replicates. The methods also contradict the raw data (Q Exactive Plus vs the raw header's Fusion Lumos; a timsTOF remark in the QC paragraph).

## Why no SDRF

A TMT SDRF row is one reporter channel of one run, so every run needs its channel-to-sample map. The five reporter channels cannot be assigned to normal control / model / low / middle / high dose without guessing, and the deposit gives no basis for that assignment; the 3 x 9 and 3 x 6 fraction series likewise cannot be attributed to replicate or group without a design file.

## Unblock

A TMT design table giving, for each of the three experiments, the reporter channel -> group/replicate assignment, the plex used, and whether the three experiments are biological replicates. With that, the 27 proteome and 18 phosphoproteome runs can be annotated.
