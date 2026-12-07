# PXD001803: approved sandbox annotation

The [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD001803) says six numeric RAW files represent gel bands w1–w5 and LHCII, without assigning a band to each filename. `unresolved_band_map.tsv` lists all six unresolved assignments. The approved `PXD001803.sdrf.tsv` treats the six files as opaque fractions of one Arabidopsis leaf source. Fraction identifiers 1–6 follow numeric RAW filename order only; they do not claim w1–w5 or LHCII order.

All six deposited Mascot CSVs list trypsin, fixed carbamidomethylation of C, variable oxidation of M, 1.2 Da precursor tolerance, and 0.8 Da fragment tolerance. The first 1 MB of each RAW file contains an LTQ method with full MS followed by MS/MS of the most intense ion and dynamic exclusion. The project record supports leaf as the organism part.

The six-run SDRF passes the official `ms-proteomics` and `plants` templates with the offline ontology cache, `sdrf-tools structure`, `sdrf-tools check --offline`, and fresh independent review. The review report is `independent-review.json`; a hash-bound approval receipt was recorded for SHA-256 `ec6b90c4a7438f92c3f33dd9f57a37b86a126baeb3ce71521a575d5d397e779b`. The exact RAW-to-band mapping remains unavailable and is deliberately absent from the SDRF.
