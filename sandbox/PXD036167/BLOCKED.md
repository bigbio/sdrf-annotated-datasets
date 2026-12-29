# PXD036167: BLOCKED

Reason: no-channel-map. No public source assigns the TMT channels of either batch (G1, G2) to a CyA/CXCL12 treatment, O2 level or replicate.

Unblock: Submitter provides, for G1 and G2, the O2 level and, per channel (126, 127N, 127C, 128N, 128C, 130N, 130C, 131), the CyA and CXCL12 treatment and biological replicate, and says what samples 781 and 782 are.

## What is established
- Human RAMOS cells (ATCC CRL-1596); CyA 0 or 1 ug/mL, 19% or 1% O2, 24 h; TiO2 phosphopeptide enrichment; Orbitrap Fusion Lumos, SPS-MS3.
- 48 raw files: 2 batches (G1, G2) x 8 fractions x 3 injections. None is placed in an SDRF, because of the missing channel map.
- The study files quantify TMT 8-plex without 129 (the paper says 10-plex reagents).
- The study files number the channels but give no key to the numbers:

| channel | 126 | 127N | 127C | 128N | 128C | 130N | 130C | 131 |
|---|---|---|---|---|---|---|---|---|
| G1 | 1 | 3 | 2 | 781 | 4 | 6 | 5 | 782 |
| G2 | 9 | 11 | 10 | 781 | 12 | 14 | 13 | 782 |

- The paper says the O2 levels were run as separate batches and analyzed separately, but not which of G1/G2 is which.

## Public sources checked
- PRIDE record and full file list: https://www.ebi.ac.uk/pride/archive/projects/PXD036167
- Both .pdStudy files in the deposit
- Full text, PMC9410508 (doi:10.3390/life12081284)
- Supplement (figures, network graphml, importance score CSV) via BioStudies S-EPMC9410508; the Europe PMC supplementaryFiles route returned an error page

Not read: pdResult, pdResultView, msf and msfView files. A listing of the analysis group's GitHub repositories was refused (403) and not retried by another route.
