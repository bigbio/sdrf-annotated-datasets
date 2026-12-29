# PXD014159: not ready for datasets/

Failed review twice: six 10%ST runs are annotated as a 10% ACN fraction but the raw files show an unfractionated aliquot.

## Latest review of PXD014159 (FAIL)
Both label and modification blockers of the first review are fixed and verified. New important finding: the six '10%ST' runs (12 rows) are not a 10 percent ACN fraction but an unfractionated 10 percent-by-volume aliquot of the TAILS sample purified on one StageTip, so fraction identifiers and fractionation method are wrong.

- **important** (comment[fraction identifier] and comment[fractionation method], the 12 rows of the six '10%ST' runs (170119 and 170123), and fraction identifiers of all other rows; manifest claims c17 and c19): The '10%ST' runs are annotated as reversed-phase fraction 1 of an ACN series 10-15-20-25-30-50. They are not an ACN step: they are 10 percent of the TAILS sample volume purified on one StageTip, without SepPak fractionation. Correct the 12 rows to unfractionated (no reversed-phase fractionation method), number the SepPak ACN steps without a 10 percent step, keep the unfractionated and fraction rows unambiguous, and rewrite c17/c19 (the article lists neither a 10 percent step nor any such series including it).

