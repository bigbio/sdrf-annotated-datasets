# PXD065583 blocked: the deposited raw archive is truncated

HepG2 cells transfected with tool antisense oligonucleotides, diaPASEF on a timsTOF fleX
(https://doi.org/10.1093/narmme/ugag016, PMC13034028). Checked 2026-12-27.

## Blocker

The only raw file of the deposit is `RawFiles.zip` (2,949,739,907 bytes, the size PRIDE also lists):
https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/03/PXD065583/RawFiles.zip

- The archive has no zip central directory: the last 200,000 bytes hold no `PK` record signature.
- Reading the local file headers in order (HTTP range requests) gives one complete run,
  `PE211_2023_ASOs_OTS_Pilot_569713_08h_10nM_1_S1-B2_1_8207.d`, and part of a second,
  `PE211_2023_ASOs_OTS_Pilot_569713_08h_10nM_2_S1-C2_1_8315.d`, whose `analysis.tdf_bin`
  starts at byte 1,679,304,461 and declares 1,488,472,904 compressed bytes, past the end of the file.
- The deposited protein matrix `PE211_2023_ASO_OTS_Pilot.pg_matrix.tsv` has 300 run columns.

So 299 of the 300 runs the study quantifies are missing or incomplete. An SDRF with 300 rows would
name data files that are not in the deposit, and one with a single row would not describe the study.

## What is already known (for a later annotation)

The run names in the pg_matrix header follow `<ASO or mock or control>_<time>_<dose>_<replicate>_<plate-well>_1_<id>.d`:
ASOs 569713, 569720, LNA32, LNA43 and SPC5001 at 10 and 50 nM, 4 replicates per condition; mock and
control at 0 nM, 5 replicates per condition; time points 8, 24, 32, 48, 56 and 72 h.

## What would unblock it

The submitter (or PRIDE) re-uploading a complete `RawFiles.zip`, or the individual `.d` folders.
