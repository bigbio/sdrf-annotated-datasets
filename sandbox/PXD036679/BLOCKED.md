# PXD036679 annotation blocked

PXD036679 (Coxiella burnetii NMII axenic culture, AN296 Mip inhibitor vs vehicle, PLoS Pathog 2023, PMC10348545, DOI 10.1371/journal.ppat.1011491, PMID 37399210) is a label-free DDA study (Q Exactive Plus, MaxQuant 1.6.17.0, trypsin/Lys-C S-Trap digest) with 16 deposited raw files: `20210219_Nsco_1820_MT_B1.raw` ... `B16.raw`.

The run -> sample/condition map is not available:
- **Deposited `mqpar.xml`:** experiment names are just "1".."16" (one per raw file), no fractions, no reference channel, no design table.
- **Paper:** states the design only as "100 uM AN296 or vehicle control" (0.2% DMSO, 24 h, day-3 culture) and that "biological replicates were grouped". It never states the number of replicates per group, and nothing links `B1`-`B16` to AN296 or vehicle. 16 runs could be 8 + 8, but the split and the order (blocked or interleaved) are unknown. Any assignment would be a guess.
- **Other deposited files:** `MQ_search_results.zip` (contents not opened; mqpar shows no design), `checksum.txt`.
- **PX record:** publication field says "pending" (stale); the paper does cite PXD036679 in Methods. PX instrument says Q Exactive; paper says Q Exactive Plus (raw headers not read).

Search parameters are recoverable (fixed Carbamidomethyl C; variable Oxidation M and Acetyl protein N-term; trypsin; fasta Coxiella), but with no run identities no SDRF is emitted.

**Evidence checked:** ProteomeCentral PROXI record (file list, 16 raw files), PRIDE FTP `mqpar.xml`, PMC10348545 full text (Methods, Results, Table 1 caption, replicate mentions).

**To unblock:** the authors' sample list for B1-B16 (AN296 vs DMSO, replicates), e.g. from the Perseus grouping, `experimentalDesignTemplate.txt` / `summary.txt` inside `MQ_search_results.zip` (zip central directory not readable from this environment), or the paper's supplementary tables.
