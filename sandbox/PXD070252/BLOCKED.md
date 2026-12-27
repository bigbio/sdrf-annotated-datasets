# PXD070252: not ready for datasets/

The text below is the annotating agent's report.

# PXD070252 (4-ONE crosslinking / chemoproteomics) -- BLOCKED, no SDRF built
Reason: the sample-to-file mapping cannot be established for 17 of 23 raw files.
- 6 runs resolved: 20260409_ZP_1275_G/H/I = 4-ONE alkyne enrichment replicates, J/K/L = non-specific binding controls (Source Data, sheet "Fig S23").
- 17 runs unresolved: 20250224_RH_ZP1-8, 20250404_RH_ZP_9-16, 20250602_RH_ZP_1075. No concentration, probe (glycine vs thioglycolic acid) or replicate assignment in the paper, SI PDFs, Source Data workbook, PRIDE protocol, file names or the raw headers read (ZP5, ZP_9, ZP_13, 1075).
Sources: PRIDE record and file list; paper and supplements from the PMC open data bucket (Europe PMC lookup in `sdrf-tools fetch` returned HTTP 500).
Not opened: the .msf files (0.2-4.3 GB); ZP1 header download failed.
Would unblock: an author run list mapping ZP1-ZP16 and ZP_1075 to conditions.
