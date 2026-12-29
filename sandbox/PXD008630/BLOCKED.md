# PXD008630: not annotated

Reason: no public source assigns the 13 fraction sets to the harvest time points (3, 7, 12, 24, 48 h after the SILAC medium switch), donors or replicates.

Sets of nine fractions each: P78191, P78199, P78201, P78203, P78205 (runs named 0305/0306) and P87450, P87452, P87454, P87456, P87464, P87466, P87468, P87470 (runs named 0519 to 0523).

Unblock: the submitters give time point and donor (or replicate) for each of the 13 set ids.

Checked:

- PRIDE record and file list: 117 raw.gz files and 117 Mascot .dat files, no design file.
- Paper (PMC5871718) Methods, figure legends and Data Availability: no set ids, no T-cell sample table.
- All supplementary tables and both supplementary PDFs: result tables, a literature client list and statistics; no T-cell time course and no set ids.
- Parameter headers of all .dat files: run name and search settings, no time or donor.
- Raw header of one file per set: only vial positions, no sample name or comment.

The sibling record PXD008629 (Jurkat half-lives) is in the sandbox for the same reason. Search and acquisition settings are in `limitations` of `PXD008630.evidence.json`.
