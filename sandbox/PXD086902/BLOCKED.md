# PXD086902 - plasma proteomics after spinal cord injury (DIA)
Status: BLOCKED (no SDRF built): the run-to-subject mapping is not stated.
- Deposit: 30 DIA runs (30DIA_1..30), 12 DDA library runs.
- Demographics_VSNproteins.csv lists SubjectID 1-30 with group, sex, age, injury level, AIS, weeks post injury.
- Protein_matrix_raw.csv columns are named Control-M_5, Subacute-F_26, ...: they link SubjectID to group and sex, not to a raw file.
- Raw headers (runs 1, 2, 5) carry only the run number and vial (BA<n>).
- The matrix column order is neither numeric nor obviously the file-name order, so nothing confirms run number = SubjectID. The paper is not open access.
- Unblock: submitter confirms that 30DIA_<n> is SubjectID <n> (the likely reading). Then the SDRF follows directly from the demographics CSV (30 rows; DDA runs excluded from a DIA SDRF).
