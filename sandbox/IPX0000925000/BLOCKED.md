# PXD044124 / IPX0000925000 - BLOCKED

**Project:** Animal proteomics of depression.
**Subproject:** "Quantitative Proteomic Analysis Reveals Synaptic Dysfunction in the Amygdala of Rats Susceptible to Chronic Mild Stress" (Rattus norvegicus, brain/amygdala, TripleTOF 5600, shotgun).

## What the deposit contains
- 24 RAW-classified `.wiff` files named `Fraction-1.wiff` ... `Fraction-24.wiff` (two 12-fraction iTRAQ8plex series by naming, but the series boundary is not stated).
- Search output `IPX0000925000.xml` is login-gated.

## Why no SDRF is proposed
The study compares CMS-susceptible, CMS-insusceptible and control amygdala. iTRAQ8plex encoding is declared (iTRAQ8plex reporter+balance reagent, iodoacetamide-derivatized Cys, monohydroxylated residue, trypsin), but the deposit gives **no channel-to-sample table and no fraction-to-group table**. Files are named only by fraction number, so every row's label channel and CMS subgroup would have to be invented.

## What would unblock it
The iTRAQ8plex channel table (channel 113-121 -> sample) for each 12-fraction series, with the susceptible / insusceptible / control assignment.
