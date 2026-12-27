# PXD039991: blocked (failed second review)

The SDRF covers all 31 deposited runs (31 rows, 47 columns) but did not pass review. It was repaired once
after the first review; the second review found two further problems, so it is not for submission as is.

## Open findings (important)

1. `2020-09-12-...-Col-0_crosslink_IP_rep2.raw` (source `Col0_xlink_2`): the "crosslinking IP" condition rests
   on the file name. The run content looks like a native IP and is not the run behind the published
   crosslinking replicate 2 control (correlation 0.44 with its search column, against 0.75-0.82 for other runs).
2. `2020-03-19-...-Col-0_IP_rep1.raw` (source `Col0_native_2`): the run is nearly empty (about 190 matches; the
   published control has 14,819 MS/MS counts), so it is not that control, and "native IP" is unsupported.

## Also found

- The deposit's file names are unreliable. In the 2019 series the file named `IP-MOM1-FLAG` is the untagged
  control and the file named `IP-Col0` is another tagged IP (PHD2/CPL2 enriched). The SDRF reflects this.
- One `PHD1-FLAG` file is an aborted first injection.
- Several published runs do not appear to be deposited.

## What would unblock it

- For both runs above: setting the condition (column and factor value) to `not available`, renaming the
  source, recording the conflict, and a new independent review; or
- the submitters confirming which sample each deposited file holds and depositing the missing runs.
