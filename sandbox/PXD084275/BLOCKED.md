# PXD084275: blocked, sample map not established

"Liver proteomics of drug-loaded nanoparticles in hepatic ischemia-reperfusion injury" (mouse, DIA, Orbitrap Astral).

No SDRF was built. Nothing public says which of the six raw files belongs to which experimental group.

## What was checked

- PRIDE record and file list (6 raw files, DIA-NN `report.tsv`, protein and precursor matrices, FASTA,
  `Match_result_README.txt`): https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD084275
- The PRIDE description only says liver tissue from ischemia-reperfusion models "treated with or without
  drug-loaded nanoparticles". It gives no group list, group sizes or per-file labels, and does not say
  whether sham or vehicle animals were included.
- `report.pg_matrix.tsv` and `report.tsv` name runs only by the file code `FPEP260182950-1A` to
  `FPEP260182955-1A`. `Match_result_README.txt` is a generic vendor description of the output columns.
- Raw file headers of the first five files (ranged download): acquisition path, method file and vial position
  only; no sample name or group. The header of the sixth file (`...955`) was not read, because the download
  connection was repeatedly reset.
- No publication is linked in PRIDE, and a Europe PMC search for the accession returned no hit.

## What would unblock it

A per-file group table from the submitters (which of the six files is sham, injury model, or
nanoparticle-treated, and which drug/nanoparticle), or a publication that gives it. Numeric order of the file
codes and protein abundance patterns are not used to assign groups.
