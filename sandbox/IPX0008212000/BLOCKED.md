# PXD050026 / IPX0008212000 - BLOCKED

**Project:** Protein corona composition of polydopamine iron oxide microparticles used to detect microthrombi in ischemic stroke.
**Subproject IPX0008212001:** "Physiomic" (Homo sapiens, timsTOF Pro, DIA-NN).

## What the deposit contains
- 12 RAW archives: `220926-Sple-1/1C/1D`, `Sple-5/5C/5D`, `Sple-6/6C/6D`, `Sple-7/7C/7D`.
- A DIA-NN `report.pg_matrix.tsv` whose sample columns are **21**: `Sple-1..7` each with a plain, `C` and `D` version (`Sple-1`, `Sple-1C`, `Sple-1D`, ..., `Sple-7D`).
- No protocol text, no sample summary and no group definitions; the only structured object is Homo sapiens.

## Why no SDRF is proposed
The sample codes are not defined anywhere in the deposit. It is not stated whether the number (1, 5, 6, 7) is a patient/replicate and whether `C`/`D` are conditions (e.g. control vs disease), particle formulations, or something else; there is also no explanation of why the search report contains 21 samples while only 12 RAW files are deposited (runs 2, 3, 4 and 6C are in the report but absent from the file list).

An SDRF would need the sample-to-condition map and the missing-run explanation; both are absent, and inventing a control/disease contrast would fabricate the study design.

## What would unblock it
A sample sheet defining the `Sple-<n>` and `C`/`D` codes (patient/replicate, condition, particle type or timepoint) and an explanation of the 12-of-21 RAW/report mismatch.
