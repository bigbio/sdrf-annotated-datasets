# PXD069437 - BLOCKED

**Project:** Molecular features of human pathological Tau distinguish tauopathy-associated dementias (primary cohort FLEXITau)
**Publication:** doi:10.1016/j.cell.2025.12.036
**Reason:** the repository curation rules report that label free is contradicted by a labelling reagent in a source; the labels belong to the spiked heavy standard, and the study samples are unlabelled. The draft SDRF in this folder passes the specification check and review, but does not meet the curation rules.

## What was checked

- 261 rows, targeted (SRM) FLEXITau cohort; injection-to-sample map from the deposited Skyline documents
- Two further consistency checks report findings (shared multi-sample wiff files; `normal` controls)
- Cysteine modification differs between Skyline (carbamidomethyl) and Methods (acrylamide)
- One wrongly appended entry in the provenance record was removed by hand, which breaks its append-only rule

## What would unblock it

A maintainer decision on, or a curation-rule exception for, heavy spiked standards in unlabelled samples.
