# PXD053639 - BLOCKED

**Project:** Subcellular fraction kidney proteomics in MGME1 knockout mice (Mus musculus, timsTOF Pro 2, dia-PASEF).
**Publication:** Bahat et al., Nature 2025, 647:726-734, https://doi.org/10.1038/s41586-025-09541-7 (PMC12629987).

## What the deposit establishes
- 36 `.d.zip` runs numbered 001-036 (plate wells S2-A1 to S2-C12), one Spectronaut result archive and a FASTA.
- The study design: kidneys of 55-week-old Mgme1+/+ and Mgme1-/- mice, 6 per genotype, each as total lysate,
  mitochondrial and cytosolic fraction (2 x 3 x 6 = 36, Extended Data Fig. 1d, e).

## Why no SDRF is proposed
Nothing read says which run is which genotype, fraction or mouse. The run names differ only in the running number,
well and acquisition number. Assigning them by run order, by the column order of the heat map, or by intensity
patterns would be a guess.

## What was checked
- PRIDE record and file list.
- Full text of the article (Methods, figure legends) and the Extended Data Fig. 1 image (columns are labelled by
  genotype, fraction and mouse number, not by file).
- Source-data workbooks (MOESM5-MOESM20): none names the proteomics runs. The supplementary PDFs were not read.
- `0255_RESULTS.zip`: the Spectronaut setup lists all 36 runs with `Condition: Not Defined` and replicate = running
  number; the report table names columns by run file only.
- `SampleInfo.xml` inside 18 of the 36 `.d.zip` archives: empty description, sample ID equal to the file name.

## What would unblock it
A table from the submitters mapping run numbers 001-036 (or well positions) to genotype, fraction and mouse.
