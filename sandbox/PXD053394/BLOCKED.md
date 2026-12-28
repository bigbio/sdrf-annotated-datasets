# PXD053394 BLOCKED

Reason: validation-error. `sdrf-tools rules` raises a label BLOCKER on PXD053394.sdrf.tsv (label free TurboID-ABI1 vs TurboID runs) because the PRIDE record states dimethyl labelling. The dimethyl labelling belongs to the other analysis of the deposit (PXD053394-phospho.sdrf.tsv), but the rule still fails.

Unblock: A maintainer accepts that the labelling was not applied to these runs (supplement Table S1 gives label-free intensities for all six) or the curation rule is made able to express a deposit with one labelled and one label-free analysis; then both files need independent review.

Details
- Neither file has been independently reviewed yet.
- Light = with ABI1 rests on the Table S2 header and ratios; one Methods sentence implies the reverse. A reviewer must check this.
- `sdrf-tools build` rejects dimethyl channel names: comment[label] of the phospho file was mapped from placeholder channels by script.
- `parse_sdrf convert-openms` fails for both files (no precursor tolerance; DIMETHYL0 not recognised).
- Proximity tolerances are not available; replicate status is unstated.
