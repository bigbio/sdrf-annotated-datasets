# PXD001515: BLOCKED

Reason: No public source states which iTRAQ 8plex channel (113-119, 121) holds which of the 3 M-CLL, 3 UM-CLL, replicate and pooled-reference samples of this set, nor which sample was the replicate. Checked: PRIDE record and file list; the paper (PMID 25645933, doi:10.1074/mcp.M114.044479) with Table I, its supplementary PDF and protein table (.xls); the parameter and ratio blocks of the deposited ProteinPilot XML (first and last 6 MB only); the text of one .wiff file for sample names. The supplementary .xls has one column per sample (M1-M9, UM1-UM9) but no iTRAQ set or channel.

Unblock: The channel table of iTRAQ experiment 2: for each of 113, 114, 115, 116, 117, 118, 119 and 121 the sample (M1-M9, UM1-UM9), which one is the replicate and which is the pool. (submitter or authors)

## Notes for a later annotator

- 15 .wiff (+ .wiff.scan) fraction pairs CEX39-40 to CEX67-68, TripleTOF 5600, 90 min gradient; this is one of three 8plex experiments (PXD001512, PXD001515, PXD001516).
- Paper and PRIDE: TCEP, MMTS (fixed, Cys), trypsin, iTRAQ 8plex, cation exchange, ProteinPilot 4.2, biological modifications allowed, 10 ppm precursor and fragment tolerance.
- Not a duplicate of PXD001503/PXD001504 (different disease, paper and samples). No file name is shared with PXD001512 or PXD001516; one .wiff has the same size (10592256 bytes) as a differently named PXD001512 .wiff, whose names and dates differ.
- The text inside GEiTRAQ2PBMCCLLCEX39-40080213.wiff names it 'GE iTRAQ3 ... CEX39-40 080213', while the search XML peak list and the deposit name it iTRAQ2; the submitter should confirm.
- The curated datasets/PXD001512 SDRF of the sister experiment treats all eight channels as eight separate anonymous samples although the paper says each set holds a replicate and a pool; it should be reviewed.
