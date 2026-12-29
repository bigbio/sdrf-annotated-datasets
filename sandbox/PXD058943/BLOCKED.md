# PXD058943: not ready for `datasets/`

**State after one repair pass and a second independent review:**

| File (PXD058943-) | Second review |
| --- | --- |
| `hdx` (72 rows) | pass |
| `peptide-id` (3 rows) | passed the first review |
| `native` (6 rows) | fail |
| `native-msms-6mer`, `-4mer`, `-2mer` (1 row each) | fail |

**Open findings**

1. The three MS/MS runs should not be in separate one-row files. Merge them into `PXD058943-native.sdrf.tsv` (9 rows), keep source name `GGPPS-R235C-apo` on JP18 to JP21, add `comment[isolated precursor]` (`not applicable` on MS rows), fill the factor values and add no technical replicate column. `sdrf-tools structure` will then report `duplicate-row-coordinate`, which the reviewer judged a false positive; `sdrf-tools build` refuses this layout.
2. On the MS/MS rows the `500m/z-20000m/z` range belongs in `comment[ms2 scan range]`, with `comment[ms1 scan range]` `not applicable`; the MS1 rows need `ms2 scan range` `not applicable`.

**What would unblock it:** apply both fixes (or a maintainer decides how to lay out rows that the build tool rejects), then pass a new independent review.

`PXD058943.report.md` has the annotation details and limitations.
