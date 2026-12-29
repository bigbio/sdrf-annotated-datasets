# PXD009129: Punica granatum L. peel iTRAQ proteomics

Reason: no-channel-map - four of the eight iTRAQ reporter channels (114, 116, 118, 121) carry signal but have no documented sample.
Unblock: the submitter provides the sample (cultivar, stage, biological replicate) for all eight channels and says whether the suffixes 1/2 in TP1/TP2/SP1/SP2 mean stage or replicate.

## Details
- Paper (PMC6098015) methods: TP1, TP2 on 113, 115; SP1, SP2 on 117, 119. No other channel is mentioned.
- Deposited Mascot result (F17FTSCCKF0671_I-wDMrj003_rep1.dat): iTRAQ 8plex; reporter peaks for every channel, including 114, 116, 118 and 121, in about 94-95% of 237421 queries with comparable summed intensity. Queries come from 20 input files.
- Sample suffixes are ambiguous: Results pair SP1_TP1 and SP2_TP2 with the colouring and ripening stages, while Methods speak of two biological replicates (and three collected replicates).
- Checked without finding a map: PRIDE record and file list, article text, supplementary PDF and XLS, search file header. The paper links no code or data repository besides PXD009129.
- Deposit: six Rawdata_N.tar.gz archives of Thermo RAW files (member lists not read in full) and one Mascot .dat.
