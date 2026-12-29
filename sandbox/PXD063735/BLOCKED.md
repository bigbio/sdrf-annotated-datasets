# PXD063735 BLOCKED

Reason: HDX-MS of purified Myxococcus xanthus ParA/ParA-D60A. The 12 deposited raw files are zip archives, one per dataset and protein state, each holding 18 Waters .raw runs (HDX 0, 10, 30, 100, 1000, 10000 s in triplicate; ZIP listings read for 10 of 12, names for all in DescriptionOfRawDataFiles.xlsx). A one-row-per-run table needs 216 rows that repeat the archive name with distinct assay names; sdrf-tools build refuses a label-free data file claimed by more than one row. A 12-row table would drop exchange time and replicate, and mix HDMSE and MS-only runs in one row.

Unblock: Allow sdrf-tools build to emit several assay names per archive (then build from samples.tsv), or have the submitter deposit each .raw run as its own file.

Looked at: PRIDE record and file list, DescriptionOfRawDataFiles.xlsx, Supplementary_Data_1.xlsx, FASTA files, PLGS search zips, ZIP listings and raw headers by HTTP range. The publication text was not read.

Working tables kept: samples.tsv (216 rows, one per run) and technical.tsv. No SDRF was produced.

Notes for a later build: instrument SYNAPT G2-Si (MS:1002726); PLGS search on undeuterated runs only, non-specific digest, no modifications, tolerances set automatically per run; HDMSE for t0 runs, MS-only ion mobility for exchanged runs (no specific PRIDE acquisition term found).
