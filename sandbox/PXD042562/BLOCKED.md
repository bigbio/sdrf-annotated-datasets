# PXD042562

Reason: spec-limitation. The nine deposited RAW files are zip archives, each bundling several Waters .raw acquisitions from different samples and HDX labeling times (for example M3_Gq_Set1.zip holds 14 runs: Gq alone, M3 alone and M3 with Gq, non-deuterated and 10 to 10000 s; each M3_ICL3_Gq zip holds 16 or 17 runs for Gq alone and three ICL3 peptides). SDRF needs one row per sample and data file, and allows an archive as comment[data file] only when it holds a single acquisition. The individual runs are not listed as deposited files.

Unblock: Submitter redeposits each .raw acquisition as its own file or single-run archive (or a curator decides how multi-sample archives are to be recorded). Submitter also confirms the file named Gq_0s_set2.raw inside M3_ICL3_Gq_Set1.zip and the missing non-deuterated run in M3_ICL3_Gq_Set3.zip.

Checked: PRIDE record and full file list; full text of the paper (PMID 38521872); central directory of all nine zips read by byte range (evidence/zip_listing.json); strings of the deposited SupplementaryData.xlsx (summary table: time points 10, 100, 1000, 10000 s; 3 biological replicates); first rows of two peptide identification CSVs. No raw data or raw headers were read.

Not settled: which of the two deposited instruments (Xevo G2 QTof, Xevo G2-XS QTof) acquired which run.
