# PXD015208: HELD (failed independent review after one repair)

The draft SDRF did not pass the second independent review, so it is held here.

## Open finding
`comment[technical replicate]` (1-6 and 1-7) numbers the digestion time points. It reads as repeat measurements that were never made. It was added so that rows of the same source have distinct coordinates.

The first review had failed the earlier version for the opposite problem: 13 source names, one per time point, for two preparations (one GST-U1-70K LC1/BAD gel band and one combined nucleoplasm).

## What would unblock it
Either of these, followed by a new independent review:
- remove the technical replicate column, keeping the two source names (`parse_sdrf validate-sdrf` passed this on a test copy; `sdrf-tools structure` reports `duplicate-row-coordinate` and `sdrf-tools build` refuses the repeated rows), or
- a maintainer decision that each separately digested aliquot gets its own source name.

## Other limitations
The journal article and preprint full text were not read, and no raw file headers were read. Carbamidomethyl follows the deposited search, although no alkylation is described for the in-gel digest.

PRIDE record: https://www.ebi.ac.uk/pride/archive/projects/PXD015208
