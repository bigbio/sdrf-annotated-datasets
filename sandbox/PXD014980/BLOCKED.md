# PXD014980: blocked

Reason: no-channel-map. No public source assigns the TMT-11 channels 127N-131C of the 14 multiplex sets to samples.
Unblock: the submitter provides a table of (TMT plex 1-14, channel) to sample for all 140 non-reference channels, including channels holding samples that are not listed in Table S4A, and states any channel left empty.

## What is established
- 14 TMT-11 sets; channel 126 is the pooled reference and channels 127N-131C hold 10 samples in randomized order (STAR Methods, DOI 10.1016/j.celrep.2020.03.066).
- Table S4 sheet A lists 94 sample-to-plex entries (88 distinct sample names; six names appear in two plexes). It has no channel column. Copy: PXD014980.sample-plex.tsv.
- Listed entries per plex 1-14: 9, 9, 6, 6, 4, 4, 5, 8, 8, 8, 6, 7, 7, 7. So 46 of 140 non-reference channels have no listed sample.

## Sources checked
- PRIDE record and file list: 720 raw files, 42 PSM exports, one FASTA; no sample sheet or design file.
- PSM exports (first 30 MB of the global export of plexes 1-8 and 11-14; plexes 9 and 10 not read): channels are labelled only 126 to 131C. All channels carry reporter signal (some are weak in plexes 11-13), including all of plex 5, where only 4 samples are listed.
- Article full text and supplementary files 1-7 from the PMC open-access bucket (spreadsheets searched for channel labels, PDFs searched by text): no channel map.
- The article's data availability statement cites PRIDE and EGA only. EGA holds sequencing data under controlled access and was not opened.

## Not done
The channels of the listed samples might be recoverable by correlating the per-sample abundances in Table S4 sheet B with per-channel reporter ratios in the PSM exports. This was not attempted: it would be an inference, not a stated map, and it cannot identify the 46 channels with no listed sample.
