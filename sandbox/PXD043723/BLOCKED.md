# PXD043723: BLOCKED (three of five files failed the second independent review)

## Reason
All 24 raw files are annotated, in five files. After one repair pass, `hs6st-dda` and `hs6st-nl` passed the second
independent agent review; `secretome-total-dda`, `secretome-enriched-dda` and `secretome-nl` failed it, so the dataset
is not promoted to `datasets/`.

Open finding (all three secretome files): `factor value[chromatography duration]` declares the observed run length as
the experimental variable. The study does not compare it and it is confounded with preparation, date and instrument.

## What would unblock it
- Remove that factor column and its manifest claim from the three secretome files (keep `comment[chromatography duration]`).
- Minor, from the same review: record the HEK293/HEK293T, instrument, deamidation and digestion-specificity
  disagreements and the MS1 range difference as manifest conflicts; review the HS6ST tolerance limitation wording.
- Record revise entries and have the three files reviewed again.
