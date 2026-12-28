# PXD080805 blocked

Reason: the deposit's modern-tooth files cannot be assigned to samples (Adult-F2.raw duplicates Adult-H4.raw; original names in the raw headers and the paper's cohort sizes disagree with the deposited names).
Unblock: the submitter replaces Adult-F2.raw and supplies a file-to-donor/tooth/sex table for the modern files and for the nine unlisted Rajhrad files.

Checked:
- PRIDE record, file list, parameters.txt, summary.txt, evidence-marine.txt, metadata-LCMS2.txt: https://www.ebi.ac.uk/pride/archive/projects/PXD080805
- Paper and supplements (PMC13640426, doi 10.1021/acs.jproteome.6c00163)
- First 64 KiB of all 87 raw files (original path, date, method, instrument)

- files-missing: Adult-F2.raw is the same acquisition as Adult-H4.raw (same size, identical first 64 KiB, identical tail segment and summary.txt statistics), and the authors' PEAKS table lists no Adult-F2.raw: the female sample F2 appears to be absent from the deposit.
- contradicting-evidence: Modern teeth: raw headers give other original names (HSm, HSm1-3, HS02-HS07, M3-LG, M3-bis-LG, inconnu3-1/2/3, SF-HSd, FB-HSd, juv5, juv6, F1-F3); the deposit has 5+5 juvenile files while the paper reports 4 male and 4 female juveniles, and the PEAKS table uses 6+8 names. Donor, sex and independence of the files are not settled.
- replicates-unknown: 11p, 11p-1, 25Mi, 27, 29, 52, 52-1, 65q-1 and 99-1 are not in metadata-LCMS2.txt, and the relation between X and X-1 files or between 27/29/52 and H27/H29/H52 (same tooth on a second LC setup, or another tooth) is not stated.

A validating draft is in PXD080805.sdrf.tsv (not for publication).
