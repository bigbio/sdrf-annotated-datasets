# PXD068313 - BLOCKED (failed second review)

## Reason
1. The 144 deuterated rows give the acquisition method as HDMSE, but raw headers show these runs are MS1-only HDMS. The column is required, "not applicable" and "not available" do not validate, and no PRIDE acquisition term covers MS1-only HDMS. The mismatch is recorded as an unresolved conflict in the evidence manifest.
2. The deposit is largely not downloadable (checked 2026-12-27): 8 of 12 sample ZIPs return 404 and three are served at about half their listed size, so 146 of 180 runs cannot be retrieved. Whether the Sample9 ZIP also holds the non-"_RE" runs seen in the search output cannot be checked.

## What would unblock it
A maintainer accepting the HDMSE value as a documented exception, or a new PRIDE term for MS1-only HDMS. The missing and truncated ZIPs should be reported to PRIDE, and the Sample9 archive checked once restored.

## State of the partial files
`PXD068313.sdrf.tsv` (180 rows) passes `parse_sdrf validate-sdrf` with warnings. The second agent review failed it on point 1 only; the run-to-mixture mapping was accepted. Public evidence: https://www.ebi.ac.uk/pride/archive/projects/PXD068313 and https://doi.org/10.1038/s41467-025-65205-0
