# PXD051031 - BLOCKED: TMT channel-to-mouse map not published

## Study
Plasma and kidney proteome profiling of young and old C57BL/6 mice (Chan et al., Proteomes 2024;12(2):16).

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD051031
- Publication: https://doi.org/10.3390/proteomes12020016 (PMID 38921822, PMC11207650)

The deposit (PARTIAL submission) holds only plasma: 24 high-pH fractions
(h00417...h00452_DCC_plasma_pTMT_1..24.raw) of one TMT set, a FASTA and one protein result table.
That table (supplementarydatacopy.txt) matches supplementary Table S1 (10-plex plasma,
old vs young) for all 1044 proteins. The set is therefore the 10-plex: 5 young (16 weeks) and
5 old (141 weeks) mice. No 18-plex, kidney or LCM raw files are in the file list.

## Exact reason
No source states which TMT channel holds which mouse, or even which channels are young and which
old. Age is the only variable of the study, so no factor value can be assigned to any row.
Figure 1A shows a generic ratio-check chart of channels, and Figure 1C plots five young then five
old points without channel names. Neither is a channel map. Inferring the groups from reporter
intensities (for example, higher immunoglobulins in "old" channels) would derive the annotation from
the study's own result, so it was not done.

## What was tried
- PRIDE project record and full file list, including the FTP directory listing (no design file).
- Full text (Europe PMC XML) and Figure 1.
- Supplementary files from Europe PMC: PDF (Figures S1-S11) and XLSX (Tables S1-S6, column
  descriptions). Only group-level fold changes; no per-channel values or sample list.
- The deposited result table (group-level fold changes only).
- Header of the first raw file (bytes 0-4 MB): instrument, method and run name, no channel
  assignments. Tail-range requests failed (connection reset); other raw headers were not read.
- `sdrf-tools channel-evidence` gathered paper and record text; no channel assignment in it.
- No data or code repository for this study is cited in the text read.

## What would unblock it
The channel-to-mouse (or at least channel-to-age-group) table for the 10-plex plasma set, from the
submitter or corresponding author. Per-mouse sex would also be useful.

## No SDRF included
Without the channel map and without evidence and provenance records, no SDRF is deposited here.

## Discrepancies noted
- Embedded method of the first raw file: MS2 CID 30%, MS3 HCD 55%, 100 ms, AGC 3e5, gradient 6-30% B.
  The paper states CID 35%, HCD 45%, 250 ms, AGC 5e4, gradient 8-30%.
- The paper says the 18-plex kidney data were acquired on both the Lumos and the Eclipse (not relevant
  to the deposited plasma files; the raw header confirms Orbitrap Fusion Lumos).
