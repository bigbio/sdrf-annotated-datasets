# PXD054790 blocked

Reason: no-sample-map. The deposit holds 1236 raw files. The deposited sample table (sample_info.txt, identical in size to Table S1 of the paper) and the file list (sample_labels.txt) cover 1172 of them. For the other 64 raw files no source read states which sample, tissue or condition the run holds: 23 *_TCPA_KUSTER_normal_tissues_A-W, 13 *_TCPA_OST_DIA_*, 11 *_WSLA_DIA_P*, 6 *_TCPA_DIA_Esophagus_*, 4 *_PCZA_DIA_*, 2 *_TCPA_ICK_*, 2 *_BRCA_DIA_Rdam_*, 1 *_Gastric_*, 1 *_TCPA_HN_*, 1 *_TCPA_CA_*. The PRIDE data processing text says the unfiltered matrix had 1236 samples, but the deposited protein_report.txt and Table S1 have 1172.

Unblock: A table giving, for each of the 64 unlisted raw files, its sample and sample annotation (or stating that it is a QC, repeat or excluded run of a named sample), and confirmation that sample S<n> is file number n of sample_labels.txt. (submitter)

Kept: partial_sample_map.tsv (1172 files with sample annotation), unmapped_files.txt (64 files).
