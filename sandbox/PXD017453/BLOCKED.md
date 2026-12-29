# PXD017453 - BLOCKED

**Project:** Proteogenomic subtyping of chronic lymphocytic leukemia (Homo sapiens, TMT10plex, IPG-IEF fractions, Q Exactive HF)
**Publication:** PMID 36266272, doi 10.1038/s41467-022-33385-8 (PMC9584885)
**Reason:** duplicate of PXD028936, which is already annotated in datasets/PXD028936/. All 320 raw files of PXD017453 are in PXD028936 with the same names and byte sizes.
**Unblock:** none needed for these runs: use datasets/PXD028936/PXD028936.sdrf.tsv. A curator would have to decide that PXD017453 needs its own copy of the annotation.

## What was checked

- PRIDE record and full file list (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD017453/files/all): 331 files, 320 of them RAW (8 TMT sets A-H, 40 fractions each, including 3 reruns)
- PXD028936 record and file list (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD028936/files/all): same title and publication, 320 RAW with identical names and sizes (the file lists gave no checksums, so contents were not compared)
- The paper's data availability statement names PXD028936 (discovery set) and PXD024544 (DIA validation). Its full text does not mention PXD017453.
- Only in the PXD017453 file list: peptide and PSM tables of the separate acetylation and monomethylation searches. SEARCHfiles_description.txt differs in size between the two.
- TMTchannels_Sample_table.txt of PXD017453 (https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/06/PXD017453/TMTchannels_Sample_table.txt, sha256 c0b75498d8b434c9cae77bb8d9a811fe7c4b0f32d1f25ffc18b46bb31aa40ddb): its set and channel to patient map agrees with the individual column of datasets/PXD028936 on all rows; the only difference is the wording for the reference pool ("pool" in the table, "pooled" in the SDRF)

## Not obtained

- SEARCHfiles_description.txt of PXD017453: HTTP 403, not retried by another route
- Paper supplements: the Europe PMC supplementaryFiles download did not complete and the publisher returned HTTP 503
