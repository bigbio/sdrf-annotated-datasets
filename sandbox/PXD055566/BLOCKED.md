# PXD055566: not promoted to `datasets/`

## Reason
After one repair pass, the second independent review failed one of the four SDRF files. The annotation procedure allows
no further pass, so the dataset stays in `sandbox/` as a whole: moving only the passing files would leave 16 deposited
runs unannotated in `datasets/`.

| file | rows | review |
|---|---|---|
| PXD055566-apms.sdrf.tsv | 16 | PASS (round 1, 1 minor) |
| PXD055566-flip-lip.sdrf.tsv | 32 | PASS (round 2) |
| PXD055566-hu-lip.sdrf.tsv | 32 | PASS (round 2) |
| PXD055566-dda-library.sdrf.tsv | 16 | FAIL (round 2, 1 important) |

The four files together cover all 96 deposited raw files once each.

## Open finding
`PXD055566-dda-library`, run `210830_LU1_doerichr_10_29.raw`: the third `comment[cleavage agent details]` cell is
`not available`, which this column does not accept (`sdrf-tools structure`: `reserved-word-not-allowed`;
`parse_sdrf` does not report it). The first review had asked for this value in error.

## What would unblock it
Change that one cell to `not applicable`, update the matching limitation and claim c19 to say that proteinase K use for
the run is unknown (`characteristics[limited proteolysis]` = `not available` already carries this), record a `revise`
provenance entry and get the library file reviewed again.

## Open minor finding
`PXD055566-apms`: the manifest does not list the paper's GitHub repository, and some claims cite search setups that do
not cover these runs.
