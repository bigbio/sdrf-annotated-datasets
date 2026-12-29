# PXD020629 - BLOCKED

**Project:** Distinct features of plasma extracellular vesicles in amyotrophic lateral sclerosis patients
**Publication:** doi:10.1186/s13024-021-00470-3 (PMID 34376243)
**Reason:** no SDRF column says the samples are plasma extracellular vesicles (for example `characteristics[sample material]`), so the file reads as a plasma proteome. The SDRF in this folder is a draft and must not be used until this is fixed.

## What was checked

- 23 rows: method-comparison runs on one pool of plasma from six healthy subjects; passes the specification check
- No ALS patient or mouse runs are deposited, so there is no disease comparison
- Fraction order A-D = 1-4 is inferred; fraction A of ultracentrifugation replicate 3 is missing from the deposit

## What would unblock it

State the sample material in the SDRF and run a new review.
