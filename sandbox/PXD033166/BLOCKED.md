# PXD033166: gel-fraction mapping unresolved

The 30 deposited RAW files represent raw or roasted peanut extracts and five gel-band codes (H1, H2, H3A, H3B, H6), with three runs for each condition-band combination. The paper confirms that bands were excised from gels, but neither the publication nor the accessible PRIDE record states which of the three runs per band belong to a common extract preparation or replicate.

An initial 30-row draft passed the structural validator but **failed independent review**: it assigned each RAW run a separate `source name` and fraction identifier 1, incorrectly hiding the gel-fraction structure. That draft is retained only in ignored `scratchpad/PXD033166/` for repair if a run-to-extract key becomes available. It is not a reviewed annotation.

Required evidence: an experimental-design or sample key linking each RAW file to its raw/roasted extract replicate and gel band. Sources: [PRIDE PXD033166](https://www.ebi.ac.uk/pride/archive/projects/PXD033166) and [published Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC9778155/).
