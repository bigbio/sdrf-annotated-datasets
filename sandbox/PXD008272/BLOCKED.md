# PXD008272: BLOCKED

Reason: no-sample-map. No public source says which cell line, treatment or cell-cycle state each of the 24 samples (CA51#-CA74#) is.
Unblock: the submitter provides, for CA51#-CA74# (positions 001-008 of sets MLN-1, MLN-2, MLN-3), the cell line, treatment, synchronisation and biological replicate.

## What is known

- 52 raw files (human, Q Exactive HF per raw headers): 24 samples, each with a 120k unscheduled PRM run ("MLN-n") or a DDA run ("-DDA"), and a 60k scheduled PRM run ("MLN-n-2"). Method names and sample IDs are in `evidence/raw_header_sequence.tsv`.
- Vials run C1-C8, D1-D8 and E1-E8 for MLN-1, MLN-2 and MLN-3. This fits three replicate sets, but no source states it.
- The paper (doi:10.1098/rsob.170253) describes HEK 293T asynchronous DMSO/MLN4924, HEK 293T thymidine-arrested DMSO/MLN4924 and U2OS T-REx myc-PLK4 with or without doxycycline, each n=3. That is 6 conditions for 8 positions, and it does not link any of them to run names.

## Sources checked

PRIDE record and file list; full text (PMC5830536); supplementary figures PDF and captions DOCX (figshare collection 3989112, which holds only these two items); deposited mzid (one merged "Uncategorized sample", no condition labels; spectrum titles give run names only); the first 64 KiB of all 52 raw files (sequence name, sample ID, vial, method; no condition).

The PRIDE record also lists the instrument as "Q Exactive", while the paper and raw headers say Q Exactive HF. A future annotation should use Q Exactive HF.
