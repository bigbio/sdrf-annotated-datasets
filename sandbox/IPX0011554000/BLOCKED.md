# Blocked: IPX0011554000 (PXD062653)

TMT16plex (TMTpro) serum proteomics of wind-damp syndrome in gastric precancerous lesions:
120 raw runs (`..._TMT60min_b1..b4_1..30`, Orbitrap Exploris 480) plus a quantitative table
whose columns are four plexes x 16 channels (`F1..F4` x 126..134N, 134C reference).

A TMT SDRF needs one row per (run, reporter channel) and `sdrf-tools build` refuses to fill
a channel in when the channel -> sample map is missing. The deposit has no such map:

- the subdataset XML carries no sample entries, only the run file list;
- the quantitative table names plexes and channels but never links a channel to a patient
  or a wind-damp subtype;
- the prose describes the cohort but not the TMT design;
- no search-parameter file with the experiment design is deposited;
- the 120 runs do not resolve to the four 16-channel plexes (30 runs per batch b1-b4).

Inventing the channel assignment would fabricate sample identity on every row, so no SDRF
was built. See `PXD062653.report.md`.
