# PXD055458 / IPX0009593000 - BLOCKED

**Project:** Bioluminescence-activated proximity labeling for spatial multi-omics (Chem 2025, doi:10.1016/j.chempr.2025.102595; the article is paywalled and its methods were not accessible).
**Subprojects:** IPX0009593001 "HEK293T_ER_Lumen&Nucleus" and IPX0009593002 "MC38&Tumor-ER_Lumen".

## What the deposit contains
- IPX0009593001: 24 RAW files - `HEK293T-ERLumen-{1,2,3}-{1..4}.raw` and `HEK293T-H2B-{1,2,3}-{1..4}.raw` (two LAP compartments, 3 biological replicates, 4 fractions each).
- IPX0009593002: 15 RAW files - `MC38-{1,2,3}.raw` and `Tumor-{1,2,3}-{1..4}.raw` (mouse MC38 cells versus tumour ER lumen, 3 replicates, 4 fractions for tumour).
- Both subprojects: Orbitrap Fusion Lumos, shotgun, trypsin, streptavidin enrichment after click reaction, and **dimethyl (CH2O/CD2O) light/heavy labelling** of the peptides before mixing and high-pH fractionation.

## Why no SDRF is proposed
`comment[label]` must name the label of each row (one channel per row). The deposit states that light- and heavy-dimethyl-labelled samples were mixed in every run, but it never says **which sample was light and which was heavy**, nor how many channels each run contains relative to the annotated samples. The run names encode only compartment, replicate and fraction.

Two readings remain possible and cannot be distinguished from the deposit, the raw file names, or the accessible metadata:
1. each run is one biological sample measured against a light/heavy reference, so the labels are an internal control rather than a sample variable; or
2. each run mixes two conditions that should each be a row, in which case both channels and their sample identity are required.

Because the label column cannot be filled from evidence, any SDRF would either mislabel dimethyl runs as label-free or invent the light/heavy assignment. The linked Chem paper is paywalled, so its methods could not resolve the design.

## What would unblock it
The dimethyl channel table from the paper or the authors (which sample/condition is light vs heavy, and whether each run is one sample or a 2-plex pair), plus confirmation of what the four fractions represent for each replicate.
