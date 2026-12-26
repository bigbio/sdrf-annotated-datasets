# PXD064121: blocked, the run-to-condition map is not public

Human iPSC-derived hepatocyte-like cells: control, etoposide (TOP2 inhibitor) and RCM-1 (FOXM1 inhibitor),
three replicates each. 18 DIA runs: `SP3_241227-01` to `-09` and the TiO2-enriched `SP3_TiO2_241231-10uL-01` to `-09`.
Publication: PMID 42420267, https://doi.org/10.1038/s41420-026-03178-9 (PMC13631359).

No SDRF is provided because nothing public says which run belongs to which condition or replicate.

## Checked

- PRIDE project record and file list: run names carry only a date and a running number.
- Paper text, supplementary PDF and Fig. 4: the heatmap labels samples `Control_1..3`, `Etoposide_1..3`,
  `RCM-1_1..3`, without run names.
- `report.pg_matrix.tsv` (the only deposited result file): columns are the mzML file paths only.
- mzML headers of all 18 runs: the sample name is a position code (`A1`, `B1`, `C1`, `A2` ... `C3`) that no source
  links to a condition. `SP3_TiO2_241231-10uL-03` reads `C2`, not `C1` as its place in the series would suggest.

Neither the run order, the position codes nor the protein abundances were used to assign conditions.

## What would unblock it

A table from the submitters giving, for each run (or position code), the treatment and the biological replicate,
and confirming the position code of `SP3_TiO2_241231-10uL-03`.

## Notes for a later annotation

- The mzML headers give the instrument as Orbitrap Exploris 240 (MS:1003094), as does the paper.
  The PRIDE record says Synapt MS and its protocol text says Q-Exactive.
- The headers show HCD at 30 eV with isolation windows (data-independent acquisition).
