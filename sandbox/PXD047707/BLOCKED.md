# PXD047707: sandbox draft, 6 of 18 TMT channels have no known sample

Status: BLOCKED. AGO1-4 pull-down with the FLAG-tagged T6B peptide from HEK293 cells, confluent and subconfluent, cytoplasm and nucleus. TMTpro 18-plex, 8 raw files, Orbitrap Fusion Lumos with FAIMS and MS3. The draft has one row per raw file and channel (144 rows).

## What is unknown and why
- No source states the channel map. We read the PRIDE record and file list, the deposited sequence table, the names and factors in the deposited Proteome Discoverer results, the raw file headers, the paper (doi:10.1038/s41597-024-03465-z) and its supplement.
- Channels 126, 127N, 127C, 128N, 131C and 132N: the sample is unknown. All sample values of these rows are `not available`. The source name contains `unassigned`. Channels 126 and 127N are nearly empty. The Proteome Discoverer study calls 127C "Control". The paper shows bead-only controls in a figure, but no source connects them to channels.
- The other 12 channels are INFERRED, not stated:

| Channels | Compartment | Cell confluence |
|---|---|---|
| 128C, 129C, 130C | cytoplasm | confluent |
| 132C, 133C, 134C | cytoplasm | subconfluent |
| 129N, 130N, 131N | nucleus | confluent |
| 133N, 134N, 135N | nucleus | subconfluent |

- Method: regression of the published log fold changes and means (Supplementary Tables 8 and 9) on the log2 channel abundances of the deposited result, with the 92 complete proteins of each table. R2 for the fold changes is 0.9998 (cytoplasm) and 0.994 (nucleus). R2 for the means is 0.9995 and 0.9996.
- The regression gives the groups. The direction (confluent or subconfluent) comes from the text and the AGO2 blot: nuclear AGO2 increases in confluent cells.
- The replicate number of each channel is unknown, so the replicate columns are left out.

## Conflicts in the sources
- The text says 10 concatenated fractions. The deposit has 8 raw files, and the sequence table names them fr01 to fr08.
- The PRIDE record lists TMT6plex as a modification. The text and the search use TMTpro.

## What would unblock it
The TMT channel map from the authors, with the replicate numbers and the samples of the six other channels.

## Check
`parse_sdrf validate-sdrf` reports two errors: `not available` in organism and in cell line, for the six unknown channels. No independent review was done.
