# PXD012133: held (combined-channel encoding not supported by the specification)

## Reason

The study uses cPILOT: each sample is identified by a TMT 6-plex channel together with a dimethyl state. The
SDRFs give two `comment[label]` columns per row, but the specification treats that column as single-valued and
defines no cPILOT convention.

Across the three files (2,964 rows, 247 raw files), the key (`comment[data file]`, first `comment[label]`) has
only 1,482 distinct values, and each maps to two different biological samples. A reader that takes one label
would therefore mix samples, for example brain and heart, even though validation passes with warnings only.
With both labels the 2,964 keys are unique.

## What would unblock it

- An agreed convention for combined channels, supported by downstream readers, and
- a round-trip test showing that all 12 sample identities per run are preserved.

Then move the SDRFs, evidence manifests and provenance records to `datasets/PXD012133/`.

## Status of the annotation

An independent agent review passed all three files after one repair pass, with this label encoding recorded as
a limitation. The channel-to-sample map itself was checked against Supplemental Table S1. No human has checked
the annotation.
