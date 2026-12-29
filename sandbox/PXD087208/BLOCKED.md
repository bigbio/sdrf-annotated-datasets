# PXD087208 - BLOCKED (no stated sample-file map)

Established:
- Blue native PAGE bands of FLAG-purified IRE1 (I1-I6) and PERK (P1-P6) complexes from Expi293F cells; 11 raw files, one result file each (PRIDE record, deposited Mascot files, preprint).
- Instrument, trypsin, tolerances, modifications and acquisition settings are supported (see PXD087208.evidence.json).
- No source read states which raw file is which band. Preprint supplementary headings "P4 (9)", "P5 (10)", "P6 (11)" carry numbers that agree with Chao9-Chao11 but do not name files.

The map in the partial SDRF is INFERRED, by best fit of deposited Mascot results to preprint Supplementary Data 2 and 3 (PXD087208.band-match.txt):
211117_ChaoSheng_sample01 = I1, Chao2 = I2, Chao3 = I3, Chao4 = I5, Chao5 = I6, Chao6-Chao11 = P1-P6.

Match strength (spread of deposit/table match-count quotients, smaller is better; best against runner-up):
- sample01: I1 0.09 vs 0.47
- Chao2: I2 0.13 vs 0.18
- Chao3: I3 0.08 vs 0.44
- Chao4: I5 0.09 vs 0.29
- Chao5: I6 0.25 vs I4 0.29 (barely separated; I6 preferred on abundance quotient, 0.66 vs 1.40, and on BiP)
- Chao6: P1 0.12 vs 0.26
- Chao7: P2 0.08 vs 0.15
- Chao8: P3 0.08 vs 0.17
- Chao9: P4 0.10 vs 0.17
- Chao10: P5 0.08 vs 0.15
- Chao11: P6 0.07 vs 0.19

Reason: the sample-file map rests on a best-fit comparison of search results, which does not establish it; Chao5 barely separates I6 from I4.
Unblock: the submitter, or a supplement of the published article, states the native gel band (and receptor) of each of the 11 raw files.

The other files in this folder are partial: the SDRF must not be published as it stands.

Public evidence:
- https://www.ebi.ac.uk/pride/archive/projects/PXD087208
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/11/PXD087208/
- https://doi.org/10.1101/2024.12.17.628858
- https://doi.org/10.1038/s41467-026-81251-8 (not readable when tried, HTTP 503)
