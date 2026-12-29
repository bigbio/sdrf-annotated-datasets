# PXD044329

Reason: biological replicate numbers cannot be established; the sources count replicate plates (4, 3 for talazoparib) without saying whether they are biological or technical, and parse_sdrf rejects `not available` in `characteristics[biological replicate]`.
Unblock: the submitter states whether the replicate plates of each compound are biological or technical replicates (and which lysate each plate used).

Checked: Table S1 and the supplementary materials and methods of the paper (PMC11403291), the paper text and the PRIDE record. The paper says affinity enrichment experiments were performed in triplicate; Table S1 averages 4 replicates (3 for talazoparib). Neither states the type.

The draft SDRF (520 rows, 52 raw files, TMT10) is otherwise complete; its only validation error is the `not available` biological replicate.
