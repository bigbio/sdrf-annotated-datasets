# PXD064886: BLOCKED (partial SDRF provided)

Reason: no-sample-map. The 7 HEK293T in-gel reporter runs (S23035-3ndbatch-1..7) cannot be mapped to tRNA-Ser variant (2-3 / 2-5, wild type / G35A) or replicate, and the 2 timsTOF pull-down archives (876-1, 876-2 .d) lack a stated reporter construct and replicate meaning.

Unblock: the submitter provides a run-to-sample table for S23035-3ndbatch-1..7 and the two .d archives, and confirms whether the -1/-2/-3 suffixes of the S24020 runs are biological replicates.

## Checked
- PRIDE record and file list; full text (PMC12993449); supplementary PDF (methods, Table S2, figure legends); figshare file 10.6084/m9.figshare.30611138 listing (tRNA sequencing only, not downloaded).
- Deposited db.pep.xml (searches only the 12 S24020_* runs), ptm.pep.xml and ptm.mzidentml (GFP-mCherry, 876-1).
- Raw headers of all 20 Thermo .raw files and mzXML headers: S23035 runs differ only in name and vial (consecutive positions); no sample text.

## Partial file
PXD064886.sdrf.tsv: the lymphoblastoid cell line proteomes (13 runs: 12 S24020_* on Orbitrap Exploris 240 and S24020-876-3-July24 on Orbitrap Fusion Lumos; lines GM20847, GM20876, GM20878, GM20896). Biological replicate numbers are inferred (see evidence limitations). Not independently reviewed.
