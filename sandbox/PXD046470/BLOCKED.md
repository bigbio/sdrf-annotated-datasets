# PXD046470

Reason: no-sample-map. The 18 SWATH runs of this C. elegans study cannot be assigned to strain, RNAi treatment, age and replicate.
Unblock: the submitter supplies a table with these values for each run number (anfossat_I20628_009 to _079).

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD046470 (no sample protocol per run)
- Paper (PMC10766642) and all 18 supplementary files: group comparisons only, no run names
- `20200811_204213_2020_0508_C_elegans_Report.tsv` (Spectronaut): no condition column; runs 076 to 079 are missing and run 072 is cut off
- Headers of all 18 `.wiff` files: sample names are Sample009 to Sample077

The paper compares N2, COL-120 overexpression, col-10(tm6673), daf-2, daf-2;col-10 and dpy-18(ok162) animals on L4440, daf-2 or col-120 RNAi at day 0, 4 or 8. The protein quantities in the report do not separate into clear replicate groups, so no assignment was reconstructed from them.

To settle when the file is annotated: the `.wiff` files give the instrument label 6600TTOF and a 120 min gradient method; the paper and PRIDE give TripleTOF 5600 and 90 min.
