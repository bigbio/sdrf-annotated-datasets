# PXD015849 - BLOCKED (independent review not passed)

44 kinome runs (multiplexed inhibitor beads) of ovarian tumors: 31 runs of 30 patient tumors and 13 patient-derived xenografts, each mixed with a heavy super-SILAC reference of five cell lines. The draft validates with `parse_sdrf`.

## Why blocked
- Two independent reviews failed. The remaining important point is the name of the heavy reference, which is one standard used in all 44 runs.
- The second review asks for one source name for all 44 heavy rows. The sdrf-skills validation guide asks for one source name per run, because all channels of a run must share one technical replicate number. This draft has one reference name per tumor.
- The other findings are corrected, but the draft has not been reviewed again.

## What would unblock it
- A decision on how a reference channel shared by many runs is named, then a new independent review.
