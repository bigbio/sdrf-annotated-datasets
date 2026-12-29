# PXD019007 - BLOCKED (no-channel-map)

Reason: No public source states the iTRAQ 8-plex channel map; the pressure of channels 114 and 116 (both 85 C) cannot be established even by reconstruction from the deposited data.
Unblock: Submitters give temperature, pressure and culture replicate of each channel 113-121 (at least 114 and 116, and confirm the six reconstructed ones).

## Public sources checked
- PRIDE record and full file list (PXD019007)
- Paper PMC7511516 (PMID 33013758), full text
- Supplement Data_Sheet_1.ZIP (Data S1-S4 workbooks, supplemental text PDF); no channel or tag information
- Deposited Mascot result file (.dat) and one .wiff file (acquisition method name only)

## Reconstruction (partial SDRF: PXD019007.sdrf.tsv, 160 rows)
Protein ratios recomputed from reporter ions in the .dat (peptide score >= 20, unique peptides, median centred) against the authors' columns:

| Authors' comparison | Best channel pair | r |
|---|---|---|
| HP (85 C, 40 vs 10 MPa) | 115/113 | 0.946 |
| HT@10MPa (95 vs 85 C) | 117/113 | 0.984 |
| HP@95 (40 vs 10 MPa) | 119/117 | 0.952 |
| HT@40MPa (95 vs 85 C) | 119/115 | 0.963 |

So 113 = 85 C/10 MPa, 115 = 85 C/40 MPa, 117 = 95 C/10 MPa, 119 = 95 C/40 MPa.
118 (0.21) and 121 (0.79) on the 117-to-119 pressure axis: 118 = 95 C/10 MPa, 121 = 95 C/40 MPa (weaker, inferred).
114 (0.45) and 116 (0.46) on the 113-to-115 axis: 85 C by protein profile, pressure undetermined.
The pattern of the other pairs suggests 114 = 10 MPa and 116 = 40 MPa, but this is a guess and was not written.

The paper says each condition was cultured in quadruplicate but not how the cultures map to the two channels per condition, so replicate numbers in the partial SDRF are assumptions. The partial SDRF does not pass validation: biological replicate of channels 114 and 116 is 'not available'.
