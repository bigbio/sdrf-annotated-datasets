# PXD047854

Reason: 61 of 1763 runs (timsTOF HT, neat plasma, 100 SPD) have no permitted source for their content or loading mass.

Unblock: a maintainer accepts the submitter-deposited SDRF as the statement for these runs, or the authors supply the HyStar sample table of that series.

## Details

- 1702 runs are stated by each run's own SampleInfo.xml: 750 pooled-plasma samples with loading mass (100-2100 ng) and 952 blanks.
- The other 61 have SampleType=Sample and an empty Description. The file names name only the series, and the DIA-NN report has no condition column. 24 sit at plate positions S3 and 37 at S1; calling them samples and blanks would rest on the pattern of the other series. They are listed in evidence/unstated_runs.txt.
- The deposit holds ht_evaluation_loading_curve_sdrf.tsv, which assigns all 61 (masses, and _Blank labels). For the 1702 established runs, its masses and blank labels agree with the instrument records. It was not used as evidence, following the annotation rule that a deposited SDRF is never consulted.
- PXD047854.sdrf.tsv is a validated partial draft (1702 rows). It must not be contributed as it is.
