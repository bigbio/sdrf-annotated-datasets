# PXD023965: BLOCKED

Reason: no-channel-map. The iTRAQ 8-plex channels cannot be assigned to samples; biological replicates and the digestion enzyme are also unestablished.
Unblock: submitter supplies the channel-to-sample table (all eight channels, with replicate numbers); the article methods or search parameters supply enzyme, tolerances and modifications.

Checked:
- PRIDE record and file list (10 raw files, one protein table): https://www.ebi.ac.uk/pride/archive/projects/PXD023965
- Protein table: channels 113-119 and 121, with 113 labelled Control and the rest Sample. The study states three RSV-free and three RSV-infected replicates, which accounts for six of the eight.
- Article (https://doi.org/10.1016/j.jprot.2021.104184): abstract only; full text is closed access. Guessed publisher supplement addresses returned 404.
- Raw headers and method: Q Exactive HF-X (the PRIDE record says LTQ Orbitrap); no sample names.
- PRIDE organism field says pea aphid; the study is on Laodelphax striatellus (NCBITaxon:195883).

PXD023965.sdrf.tsv is a partial draft (80 rows) with channel-neutral source names. It fails validation on biological replicate and cleavage agent, and is not for publication.
