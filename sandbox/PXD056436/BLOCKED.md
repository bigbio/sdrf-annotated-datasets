# PXD056436 - held after independent review

PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD056436
Publication: doi:10.3390/proteomes12040035, PMID 39728916, PMC11679481

Two draft SDRFs are here (`PXD056436-dda`, `PXD056436-dia`; 19 and 6 rows, all 25 raw files). They pass `parse_sdrf validate-sdrf`
but failed a second independent agent review, after one repair pass.

## Open findings (both files)

1. The paper reports n=3 unfractionated samples; the SDRF encodes one, based on the shared vial position in the file names.
   The evidence manifest marks this conflict `resolved`; it should be `unresolved`.
2. `characteristics[biological replicate]` 1-4 has no source, and 4 presents the unfractionated digest as a fourth replicate.

## Also noted

- DDA: chromatography duration is `not available` on 18 runs although the paper gives 160 min for all fractions; the ion-mobility windows are not encoded; no FragPipe parameter file is noted in the limitations.
- DIA: the MS1 scan range is missing.
- Headers of the 18 DDA fraction runs and the paper's supplement were not read.

## What would unblock it

- Authors (or the supplement) stating how many unfractionated samples were run and whether sets B, C, D are independent cultures.
- Otherwise: drop the replicate column if the templates allow it, record the conflict as unresolved, and review again.
