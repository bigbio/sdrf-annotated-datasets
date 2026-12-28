# PXD018180-hye-dia

HeLa/yeast/E. coli mixtures A and B, PASS-DIA and conventional DIA triplicates. 12 rows, 43 columns.

Templates: ms-proteomics, human, cell-lines, dia-acquisition.

## Limitations
- Publication main text is closed access; the abstract and the Supporting Information (figshare) were read.
- One preparation per sample, so biological replicate is 1 everywhere (inferred from the description).
- HYE Mixture B E. coli amount: SI prose says 200 ng, Figure S4A says 5% with expected log2(B/A) -2; 50 ng recorded. Authors should confirm.
- Conventional DIA rows carry Spectronaut settings read from the deposited .sne (dynamic tolerance recorded as not available; library modifications include Deamidated N,Q); the .sne was read only in part.
- MCF10A: pGlyco parameters are not deposited; tolerances are not available and N-glycan modifications are not encoded.
- HeLa digest is a commercial standard; the vendor protease was not verified (trypsin per SI and search).
- technical replicate numbers distinguish injection series within a file (for example HeLa full-range injections and gas-phase series).

Status: repaired after external review, awaiting re-review.
