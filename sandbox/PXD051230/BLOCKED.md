# PXD051230: BLOCKED

Reason: spec-limitation. `sdrf-tools rules` raises a label blocker on PXD051230-srm and PXD051230-prm: the samples are
label free, but the spiked-in heavy peptide standards carry 13C/15N K and R, listed in comment[modification parameters]
as the targeted-proteomics template guidance asks. The rows cannot be split into channels, and the heavy label is real.

Unblock: a curation rule that accepts heavy-labelled spike-in standards with `label free sample`, or a curator decision
on how to encode them.

Kept partial files: PXD051230-srm (386 rows), PXD051230-prm (17 rows), PXD051230-dda (20 rows; passes all checks).
All 423 deposited run files are covered. One open point: the donor of RLN2_A11_plate1_Maternal-Serum-3 r1 (same vial as
Female-Serum-3 r2) is left not available.
