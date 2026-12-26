# PXD066510: not ready for datasets/

Raw-file headers contradict three deposited file names, and the group letters have no source.

## Latest review of PXD066510 (FAIL)
BLOCKED: the file-to-group mapping rests on an inferred letter code, and raw headers show that at least three deposited files were acquired under another group's name.

- **blocker** (rows MIRI_M1, MIRI_M2, SF_MIRI_S3 (M1.raw, M2.raw, S3.raw): source name, disease, sleep condition, factor values): The deposited names of three files differ from their acquisition names and cross the M/S groups. The SDRF assigns by deposited name and does not report this. Correction: obtain a submitter sample key that explains the renaming; do not assign groups until then.
- **blocker** (all rows: source name, characteristics[disease], characteristics[sleep condition], factor value[*]): No source states that C = sham, M = MI/RI and S = SF + MI/RI. The protein-abundance cross-check is not a source of sample identity. Correction: cite an explicit key (submitter, supplement) or keep the accession blocked.

