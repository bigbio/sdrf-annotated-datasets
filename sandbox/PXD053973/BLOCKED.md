# PXD053973 - BLOCKED

**Project:** HIIT and Pregnancy: Proteomic Insights into Metabolic and Immune Adaptations
**Publication:** Goik et al., Sci Rep 2025, doi:10.1038/s41598-025-22991-3 (PMID 41214136, PMC12603284)
**Reason:** No source read states what the run name codes mean, so the SWATH runs cannot be assigned to group (HIIT or education), visit (before or after 8 weeks), timepoint (T1, T2, T3) or participant. The deposit also lists .wiff.scan files without their .wiff files.
**Unblock:** The submitters provide a table of every deposited run with participant, study group, visit, timepoint and technical replicate (and, for library runs, the pool, fraction and replicate), and deposit the missing .wiff files.

## Design stated by the paper

18 participants (9 HIIT, 9 education); urine before and after the 8-week intervention, each at T1 (before the exercise test), T2 (up to 15 min after) and T3 (60 min after); each sample run in three technical replicates by SWATH on a TripleTOF 5600+. A separate spectral library was built from fractionated pooled urine, acquired by DDA.

## File names

328 files: 327 .wiff.scan and one ProteinPilot .group file.

- 1a, 1b, 1c followed by 1-18 and .1-.3 (159 files; 1b17 is absent)
- 2a, 2b, 2c followed by 1-9 and .1-.3 (80 files; 2a2.2 is absent)
- 37, 38, 39, 43, 44, 51, 53, 57, 66, each as NN-2a.1-.3 (27 files) and NN-2aIDA (9 files)
- BibliotekaGoik_1-50, _1PM and _2PM (52 files)

The publisher supplement labels its comparisons 1(T1)n-1(T2)n and 1(T1)n-1(T3)n (n up to 18) and the same with prefix 2 (n up to 9). It has no file names and no legend for the prefixes 1 and 2, nor for the letters a, b and c. Resemblance between these labels and the file names is not a stated mapping. The NN-2a runs are not explained anywhere.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD053973 and .../files/all. No sample table or design file is listed.
- Full text: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12603284/fullTextXML
- Supplement (sheet names and cell text): https://pmc-oa-opendata.s3.amazonaws.com/PMC12603284.1/41598_2025_22991_MOESM1_ESM.xlsx
- Not read: the 1.4 GB .group library search file and the run files themselves. The trial registration NCT05009433 cited by the paper was not consulted.

No SDRF was drafted.
