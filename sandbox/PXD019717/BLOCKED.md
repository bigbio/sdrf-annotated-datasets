# PXD019717: failed the independent review

Two review rounds failed on one column, `comment[ms1 scan range]` of the six MALDI FID files. The values follow the
footnotes of supplement Tables S3, S6 and S7, but the deposited data contradict them:

| file | value in the SDRF (m/z) | range of the calibrated trace (m/z, about) |
|---|---|---|
| S3 G7, S3 H6 | 500-4000 | 559-4007 |
| S7a | 500-4000 | 194-4006 |
| S7b | 2000-10000 | 1832-20600 |
| S8a | 500-5500 | 286-6009 |
| S8b | 2000-10000 | 1827-15400 |

The Mascot peak lists also hold peaks below the lower limits (S7a, S7b, S8a, S8b). All other columns passed.

To unblock: set the six cells to `not available` or to the calibrated range, update the claims, and review again.
