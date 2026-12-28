# PXD019516

Reason: failed-review. The DDA file (PXD019516-dda.sdrf.tsv) still fails independent review after the dataset's one repair pass; the SRM file (PXD019516-srm.sdrf.tsv) passed.
Unblock: a curator (1) removes variable Carbamidomethyl from comment[modification parameters] of the DDA file, because the deposited search (InGel_identification.sf3) did not include it (only Oxidation), and corrects the evidence claim; (2) sets the fragment mass tolerance to the 1.0 Da stored in the sf3 (the SDRF says 0.5 Da), or records the conflict; (3) corrects the manifest note saying strict trypsin (the search was non-specific); then gets a new independent review.

Both files and their evidence and provenance records are kept here as drafts.
