# PXD067332 / IPX0013014000 - BLOCKED

**Project:** Astral-based DIA proteomics explored the cold response mechanism in the liver of juvenile greenfin horse-faced filefish (*Thamnaconus septentrionalis*) (Comp Biochem Physiol Part D 2026, DOI 10.1016/j.cbd.2025.101710).
**Subproject IPX0013014001:** liver, Orbitrap Astral, DIA, 4 groups x 3 runs.

## What the deposit contains
- Twelve RAW files `Astral-1_8_FPEP24H002843-1A.raw` ... `-002862-2A.raw`.
- Four DIA-NN report pairs. Their `pg_matrix` sample columns split the runs cleanly into four triplicates:
  - A2: 002843, 002844, 002845
  - B2: 002860, 002861, 002862
  - C2: 002854, 002855, 002856
  - D2: 002847, 002848, 002849
- Project description: hepatic response to 24-h exposure at four temperatures (10, 15, 20 and 25 °C); the abstract names 25 °C as the control.
- `quality.xls` lists only per-group peptide/protein counts.

## Why no SDRF is proposed
The group structure (four groups of three) is clear, but the deposit never states which of A2/B2/C2/D2 is which temperature. Neither the iProX records, the submission XML, the DIA-NN reports nor the file names carry a temperature label, and the article's methods are paywalled (only the abstract is open; the SSRN preprint could not be retrieved).

Assigning 10/15/20/25 °C to A2/B2/C2/D2 would require guessing one of 24 possible bijections. Even the control (25 °C) cannot be identified with confidence, so the factor value of every row would be fabricated.

## What would unblock it
A sample sheet or methods table mapping A2/B2/C2/D2 (or the individual run IDs) to the four temperatures, confirming three biological replicates per temperature and that 25 °C is the control.
