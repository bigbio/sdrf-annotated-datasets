# PXD021020 is blocked

Reason: no-channel-map. No source states which iTRAQ 8-plex channel holds which sample or temperature group.
Unblock: the submitter supplies the channel-to-sample table (reporter 113, 114, 115, 116, 119, 121 to flowering / non-flowering replicate).

## Checked

- PRIDE record and file list (five RAW tar.gz archives and one SEARCH archive, no sample sheet).
- Article (doi:10.3389/fpls.2021.644934, PMC8144468) and its figshare tables S1 to S7: no channel table. Table S4 gives three flower-VS-non-flower ratios per differential protein without channel names.
- The deposited Mascot result file in dat.tar.gz: search parameters and reporter ions, no channel names.

## Reconstructed hypothesis (not stated by any source, not written into the SDRF)

`PXD021020.sdrf.tsv` in this folder lists files and channels only; its sample-specific columns are `not available`. Fill them after the submitter confirms the map.

Method: reporter intensities of target peptide-spectrum matches in the deposited .dat file were summed per protein of Table S4 (Mascot score at least 20, median-normalised per channel), and the log2 ratio of every ordered channel pair was correlated with each of the three published ratio columns (Pearson r, 87 proteins).

| Published ratio column | Best channel pair | r | Next best pair | r |
|---|---|---|---|---|
| 1 | 115/121 | 0.96 | 115/116 | 0.80 |
| 2 | 113/116 | 0.72 | 114/116 | 0.47 |
| 3 | 114/119 | 0.85 | 113/119 | 0.55 |

A second setting (score at least 25, median of per-spectrum proportions, 78 proteins) picks the same three pairs (r = 0.98, 0.67, 0.81). The pairs use six channels once each; 117 and 118 carry under 0.4 % of the reporter signal. This gives flowering = 113, 114, 115 and non-flowering = 116, 119, 121, on the assumption that the ratio name "flower-VS-non-flower" means flower divided by non-flower. Which channel is which replicate within a group cannot be told apart this way.

## Other limitations

- Temperature of the non-flowering group: PRIDE says 10 degrees C, the article says 16 degrees C. Neither is written into the SDRF.
- Raw file names: 19 of P180634_1.raw to P180634_20.raw were read from the archive member headers. P180634_2.raw was not read: the Rawdata_3 listing ended after three members, although the gzip size field shows about 1.0 GB more. Its name and archive are inferred from the lexicographic pattern of the other archives and the 20 searched files.
- Fraction identifiers are taken from the file name suffix.
- Instrument: PRIDE lists Q Exactive; the article and the raw header of P180634_1.raw give Q Exactive HF-X. Only that one header was read.
