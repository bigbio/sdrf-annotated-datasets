# PXD016961: held in sandbox (evidence manifest not passed by review)

## Reason
Both SDRF files passed independent review and cover all 48 raw files. The evidence manifests were then rewritten so
that the reconstructed TMT channel maps are documented from public files only. The second independent review of that
revision reproduced every channel figure, passed the HBL-1 file and failed the stimulation file: its manifest stated
that `pooled` is not a permitted sex value, which is false. That was the last review the repair limit allows.
The sentence has since been corrected; the correction has not been reviewed.

## What would unblock it
One independent review of the current `PXD016961-stimulation.evidence.json`, then move both file sets to
`datasets/PXD016961/`.

## Minor points left open
- No claim covers `characteristics[sex]`; trigger rows give age `pooled` but sex `not available`.
- Manifest claims and limitations call the MS3 scans "HCD"; no cited public source says so (the mzXML filter lines
  read `@CID`). The SDRF column `comment[dissociation method]` gives CID.
- The HBL-1 manifest names input files `<fraction>_human_MS3`; they end in `_human_TMT_MS3` (the source URLs are right).
- The HBL-1 file lacks `characteristics[sampling time]` (24 h), and `sdrf-tools structure` rejects `not applicable`
  in its four cell line columns.
