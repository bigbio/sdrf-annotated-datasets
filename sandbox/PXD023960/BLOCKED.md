# PXD023960 - BLOCKED (no SDRF built)

Reason: every TMT10 plex carries an "Int Std" channel (126) whose composition no accessible source states.
characteristics[organism part] for those 9 rows could only be "not available" (curation-rule blocker) or a guess.

Unblocks with: the Circ Res 2022 Supplemental Materials, detailed Methods (doi 10.1161/CIRCRESAHA.122.321094),
saying what the internal standard is. The publisher page answered with a bot check; a person can open it in a browser.
A later batch of fetch attempts for it (publisher supplement file, figshare download, repository page, Crossref,
DataCite) was refused by the session permission system and was not retried by any other route.

Established (ready to use once the above is known)
- Channel map: deposited Supplementary_Table_2_TMT_Sample_Distribution.xlsx. Runs S1-S4 = spleen, LN1-LN4 = lymph node,
  B = blood; 126 = Int Std, 127N..131 = samples; blood run: 129C-131 empty.
- Design (accepted manuscript, ORA uuid:2df68d2c-74c2-49a0-b9d0-2ea30d40de11, Figure 3 legend): spleen and lymph node
  n=4 technical replicates of 4 control and 5 homoarginine animals; blood n=1 of 3 control and 2 homoarginine. So
  SHA_a.1-.4 are one source with technical replicate 1-4.
- Specimen: CD4+ T cells from female ApoE-deficient mice, Western-type diet, homoarginine 14 mg/L or water.

Further points to check when building
- Blood run: 126 has about 1 percent of the signal of the sample channels, although the table lists Int Std there.
- LN4: 130N (LHA_d.4) has about 1 percent of the signal of the other channels.
