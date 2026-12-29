# PXD047544 - BLOCKED

## Reason
No accessible source states that the depositor's experiment names `_N1`, `_N2`, `_N3` are independent biological replicates. The draft SDRF here assigns biological replicates 1-3 from those names. That is an interpretation, not an established fact.

For the reading: each N is a full six-condition set acquired in its own session, and intensities differ more between N than repeat injections would. Against it: N1 and N2 have identical injection volumes in all six conditions, and separate sessions do not rule out repeated measurement of one preparation.

## What would unblock it
The article (doi:10.1139/bcb-2025-0228), its preprint (doi:10.1101/2024.02.05.578897) or the authors stating what N1-N3 are. Neither text could be read. With that confirmed, the files here can be moved to `datasets/PXD047544/`.

## State of the partial files
`PXD047544.sdrf.tsv` (18 rows) passes `parse_sdrf validate-sdrf` with warnings and passed a second independent agent review, which flagged this reading as a judgement call. See the evidence manifest for the other limitations.
