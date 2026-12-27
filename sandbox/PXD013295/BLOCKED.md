# BLOCKED: PXD013295

The annotation failed independent review twice. The files here are not approved. The DDA file passed the second review; the SWATH file did not.

## Open finding (PXD013295.sdrf.tsv)
- The 14 CD-HFD rows without HCC (mice 024, 025, 027-031) have `disease` = `normal`, but the paper (PMC6502816) says they developed steatosis and NASH. Use metabolic dysfunction-associated steatohepatitis (MONDO:0007027) in `characteristics[disease]` and the factor value.

## Also noted
- Age `12M` is probably the diet duration (mice sacrificed at 13 months).
- DEN exposure appears only in the sample group label.
- The `.wiff` files have no deposited `.wiff.scan` companions.
