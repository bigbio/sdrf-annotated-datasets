# BLOCKED: IPX0019080000 (PXD082835) — N/P groups and tissue undefined

No SDRF is provided. The six DIA runs are labelled only N1-3 and P1-3, and the deposit never says what N and P are or which tissue was analysed.

## What the deposit contains

- 6 raw files: `N1.raw`, `N2.raw`, `N3.raw`, `P1.raw`, `P2.raw`, `P3.raw` (Q Exactive HF-X per PX XML).
- A DIA report (`20230922_065605_jiameiyu_direc_dia0921_Report.xls`, actually a TSV) whose columns are just the six raw names; no condition/sample metadata.
- Protocol, in full: "Proteins were extracted from mouse tissue, reduced and alkylated, digested with trypsin, and then analyzed by mass spectrometry." Trypsin is stated, but no tissue is named.
- PX XML: Mus musculus, Q Exactive HF-X, no PubMed id; the subproject is titled "Migrasomes as Novel Nonlytic Dissemination Vehicles for a Nonenveloped Arbovirus" but no publication was found for it.

## Why no SDRF

`N` and `P` could mean negative/positive, naive/infected, or normal/patient-derived migrasomes; the record description describes BTV-migrions but never defines the two file tokens. `characteristics[organism part]` cannot be filled either, because the protocol says only "mouse tissue". A factor built from N/P tokens would be uninterpretable, and choosing "control vs infected" would fabricate the design.

## Unblock

A sample sheet defining N and P (condition, treatment/mock, time point), the tissue analysed, and confirmation that N1-3 / P1-3 are biological replicates.
