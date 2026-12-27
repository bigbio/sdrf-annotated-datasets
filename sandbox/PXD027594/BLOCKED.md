# PXD027594: not yet accepted (drug analysis failed its second review)

## Status per file
- `PXD027594-cd38i` (18 rows): passed independent review.
- `PXD027594-phospho` (6 rows): passed independent review.
- `PXD027594-drug` (9 rows): failed the second independent review.

The three files together cover all 33 RAW files. The dataset is kept in the sandbox until all three pass.

## Reason
`characteristics[ancestry category]` is `not available` on all drug rows, but Cellosaurus CVCL_0014 (RPMI-8226)
gives the population as African American. Only one repair pass is allowed per dataset, and it was used on the
first review's finding (duplicated DMSO biological replicate number).

## What would unblock it
1. In the drug file set the ancestry to `African American`, add an evidence claim, and drop ancestry from the
   limitation. Then run a new independent review.
2. Check the same column in `-cd38i` and `-phospho` (also `not available`, including the RPMI-8226 rows),
   which their reviews did not raise.

## Smaller points on the drug file
- One evidence claim gives Cellosaurus as saying "B cell"; it says "Plasma cell".
- Supplementary Table 4 compares all three drugs with the DMSO ATRA runs, so the limitation saying the
  panobinostat comparator is unstated is wrong.
- The paper gives both "biological triplicate" and n = 2; this is not recorded.
