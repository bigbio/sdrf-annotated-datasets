# PXD006626: held in sandbox after a failed second review

## Reason
The second independent review failed both SDRFs on one finding: the five LC gradient programs are
recorded only in `comment[elution conditions]`, while the annotation request asks for differing
gradients to be expressed as a factor value. (The first review rejected a `factor value[lc gradient]`
column that had no matching column; the repair removed it.) Only one repair pass is allowed.

## What would unblock it
Add `factor value[elution conditions]` to both files, copying `comment[elution conditions]` row by row,
update the manifest claim and limitations, and have the result reviewed again. A maintainer may also
decide that a gradient factor is not wanted here.

## Other open points
- The split into a main file and a `pepSEC12` repeat file only avoids inventing technical replicate
  numbers; neither file alone holds the study. A maintainer should confirm it.
- `comment[dissociation method]` uses PRIDE:0000590 for HCD; MS:1000422 is preferred.
- The raw headers keep acquisition names without the `_2` suffix and show two acquisition series;
  the manifest does not record this.
