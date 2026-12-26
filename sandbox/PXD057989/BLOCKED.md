# PXD057989: blocked (no SDRF built)


## Finding
RAW.7z is 38,783,680,512 bytes on PRIDE, but its 7z start header places the end header (file table) at offset 39,143,976,540 + 32 (40 bytes): about 360 MB beyond the end. 7z tools cannot open it (py7zr: next header size exceeds the archive size). QC_RAW.7z opens (9 QC runs only). No other raw file or volume is deposited.

## What is ready for a later build
SEARCH.zip (Spectronaut 18.3 directDIA) has SOL2024018_ConditionSetup.tsv mapping 27 runs SOL2024018_<n>_<well>_1_<id>.d to conditions LR (13) / SR (14) with replicate numbers; Trypsin/P + LysC, 2 missed cleavages, fixed carbamidomethyl C, variable oxidation M, human reference proteome April 2023. Paper: PMID:40490938 (PMC12148951), plasma NK cells from 31 mCRC patients before cetuximab, responders vs non-responders; PRIDE says 1 NR and 2 R excluded after QC (28 expected, 27 runs searched; unexplained). Whether LR = responder is not yet confirmed from the supplement.

## To unblock
A complete re-upload of RAW.7z (or the individual .d folders).
