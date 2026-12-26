# PXD008187: held (one open review finding)

## Reason
The draft did not pass independent agent review after one repair pass.

Open finding: `comment[fragment mass tolerance]` on the `SPERM_24.zip` row is `not applicable`.
`SPERM_24.dat` is a peptide mass fingerprint search only, but the archive also holds 13 LIFT MS/MS
spectra and `SPERM_24/673.mht`, a Mascot protein view with per-peptide ion scores, and Table 1
reports peptides with ion score above 30 for spot 24. The MS/MS search result states no tolerance.

## What would unblock it
- Set the value to `0.7 Da` (PRIDE data processing protocol, consistent with the 59 deposited MS/MS
  searches), or to `not available` with a recorded uncertainty.
- Record in the evidence manifest that the MS/MS result for spot 24 survives only as `673.mht`, and
  extend the recorded 0.5 Da (article) conflict to this row.
- Add a provenance `revise` entry and get a new independent review, then promote to `datasets/`.

## Checked in review
All 60 data files match the deposited archives; file numbers agree with the spot numbers in the
article's Tables 1 and 2 (spot 42 has no file); the two 12-male pooled sources are supported by
supplements S2 and S3; the settings of the other 59 searches match the SDRF.
