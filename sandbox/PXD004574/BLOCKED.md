# PXD004574 - BLOCKED

Reason: no source says which of the 13 DDA runs is which SAX fraction, the unfractionated digest or a repeat injection, so comment[fraction identifier] and comment[technical replicate] cannot be filled.
Unblock: a run-to-fraction table (13 file names with SAX fraction or unfractionated, and injection number) from the submitters.

## Details
- Deposit (21 files) has 13 DDA mzXML.gz runs: yanliu_L130104_002, L130109_041, L130322_005 and L130322_007 to 015. The SWATH wiff files of the twin cohort are not in it; they are in PXD001064.
- Source material is stated: SAX fractions of depleted, trypsinised pooled plasma (Rosenberger 2017, doi:10.1038/nbt.3908; Liu 2015, doi:10.15252/msb.20145728).
- Liu 2015 describes six SAX fractions plus the unfractionated depleted digest (seven preparations), against 13 runs. File names are opaque. mzXML headers (first 40 kB of 12 runs read) carry only the file name. The PXD001064 sample table lists SWATH runs only.
- The 13 runs correspond to the DDA mzXML files of PXD001064: decompressed sizes are identical for all 13; for L130322_005 the first and last 1 MiB are byte-identical too. The existing PXD001064 SDRF covers DIA only. A maintainer should decide under which accession the DDA runs are annotated.
- Not read: Nature Biotechnology supplementary files (publisher returned HTTP 503; Europe PMC supplementaryFiles returned no archive). Liu 2015 supplements: text search of the two PDFs and the workbook showed no run-to-fraction table.

No draft SDRF was written.
