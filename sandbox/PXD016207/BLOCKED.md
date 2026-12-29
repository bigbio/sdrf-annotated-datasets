# PXD016207: BLOCKED (failed second independent review of one of three files)

## Reason
All 28 raw files are annotated, in three files. `PXD016207-proteome` and `PXD016207-spikein` passed independent
agent review. `PXD016207-synthetic` failed the second review after its one repair pass, so the dataset is not
promoted to `datasets/`.

Open finding: `comment[dissociation method]` is `NT=HCD;AC=PRIDE:0000590`; the specification asks for the PSI-MS
term (MS:1000422). HCD itself and 27 NCE are correct.

## What would unblock it
- In `PXD016207-synthetic.sdrf.tsv` use the PSI-MS dissociation term (MS:1000422) and update the evidence claim.
- `PXD016207-proteome` and `PXD016207-spikein` use the same PRIDE:0000590 value; their reviews did not flag it, so
  change it there too.
- Also from the review (minor): drop `factor value[acquisition setting]` from the synthetic file (no source gives it
  as a study variable); list the supplement files as sources in its manifest.
- Then record revise entries and review all three files again.
