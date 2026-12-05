# PXD035608 / IPX0004776000 - phospho subproject BLOCKED (proteome annotated separately)

**Project:** Silica-exposed BEAS-2B epithelial cells (human, LTQ Orbitrap Elite, dimethyl labelling).
**Subprojects:** IPX0004776001 proteins (annotated in `datasets/`) and IPX0004776002 protein phosphorylation (blocked here).

## What the phospho subproject contains
- Three RAW files `CJ-1.raw`, `CJ-2.raw`, `CJ-3.raw` and one search result archive.
- Protocol: Ti-IMAC phosphopeptide enrichment, MaxQuant/Andromeda, phosphorylation STY variable.

## Why no SDRF is proposed
The three `CJ` runs have no condition, channel or replicate labels. Unlike the proteome subproject, the phospho protocol does not state a light/heavy dimethyl pair or which run is control versus silica-exposed, and no sample sheet is deposited.

Three runs of undefined grouping cannot be annotated without inventing a treatment/channel assignment.

## What would unblock it
A run-to-sample table for CJ-1/2/3 (control vs silica, replicates, and whether the dimethyl labelling applies) .
