# PXD002053: held in sandbox

## Reason
Both SDRFs passed the second independent review, but `sdrf-tools rules` reports one BLOCKER on
`PXD002053-SEC.sdrf.tsv`:

> (label): Every row says label free, but a source names a labelling reagent. [...] keep label free only if
> the methods show the labelling was not applied to these runs, and say so with the evidence.
> (record: the PRIDE record states TMT labelling)

The evidence that the SEC run was not labelled: its search has no TMT modification; the article
(PMID 26378940) labels only the 10K, 100K and Optiprep lysates; the supplement identification table
for SEC has no TMT ratios; the MS2 scans sampled from the SEC file are CID only.

## What would unblock it
A maintainer accepting this exception. Both SDRFs can then move to `datasets/PXD002053/`.

## Other open points
- No source says whether the two TMT replicates are biological or technical; replicate columns are omitted.
- The manifests cite local copies of the public sources (PRIDE PXD002053, PMID 26378940 / PMC7389820).
- The authors' code repository was not read (access was not available).
- The first review failed (missing dissociation method, SEC run not separated); both were repaired.
