# PXD013426 - BLOCKED (no SDRF built)

Reason: the day-0 channels cannot be assigned to donor lines, so biological samples cannot be told apart.

- The TMT10 channel-to-time-point map IS available: paper PMC6961840, Figure S3B (6 blocks; per block 8 samples and 2 pooled references). Deposit: 6 blocks x 8 fractions = 48 mzML files.
- Three donor iPSC lines (2 male, 1 female), days 0-14, n = 3 per day. Days 1-14 appear 3 times each across blocks. Day 0 appears 6 times (once in every block).
- No source says which block belongs to which line. Figure 6B marks lines per point in a UMAP but not blocks. GEO GSE137920 covers RNA-seq only. The linked repository ed-lau/jcast (current main) has no TMT sample sheet that I found. A web search found none.
- So it is unknown which two day-0 channels come from the same line. Six distinct source names would assert six biological samples.
- Pairing blocks 1-2, 3-4, 5-6 as lines is plausible but unsupported.

Channel map read from Figure S3B (column order as printed: 126, 127C, 127N, 128C, 128N, 129C, 129N, 130C, 130N, 131; values are days, R = reference)
- Block 1: R 12 10 4 0 6 R 8 2 14
- Block 2: 7 R 5 3 9 13 0 1 11 R
- Block 3: 8 4 12 2 14 10 6 0 R R
- Block 4: 0 11 R 1 13 R 7 3 5 9
- Block 5: 6 0 2 8 R 4 12 R 14 10
- Block 6: 5 1 R 13 7 R 9 11 3 0

To unblock: the authors' block-to-cell-line table.
