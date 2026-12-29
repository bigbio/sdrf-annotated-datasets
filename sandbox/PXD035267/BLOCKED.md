# PXD035267: blocked (no vendor raw files)

## Reason
The deposit holds no vendor raw files, only MGF peak lists and ProteinPilot mzIdentML. All 8 `comment[data file]`
values are peak lists. The independent review judged this a blocker for `datasets/`. Precedent is mixed: some
older `datasets/` entries use MGF files, while several `sandbox/` entries are blocked for this reason.

## What would unblock it
The submitters depositing the 4800 Plus raw data, or a maintainer accepting peak lists for this dataset.

## Other open review findings (not repaired)
- Important: five rows each merge 2 or 4 separately acquired inputs (South Africa 8002 2014 and repeat files,
  YV 3278, YV 5910, SA 4757). The evidence manifest calls them "run-level" and "unfractionated" and records no
  limitation about the merge. Fix the manifest wording and state how many inputs each file merges.
- Minor: supplements other than MOESM5 are not listed in the manifest (MOESM9 independently confirms the
  disk-to-file mapping).
- Minor: search-tolerance conflicts are marked resolved although the deposited search output records 0.2 and 0.4 Da.
- Minor: the 4800 versus 4800 Plus disagreement has no conflict entry.
- Minor: the 1 kV MS/MS mode is not captured in `comment[collision energy]`.

The repair pass and second review were not run, because no repair can remove the blocker.
