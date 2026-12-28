# PXD014746: BLOCKED

Reason: channel_map_unavailable. The TMT10plex channel-to-sample assignment is not published, so no SDRF row can name a sample.
Unblock: a channel table from the submitting laboratory giving, for each file group (P2, P7), the condition, time point and biological replicate of channels 126 to 131; which channel is the internal-control pool; and which of the two raw files per fraction (and the ALL files) belong to the analysis.

## What is established
- Human HEK293SF-3F6 suspension cells; not transfected, empty-plasmid (mock) and Gag::eGFP transfected; 2 and 72 h post-transfection; three biological replicates; a pool of the non-transfected 2 h samples as internal control.
- TMT10plex, trypsin, high-pH fractionation into 5 fractions, Q Exactive.
- 22 raw files: groups P2 and P7, each with fractions 1-5 twice (with and without timestamp suffix) and one ALL file.

## What was checked
- PRIDE record and file list (no design or channel file deposited).
- Europe PMC: abstract only. Journal article: closed access.
- Supplementary PDF and Excel table (ACS figshare): no channel labels.
- Thesis chapter on the same study (https://ddd.uab.cat/pub/tesis/2021/hdl_10803_674392/jlg1de1.pdf): Figure 1A shows channel names without assigning them.
- Search outputs FR_P2_ALL.msf and FR_P7_1.msf: ten channels, samples named only by file and channel, no factors.
- Header of FR_P2_1.raw: instrument method, no sample annotation seen.
