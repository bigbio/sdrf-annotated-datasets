# PXD026049 - Drosophila melanogaster male reproductive system iTRAQ phosphoproteome (Wolbachia)

Reason: no-channel-map. No public source read says which iTRAQ 8-plex channel holds which of the three uninfected (Dmel T) and three wMel-infected (Dmel wMel) biological repeats.
Unblock: the submitters state the channel-to-sample map (or a curator reads it from the article or its supplement, Insect Science 2022, DOI 10.1111/1744-7917.13031).

## What was checked

- PRIDE record and file list: two groups with three biological repeats each, no channel assignment.
- Article: abstract only. It is closed access, has no PMC copy, and the publisher page answered HTTP 403, so the Methods and supplement were not read.
- Proteome Discoverer 1.4 result (msf.tar.gz, PD_search.msf): the quantification method is iTRAQ 8-plex with channel names 113-119 and 121 only. It lists all 15 pairwise ratios among 113, 115, 116, 117, 118 and 121, with no group or sample names. Reporter signal in 114 and 119 is about ten times lower than in the other six, so those two look unused. This does not say which of the six is infected.
- Europe PMC search for the accession and a figshare search for the DOI: nothing relevant found.

## Facts established for a later annotation

- Raw files (inside the deposited archives): Rawdata_1.tar holds P170401_1.raw to P170401_4.raw; Rawdata_2.tar holds P170401_5.raw, P170401_6.raw and P170401_HCT.raw.
- The search used P170401_1 to P170401_6. P170401_HCT.raw is not in the search; its header names an "ID_Samples" method with NCE 27 (the six others: an "iTRAQ_Samples" method, NCE 30). Its sample content is not stated.
- Instrument in the raw headers: Q Exactive. The PRIDE record says Q Exactive HF.
- Search settings (msf): Trypsin/P, 2 missed cleavages, 20 ppm precursor, 0.05 Da fragment. Fixed: Carbamidomethyl (C), iTRAQ8plex (K, N-term). Variable: Oxidation (M), Phospho (S, T, Y), Deamidated (N, Q), Acetyl (protein N-term), iTRAQ8plex (Y).
