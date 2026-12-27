# PXD064165: sandbox (second independent review failed)

## Reason
The biological replicate numbers 1-4 are not established well enough.

- The Methods say "replicates" with cell numbers per replicate and do not say "biological".
- The authors' `MS_analysis/Fig3.R` calls the replicate field `techr`.
- The Supplementary Figure 3 legend says "four technical replicates per RNA target". It refers to the subcellular experiment, so it may not cover exactly the deposited files.
- The evidence manifest records none of this as an unresolved conflict and lists the supplement as not read.

A first review failed on the strain value; that and its six minor findings were repaired. The second review raised the finding above, and no further repair was made.

## Also raised by the second review (minor, open)
- `characteristics[enrichment process]` uses the root term `sample enrichment`; `streptavidin affinity purification` is more specific.
- One manifest claim gives the label as `NT=label free sample;AC=MS:1002038`, while the SDRF cell is `label free sample`.
- That the 3 min runs are the subcellular 45S runs is not confirmed by Supplementary Tables S3 and S4.
- Reduction reagent is `not available` for the 12 runs of 20240609, although all samples were lysed in 50 mM DTT.

## What would unblock it
Read the article supplement (PMC open-access data bucket, `PMC12926915.1/gkag086_supplemental_files.zip`), or ask the authors whether the four replicates are independent cultures. Then record the conflict (evidence claims c21 and c33) or correct the replicate columns, and run a new independent review.

## Files
The SDRF, evidence manifest and provenance record are partial work and have not passed review.
