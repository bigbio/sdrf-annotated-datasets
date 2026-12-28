# PXD064937: not yet accepted (second review failed)

## Reason
The second independent review found one important omission: `comment[collision energy]` is absent from all
102 rows, although the PRIDE sample processing protocol and the supplemental methods both state
"20.00 eV at 0.6 1/k0 and 59 eV at 1.60 1/k0". The evidence manifest's limitations wrongly say it is not stated.
Only one repair pass is allowed per dataset, and it was used on the first review's findings (scan window limits).

## What would unblock it
Add `comment[collision energy]` for all rows in the template's format (or drop the column and record why the ramp
is not encoded), correct the manifest limitation, then run a new independent review.

## Other points from review
- The authors call the three replicates technical (separate plates); they are annotated as separate samples.
- The treatment and donor file codes are inferred, and were re-checked against VWF peptide intensities.
- Manifest wording "secretome (SECR)" differs from the SDRF value "secretome (48 h culture supernatant)".
