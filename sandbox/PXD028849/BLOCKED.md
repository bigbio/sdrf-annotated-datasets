# PXD028849: blocked

Reason: failed-review. Acetyl position is PP=Protein N-term in the SDRF, while the deposited peptide files searched any peptide N-terminus (second independent review, one repair pass already used).
Unblock: A curator sets `NT=Acetyl;AC=UNIMOD:1;PP=Any N-term;MT=Variable` in all 18 rows, records the conflict with the paper's wording in the evidence manifest, and passes a new independent review.

The review checked the peptide csv files of all 18 runs: `Acetyl N-TERM` occurs mostly on peptides starting after residue 2.
The draft SDRF, evidence manifest and provenance record are kept here unchanged apart from the manifest's artifact path and blockers.
Three minor findings (collision energy ramp, dissociation method term, raw header sample description) are listed in the provenance record.
