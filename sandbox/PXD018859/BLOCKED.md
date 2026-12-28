# PXD018859: not annotated

BLOCKED: all 18 raw files (`.baf`, Bruker solariX XR FT-ICR, 15 T).

## Blocking issue

According to the record and the paper the runs hold only MS1 spectra. The PRIDE protocol and the paper say the instrument "was operating in survey LC-MS mode", and the peptides were assigned by accurate mass (2 ppm) with Linx. Each deposited Linx result names its input as "(MS1 export)". The `.baf` files themselves (about 3 GB each) were not opened.

`comment[proteomics data acquisition method]` is required by `ms-proteomics` 2.0.0, must be a descendant of PRIDE:0000659 and allows neither `not available` nor `not applicable`. PRIDE has no term for MS1-only acquisition. Data-dependent acquisition would be false.

## What is documented

File names are `<acyltransferase>_<toxin>_<n>`. The FASTA header inside each Linx file confirms the toxin.

| files | sample |
|---|---|
| CyaC_CyaA_1, _2 | *Bordetella pertussis* CyaA acylated by CyaC |
| HlyC_CyaA_1, _2 | CyaA acylated by HlyC |
| RtxC_CyaA_1, _2 | CyaA acylated by RtxC |
| CyaC_HlyA_1, _2 | *Escherichia coli* HlyA acylated by CyaC |
| HlyC_HlyA_1, _2 | HlyA acylated by HlyC |
| RtxC_HlyA_1, _2 | HlyA acylated by RtxC |
| CyaC_RtxA_1, _2 | *Kingella kingae* RtxA acylated by CyaC |
| HlyC_RtxA_1, _2 | RtxA acylated by HlyC |
| RtxC_RtxA_1, _2 | RtxA acylated by RtxC |

- Host: *E. coli* BL21/pMM100; recombinant toxins purified from inclusion bodies.
- Digest: trypsin in solution, no reduction or alkylation described.
- Search: Linx, tryptic, up to 3 missed cleavages, 2 ppm; variable Oxidation (M) and lysine acylation: C12, C12-OH, C14, C14-OH, C16, C16:1, C18:1.

## What is missing

A PRIDE term under PRIDE:0000659 for MS1-only acquisition, or a reserved word allowed in that column.

## Replicates

The Table 1 footnote of the paper says: "Average values are calculated from determinations performed with two different toxin preparations." With two runs per toxin and acyltransferase pair, `_1` and `_2` are most likely these two preparations (biological replicates 1 and 2). No source links the suffixes to them outright.

## Sources checked

- PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD018859
- Paper, doi:10.1074/jbc.RA120.014122 (PMC7363117), and its supporting MS Data workbook
- The 18 deposited Linx result files and 3 FASTA files
- Descendants of PRIDE:0000659 in OLS
