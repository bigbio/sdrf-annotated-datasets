# PXD015099 (library)

Status: partial annotation; dataset verdict BLOCKED (see BLOCKED.md). Not independently reviewed (external reviewer).

- File: PXD015099-library.sdrf.tsv, 16 rows, 33 columns. Templates: ms-proteomics 2.0.0, invertebrates 1.1.0.
- Organism: Haemonchus contortus (Haecon-5), whole body, TiO2-enriched phosphopeptides.
- DDA library runs: 8 bRP fractions on Q Exactive Plus and 8 on Orbitrap Fusion Lumos.
- Not available: developmental stage (all rows), cell type, Lumos mass tolerances.

## Checks
- parse_sdrf validate-sdrf (--use_ols_cache_only): pass, warnings only (missing replicate columns, Haecon-5 not in NCBITaxon, one term parent not checkable offline).
- schema-check, manifest-coverage, structure, provenance check, artifact digest match: pass.
- sdrf-tools rules and reconcile: one BLOCKER, label. The PRIDE record states iTRAQ; the sample processing protocol has no labelling step and the search has no isobaric modification, so the runs are kept label free. This needs a human to confirm; it was not worked around.
- convert-openms: fails on the 'not available' Lumos precursor tolerance.

## Limitations
- Full text of the paper is not openly available (abstract only); only the supplementary files were read.
- characteristics[developmental stage]: the paper's stages (egg, L3, L4, female, male) cannot be assigned to runs from any deposited source.
- characteristics[biological replicate] and comment[technical replicate] omitted: replicate nature not established.
- Modifications for runs without their own search output are carried over from the QE TiO search.
- The stage composition of the library samples is unknown; identity of material between the QE and Lumos fraction sets is not established.
- No search output for the Lumos runs: tolerances not available.
