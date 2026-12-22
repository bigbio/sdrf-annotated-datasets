# PXD009704 — sandbox draft (NordicSDRF israel-smallest-20)

**Status:** draft in `sandbox/`; not promoted to `datasets/`.

## Open point

Review failed: search modifications omitted from MaxQuant output mapping

## Campaign notes

# PXD009704 draft

Eight RAW files are mapped to two conditions and four gel fractions per condition using the deposited MaxQuant `evidence.txt` `Raw File`, `Fraction`, and `Experiment` fields. The source protocol says two independent experiments were processed, but the archive does not link them to separate RAW files.

The draft passes cached template validation with warnings for free-text treatment and strain labels. Independent review failed in two rounds. The first review identified an omitted whole-body organism part, which was corrected. The second review identified omitted fixed carbamidomethylation and variable oxidation and protein N-terminal acetylation search modifications in the deposited MaxQuant output. Both hash-bound reports are retained. The draft is **sandbox only; it has no review-gate approval**. The second report also asks whether the two source experiments were pooled before the gel lanes; the deposited protocol does not resolve that mapping.
