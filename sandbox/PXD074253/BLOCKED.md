# BLOCKED: PXD074253


- Deposit: 6 RAW (one 1 uL reinjection plus 5 others), TMTpro 16plex, one Proteome Discoverer study file (WP_mouse_RTS_16plex.pdStudy). No result tables, no sample sheet.
- pdStudy: the 16 samples carry only default names ("... - [126]" to "[134N]") and empty factor values, so no genotype or animal per channel.
- Paper (J Hepatol 2026, doi:10.1016/j.jhep.2026.04.036, PMC13843554 text): Marchf6Alb vs Marchf6f/f livers on chow, proteomics in Fig. 4; no channel layout, group sizes or labelling methods for proteomics in the text. Journal supplement not reachable; the PMC bucket holds no supplementary files.
- `sdrf-tools channel-evidence` failed (Europe PMC HTTP 500).
- Also noted: PRIDE's data processing protocol says the search used the human reference proteome for mouse liver.

Unblock: the submitter's channel-to-animal table (genotype, sex, per TMT channel) and confirmation of which raw files are fractions.
