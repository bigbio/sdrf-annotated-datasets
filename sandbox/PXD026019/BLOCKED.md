# PXD026019: BLOCKED

## Reason
1. Replicate structure is not established. The paper reports "means +/- SD from four replicates" for each excised CN-PAGE band (Figure 11, Supplemental Figure S1) but never says whether these are independent plants or thylakoid preparations, or repeated gel lanes/bands from one preparation. An SDRF must assert one or the other through `source name` and `characteristics[biological replicate]`.
2. The band of three runs (suffixes 21, 23, 24) is not identified by any source. Their protein content (LHCB3 absent, LHCB6 present) points to the lhcb3 line, but they appear in no figure.

No SDRF was written.

## What was established: run to sample group
The deposited files carry only numbers. Summing the deposited MaxQuant protein-group intensities per run and taking ratios to CP43 (LHCB proteins), or to total LHCB4 (isoforms), reproduces the published bar charts for consecutive run blocks. This is a reconstruction from the deposited results, not an author-provided sample sheet.

| Run suffix (file name after `MQID1001_`) | Genotype | CN-PAGE band |
|---|---|---|
| 01, 02, 03_2, 04 | wild type (Col) | C2S2M2 |
| 05, 06, 08 | wild type | C2S2M |
| 09, 10, 11, 12 | wild type | C2S2/C2SM |
| 13, 14, 15, 16 | lhcb6 | C2S2M |
| 17, 18, 19, 20 | lhcb6 | C2S2 |
| 21, 23, 24 | lhcb3 (inferred from protein content) | not stated |
| 25, 27_3, 28_2 | lhcb3 | C2S2M |
| 29, 30, 31_2 | lhcb3 | C2S2 |
| 33, 34_2, 35, 36 | lhcb3 lhcb6 | C2S2 |

Agreement with the figures (bar heights digitized from S1, read by eye from Figure 11):
- Six groups agree within 0.004 on every value, one within 0.014.
- lhcb6 C2S2M agrees within 0.024 (LHCB4.1/4.2 fractions).
- WT C2S2M2 agrees on eight of nine values; LHCB1/CP43 is 1.67 computed against 1.31 published (unexplained).

Numbers 07, 22, 26 and 32 are not deposited. The search output folder is named "some replicate exlusion" (sic), so three groups have three runs although the figures say four replicates.

## Evidence checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD026019
- Deposited `mqpar.xml` and `txt.zip` (summary, parameters, proteinGroups, QC report, tables): experiment names are the run numbers only.
- Raw file headers (31 of 32 read): autosampler positions and an internal-standard comment, no sample names.
- Article full text and supplement (PMID 34618099, https://doi.org/10.1093/plphys/kiab396).
- Sibling dataset PXD023071 record (thylakoid membranes): does not describe these gel-band samples.

## What would unblock it
- The authors' sample sheet, or a statement of what the four replicates are (biological or technical, and which runs share a plant pool or preparation).
- The band identity of runs 21, 23 and 24. The text once mentions proteomics of an "lhcb3 C2S2M2 band", yet also says no distinct C2S2M2 band was seen in lhcb3.
- Whether runs 05/06/08, 25/27_3/28_2 and 29/30/31_2 had a fourth replicate that was excluded.

## Technical values for a future annotation
- Arabidopsis thaliana; in-gel trypsin digestion; label free; DDA.
- Q Exactive HF-X according to the paper and raw headers (the PRIDE record says Q Exactive HF).
- MaxQuant search: Trypsin/P, 2 missed cleavages; fixed carbamidomethyl (C); variable oxidation (M), protein N-terminal acetyl, deamidation (NQ); 4.5 ppm precursor (main search), 20 ppm fragment.
- The deposited parameters show MaxQuant 1.6.16.0 and a FASTA dated 2020-04-22; the paper says 1.6.17 and 12-08-2020.
