# PXD051616 (PRM part): held draft, do not use

The DDA and DIA SDRFs passed independent review and are not part of this folder. This PRM SDRF failed its second review.

`NT=Acetyl;PP=Protein N-term;MT=Variable` (all 66 rows) misreads the deposited Skyline table: its only +42 peptides are internal ones (GAPDH position 119, BLM position 1109).

Fix: remove the entry, or declare `PP=Any N-term` with the identity of the +42 flagged as uncertain, then review again.
