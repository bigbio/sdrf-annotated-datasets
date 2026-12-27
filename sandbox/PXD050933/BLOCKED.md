# PXD050933: not yet accepted (SWATH analysis failed its second review)

## Status per file
- `PXD050933-library` (16 rows): passed independent review.
- `PXD050933-swath` (48 rows): failed the second independent review. No SDRF value was found wrong.

## Reason
`PXD050933-swath.evidence.json` still carries the limitation "The last SWATH window is 26 m/z wide; 25 is
recorded." This is false: the SDRF records 26 on all rows, and the 25 m/z window is the first one. It contradicts
claims c41-c43. The provenance record marks the first review's isolation-width finding as fixed, although this
sentence was not corrected. Only one repair pass is allowed per dataset, and it has been used.

## What would unblock it
Delete or correct that sentence, record the change with a new provenance entry, and run a new independent review
of the SWATH file.

## Smaller open points
- Organism part is `blood`; the repository's curation rule suggests `hemolymphoid system` for K562.
- Claim c31 in both manifests says 14 mgf-derived `_IDA` headers lack an instrument model; there are 16.
- It is uncertain which lysate is biological replicate 1 or 2 across the four enrichment methods.
- `FeNTA_S1_Swath1.mzML` appears truncated.
