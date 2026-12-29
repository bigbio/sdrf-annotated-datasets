# PXD043604 - BLOCKED (no SDRF built): duplicate deposit of an already annotated dataset

PXD043604 holds the same 13 files as PXD053149 (12 HDBR_N.M.d.rar runs and Search.rar), with identical names and
byte sizes. SHA-256 of the first and last 1 MiB ranges of HDBR_1.1.d.rar, HDBR_4.2.d.rar and Search.rar match
between the two projects. The associated paper (Front Physiol 2024, doi 10.3389/fphys.2024.1375929) cites
PXD053149 as its data accession. datasets/PXD053149/ already exists in the repository, so a second SDRF would
register the same 12 injections as new samples.

Not compared: the full file contents (only sizes and sampled ranges).

Unblocks: a maintainer decision to annotate the duplicate anyway (then: 6 healthy men, plasma, Top12-depleted,
before HDBR and day 21; the HDBR_N.M naming still needs to be confirmed against Search.rar).

Side note for maintainers: the published PXD053149 SDRF lists run_0001.. source names, organism part "Blood"
and no subject/time-point factor in the columns seen, so it may be worth re-curating.
