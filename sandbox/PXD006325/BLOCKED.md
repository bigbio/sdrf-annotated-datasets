# PXD006325: held in sandbox

## Reason
No source states how the deposited runs relate to samples. The SDRF here merges paired runs
(none/R2, R1/R2, 01/02) under one source name as technical replicates 1 and 2, based on run-name
suffixes only. Peptide overlap does not tell reinjections from separate preparations, and the raw
headers carry no vial or sample information. Fraction identifiers 1-12 for two sets also come from
file names (peptide overlap between neighbouring numbers supports their order).

## What would unblock it
A per-file sample sheet from the submitter or authors: which runs are repeat injections, which are
separate preparations or cultures, and the fraction of each file in the two 12-fraction sets.

## State of the files
The SDRF passed an independent agent review and the validation checks as a draft of that reading.
Treat the source name, technical replicate and fraction columns as unconfirmed.
