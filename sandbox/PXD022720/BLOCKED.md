# PXD022720: BLOCKED

## Reason
The ProteaseMAX concentration of the four 37 C runs cannot be established:
MB_IARPA_Method_PM_37C_3HR_1, PM_37C_3HR_3, PM_37C_16HR_1, PM_37C_16HR_3 (.mzML).

- Supplementary Fig. S2 reports duplicate 0.1% and duplicate 0.25% ProteaseMAX digests at 37 C, for 3 h and 16 h.
- The raw file names (ProteaseMAX_37C_<time>_4UG_1, _2, _3) carry no concentration, and no source read maps them.
- PM_37C_3HR_3 and PM_37C_16HR_3 mzML come from raw _2, while the same-stem mgf, msf and mzid come from raw _3; the _2 acquisitions have no deposited search.

comment[technical replicate] is also left out (batch-two digests versus reinjections is unknown, and the validator accepts only omitting the whole column), so `sdrf-tools structure` reports duplicate row coordinates.

## What would unblock it
A sample sheet or a statement from the submitters giving the surfactant concentration of each ProteaseMAX 37 C raw file (and ideally the replicate or injection meaning of _1, _2, _3).

## Partial files kept
PXD022720.sdrf.tsv (32 rows; concentration is "not available" on the four runs), evidence manifest, provenance record, validation log. Not for contribution as it stands.
