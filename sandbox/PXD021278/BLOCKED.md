# PXD021278 blocked

Reason: no-sample-map. No source read says which biological sample or matrix 28 of the 72 raw files contain: the 25 `S3_*` files (spiked-peptide concentration series) and the 3 `AH8_*` files. Cell line, and therefore organism part, cannot be filled for them.

Unblock: the submitters state what `S3` and `AH8` denote (producing cell line, expression system and culture medium), or provide a run-to-sample table; alternatively a curator with lawful access to the published article or its supporting information (doi:10.1002/bit.27786) finds these names there.

## Established

- Study: HIV-1 Gag::eGFP VLP Gag stoichiometry by PRM; Q Exactive HF, Easy-nLC 1000, trypsin, FASP; heavy peptides ETINEEAAEWDR, FAVNPGLLETTSEGCR, TLNAWVK; calibration points 0, 10, 100, 250, 500, 1000, 2000, 5000 fmol.
- Platforms (thesis chapter 4): HEK293SF-3F6 transient expression in FreeStyle 293, F17 or HyCell medium; stable HEK293 lines (random integration and RMCE); Sf9 and High Five (baculovirus, ExpiSf CD medium). Two standard curves: one for FreeStyle 293 particles and one for ExpiSf particles.
- File tokens that match the text: `Sf9` standard curve (`Sf9-*`, `Sf9-*-rep2`, `Sf9_*`, `Sf9_*_rep`), `SF9`, `Hi5`/`HI5`, `HEK`, `F17`, `HyCell`, `SGE` (stable expression; random versus RMCE is not stated).
- Raw file headers (first 256 KiB of each file): two acquisition methods, `PRM_VLP@1hGrad` and `Full_PRM_390_1500mz_10-35B_Vyper`. No sample description is filled in. The thesis says two analytical columns were used.

## Not established

- `S3`: not found as a sample name in the thesis text searched. The series has the same concentration points as the reported curves and is not labelled Sf9, so it may be the HEK293 curve. That is an elimination and replicate-count inference, so it was not used.
- `AH8`: not found in the thesis text searched.

## Sources tried

- PRIDE project record and file list (no design table, search output or parameter file is deposited).
- Europe PMC: abstract only. Unpaywall: closed access. Publisher page: HTTP 403, not retried.
- figshare search: no record. Dipòsit Digital de Documents UAB: the first author's PhD thesis, read (https://ddd.uab.cat/pub/tesis/2021/hdl_10803_674392/jlg1de1.pdf).

No SDRF was written.
