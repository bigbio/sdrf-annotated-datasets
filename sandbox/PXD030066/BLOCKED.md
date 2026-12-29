# PXD030066: BLOCKED

Reason: no-sample-map. No inspected source states which cell line (MOLM13, THP-1, HL60, K562) any of the 40 raw files holds.

Unblock: the submitter states the cell line of each batch (HFX2_FFRA210032912, 210032913, 210032914, 21H001144), or deposits MaxQuant summary.txt, evidence.txt or mqpar.xml. A curator could instead search one run per batch and compare with the per-line columns of peptides.txt; that would be an inference, not a stated mapping, and was not done here.

## Checked
- PRIDE project record and complete file list (40 raw, proteinGroups.txt, peptides.txt): no file-to-line mapping.
- proteinGroups.txt and peptides.txt: columns per cell line (HL-60, K562, MOLM13, THP-1), no raw file names.
- Raw headers (first 3 MB, one file per batch): acquisition paths run1 to run4, vial positions, instrument Q Exactive HF-X; no cell line name found.
- GEO GSE189394: RNA-seq of the four lines only.
- Authors' code repository ShellyCoder/LncReader: README and RNA-Ribosome-MS.xlsx (symbols and sequences in the parts read).
- Europe PMC: not open access, no supplementary files returned. Publisher page: HTTP 403. The paper was therefore not read.

## Facts for a later annotation
- Human, four leukaemia cell lines, label-free DDA, trypsin, iodoacetamide, high-pH reversed-phase with 10 fractions per sample.
- Four batches of 10 raw files each, consistent with one sample per line with 10 fractions; the batch-to-line order is unknown. Do not take it from the order in which PRIDE lists the lines.
