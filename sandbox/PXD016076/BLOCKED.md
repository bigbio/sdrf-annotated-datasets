# PXD016076: sex estimation from archaeological tooth enamel

**Blocked: `failed-review`**

The SDRF is complete (66 runs: 62 enamel samples of 55 burials, 4 blanks) and passes `parse_sdrf validate-sdrf` with `ms-proteomics` and `human`. Three independent reviews did not pass. The findings of the first two are repaired. The last one named no wrong value, but one important gap in the evidence manifest: Table S6 of the supplement contradicts the age class of two burials.

| burial | Tables S1, S2 (and S3) | Table S6 | SDRF |
|---|---|---|---|
| ST-15 | infant (0-3 years) | child | 0Y-3Y |
| ST-38 | child (4-10 years) | infant | 4Y-10Y |

The conflict is now in the manifest, but nobody has reviewed that version.

Minor findings left open: replicate numbers restart per sex but not per site; the fetus of burial ST-62 has no `characteristics[developmental stage]`.

**To unblock:** one more independent review, or a curator's check of the age conflicts (ST-15, ST-38, RTKT-5) and the sex conflicts (ST-5A, RTKT-23: male by AMELY peptides, female by one DNA estimate).
