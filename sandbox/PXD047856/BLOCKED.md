# PXD047856: not ready for datasets/

The text below is the annotating agent's report.

# PXD047856 - BLOCKED (no SDRF built)

Study: Russo et al., Commun Biol 2024, doi:10.1038/s42003-024-06910-2 (PMC11424642). Cyanobacterial exoproteomes (culture supernatant) and endoproteomes, diaPASEF.

## Why the sample identity of the runs cannot be established
- Synechococcus_microplate.zip holds 16 runs (112-127). Fig. 2 reports n = 3 biological replicates for microtube versus microplate; the authors' Figure2 notebook (Zenodo 13606930) puts all 16 in one group. No source says how the 16 split into cultures and preparation replicates.
- Nostoc: paper Fig. 3 says n = 4, the deposited Spectronaut report and Figure3 notebook use 10 runs (153-162), the zip holds 4 (159-162), one of which (162) has about twice the protein groups of 159-161.

## Deposit defects
- Synechocystis_KO_ENDO.zip is a copy of Synechocystis_KO_EXO.zip (identical member CRCs, runs 108-111). The mutant endoproteome runs in the deposited report (104-107) are not in the deposit.
- WT exoproteome run 101 is in the report but not in Synechocystis_WT_EXO.zip; HD run 132 is in the report, the HD zip holds 128-131.
- The files of PXD072314 (additional files of this project) cover Fig. 1 and the hfq exoproteome, not these gaps.

## Sources tried
PRIDE record and files, zip directories, Files.zip report tables, PMC article HTML, Zenodo code record. Supplementary PDFs/XLSX not obtained: Europe PMC supplementaryFiles "Connection refused", Springer static-content HTTP 503, PMC serves a download challenge. Europe PMC fullTextXML returned HTTP 500.

## Unblock
A run table from the authors (culture, preparation replicate, condition per run) and a corrected KO endoproteome upload.
