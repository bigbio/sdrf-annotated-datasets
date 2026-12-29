# PXD053241: blocked (failed-review)

In-house runs of a software paper on chimeric spectra (PMC12074992), 61 raw files in three SDRFs: `hela` (15 files),
`mouse` (42) and `ffpe` (3). All three validate. One PRM run is left out, because its header names an HCC827 digest and the
Methods HeLa.

Known: files, samples, replicates (from the autosampler positions) and acquisition settings held up in the last review.
`ffpe` passed its review.

Missing: a passed review of `hela` and `mouse`. Both failed three rounds. The last important point, search settings that
the deposit does state, was corrected afterwards from the Sequest HT result files, but nobody has reviewed that version.
Open in `hela`: whether the run named "Pierce" is the commercial HeLa S3 digest.

**To unblock:** one more independent review of `hela` and `mouse`, and a decision on the Pierce run. `ffpe` can be promoted
alone.
