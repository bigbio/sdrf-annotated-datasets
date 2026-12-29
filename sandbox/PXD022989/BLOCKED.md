# PXD022989: not ready for datasets/

The text below is the annotating agent's report.

# PXD022989: BLOCKED (no SDRF built)

Immunoprecipitation-MS with recombinant kidney-allograft B-cell antibodies on HEp-2 lysates. Paper: Asano et al., Nat Commun 2021, PMC8285506, doi:10.1038/s41467-021-24615-6.

## Established
- YA3 (2019-09-13, 6 runs): 61B5, 62A4, 62B9, 62H8, 7A5, 7E3 (deposited MaxQuant summary and index).
- YA2 (2019-06-03, 8 runs): B9, B5, A4, G7, each as a "Cyto" and a "Nuc" run.
- Supplementary Data 3 lists antibodies 6-1B5, 6-2A4, 6-2B9 and 6-2H8 (and 6-2G7).

## Blocker
- The paper describes nuclear-lysate IPs with three antibodies (6-2A4, 6-2B9, 6-1B5) and two negative controls (7-1A5, 7-1E3), with three biological replicates. The deposit does not reconcile with this design.
  - It has cytoplasmic runs the paper does not describe.
  - It has two antibody labels (62H8 and G7) that the paper's IP experiment does not include.
  - YA2 has no negative controls and its labels carry no patient/clone prefix.
  - No source says which runs form the three replicates.
- Sample identity (especially YA2) and replicate structure therefore cannot be established without guessing.

## Sources tried
PRIDE record and file list, paper full text, supplementary files MOESM1-9 (MOESM1 not searched beyond mass-spectrometry keywords, MOESM10 source data truncated in download), deposited MaxQuant summary, parameter and index files.

## To unblock
A run table from the authors: antibody clone, lysate fraction and biological replicate for each of the 14 raw files.
