# Blocked: IPX0003276000 (PXD027380)

TMT (6-plex or 10-plex) proteome of pooled hippocampal/entorhinal groups from 8 donors
(4 cognitively normal, 1 pre-AD, 3 AD). The record defines ten pooled groups
(`CA1_Nor` … `EC_AD`) and the three subprojects hold 12 runs each
(`MS171452_ADplex_1..12`, `MS170845_CA_1..12`, `MS170845_DG_1..12`).

A TMT SDRF needs one row per (run, reporter channel). The deposit contains no
channel → sample map:

- the subdataset XML and file list carry only run names, no channel table;
- the record prose names the ten pooled groups but never says which channel carries
  which group in which run;
- no search-parameter file (`mqpar`/PD result) or supplementary table with the TMT
  design was found.

Inventing the channel assignment would fabricate sample identity for every row, so no
SDRF was built. The dataset is recoverable if the submitter provides the TMT channel
map (or a PD/MaxQuant parameter file containing the experiment design). See
`PXD027380.report.md`.
