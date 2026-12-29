# BLOCKED: IPX0006420000 (PXD042455) — genotype mapping and labelling chemistry ambiguous

No SDRF is provided. Neither the genotype behind each run nor the labelling chemistry can be established from the deposit.

## What the deposit contains

- 20 raw files named only `SNI-1..10` and `CFA-1..10` (two pain models, spinal cord).
- Description: "isobaric tags for relative and absolute quantitation (iTRAQ)-based proteomics ... using wild-type and Nav1.8 knockout mice".
- Sample processing protocol: Q Exactive Plus, DDA top 10, HCD 30 eV. Data processing: MaxQuant-style search with **LFQ intensity**, i.e. label-free quantification — contradicting the iTRAQ description.
- Publication: PMID 37378314.

## Why no SDRF

The design is a WT vs Nav1.8 KO comparison within each model, but no file carries a genotype token and no sample sheet maps `SNI-n` / `CFA-n` to wild-type or knockout. The quantification chemistry is also contradictory (iTRAQ in the description vs LFQ in the data-processing protocol), so comment[label] cannot be chosen honestly. Guessing either the genotype or the label would fabricate the design.

## Unblock

A per-file table giving model (SNI/CFA), genotype (WT / Nav1.8 KO) and replicate, plus confirmation of whether the runs are iTRAQ-labelled (and the channel map) or label-free.
