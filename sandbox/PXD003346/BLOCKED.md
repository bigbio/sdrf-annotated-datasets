# PXD003346: BLOCKED

Reason: no-channel-map and no-sample-map. 21 of the 41 deposited runs are TMT runs and no source read states which sample is on which channel. A14-08002 to A14-08013 (TMTr1 to TMTr12) and A15-05069 also lack a stated sample or fraction identity. The paper main text is closed access.

Unblock: the submitters (or a curator with journal access, if the main text has it) supply
- the TMT6 channel to sample table for A14-07151_Ratio, A14-07155_Stats_2, A14-07156_Stats_15 and C14-11129 to C14-11133;
- the sample, fraction and channel map for A14-08002 to A14-08013 (the SI describes 10 off-gel fractions, the deposit has 12 runs);
- what A15-05069 (TMT_Bart_only_2h) contains.

## What was checked
- PRIDE record and complete file list (41 raw files).
- Supplementary files (figshare): Table S2 (sample compositions), S3 and S4 (result tables), SI PDF. No reporter channel is named.
- Europe PMC and Unpaywall: abstract only.
- Start and end of every raw file (HTTP range): sample name field, instrument, method (PXD003346.raw-headers.tsv).
- Deposited mzid: its spectra come from A14-08002 to A14-08013 only; Trypsin, 15 ppm / 0.02 Da, 3 missed cleavages, Carbamidomethyl and TMT6plex fixed, Oxidation variable.
- Deposited peak list, first part only (A14-08002 to A14-08004): six reporter channels, 126, 127N, 128C, 129N, 130C, 131.

## Partial files
PXD003346-lfq.sdrf.tsv (20 rows): the label-free runs A14-01043 to A14-01065, four HeLa S3 / B. henselae mixtures with five injections each. Not reviewed; not for publication on its own.
- parse_sdrf validate-sdrf (--use_ols_cache_only): passes, with 4 ontology checks not verifiable from the cache.
- sdrf-tools rules and reconcile: report a label BLOCKER because the PRIDE record states TMT. Table S2 lists these mixtures as label-free samples.
- Open points are in the limitations list of PXD003346.evidence.json.
