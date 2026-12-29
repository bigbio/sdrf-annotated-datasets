# PXD002486 - BLOCKED

Reason: no-channel-map. The supplementary grouping table (https://ndownloader.figshare.com/files/3769156) lists six samples for each of four TMT6 groups and three replicates, but no TMT reporter. No other source read gives it.

Unblock: the paper's Methods (closed access, doi:10.1021/acs.jproteome.5b00508) or the submitters state the TMT label of each cell line and the pool in groups 1-4.

## Checked
- PRIDE record and protocols; full file list (275 .RAW and 4 .MZXML entries in category RAW).
- Figshare supplements S1-S4 (figure PDF, two peptide tables, grouping/protein table): no reporter column or legend.
- One mzIdentML (search settings) and the first 64 KB of one raw file (method and position only; no label assignment seen).
- Europe PMC record (abstract only).

## Data check (corroboration, not a source statement)
Reporter intensities of identified peptides (group N, replicate HHN3, fractions 4-6) were correlated with the per-cell-line log2 ratios in the two peptide tables, over all channel/denominator pairs.

| group | cell line | best channel | r |
|---|---|---|---|
| 1 | HCC1954 | 126 | 0.65 |
| 1 | TE-11 | 127 | 0.69 |
| 1 | SNU-878 | 128 | 0.71 |
| 1 | Detroit 562 | 129 | 0.64 |
| 1 | SK-BR-3 | 130 | 0.67 |
| 2 | CAMA-1 | 126 | 0.77 |
| 2 | KYSE-410 | 127 | 0.47 (40 peptides) |
| 2 | A-253 | 129 | 0.55 |
| 2 | SK-BR-3 | 130 | 0.70 |

The pool denominator is consistent with 131. This follows the table order. Groups 3 and 4 have no published per-cell-line ratios, so their map would be an extrapolation; the OSCC and head/neck lines (both squamous) could not be safely told apart by marker proteins.

## Partial file
PXD002486.channel_map_DRAFT.tsv: group, cell line, candidate label and its verification status. No SDRF was built.

## Also to settle when unblocked
Several fractions have repeat injections (suffixes b, c, timestamps); their role (technical replicate or re-run) needs assigning.
