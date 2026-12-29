# PXD071969 - BLOCKED (no channel-to-sample map)

No SDRF, evidence manifest or provenance record was written, so the required checks were not run.

## Reason
One TMT10plex set (24 high-pH fractions, 24 raw files), 5 DMSO and 5 UNC8209 samples. No source read says which
TMT channel holds which sample or even which condition. Assigning 126-128C to DMSO, or following the column order
of the supplementary table, would be a guess. An SDRF would need 240 rows (24 files x 10 channels).

## Evidence consulted
- PRIDE project record and file list: protocols name TMT 10plex and n=5; no channel assignment.
- Deposited `...Coiso30.pdResultView` (SQLite): holds index tables and view settings only. Its filter settings list the
  categories DMSO and 8209, the ten channels 126-131 and the labels "<study> - [channel]", with no pairing between
  them. No abundance values or study definition were found; the .pdResult/.msf files are not deposited.
- Deposited `.msf_Error.txt`: contains only an error message (file size limit), no design information.
- Paper: Liao et al., Cell Chem Biol, DOI 10.1016/j.chembiol.2026.03.013, PMID 41950925, PMC13425981 (NIH author
  manuscript XML through NCBI efetch). No channel assignment.
- Supplements from the publisher (mmc1-mmc3 PDF, mmc4 = Table S1, mmc5 = Table S2). Table S1 (sheet
  "PC865-Zhang_ForArgonaut") has per-sample abundance columns named 8209_1..8209_5 and DMSO_1..DMSO_5, in the order
  8209_5, 1, 2, 3, 4, DMSO_3, 2, 1, 5, 4, without channel labels. The PDFs were searched by keyword only.
- Europe PMC supplementaryFiles/fullTextXML refused (article not open access); the PMC file link returned a download
  interstitial page and was not pursued. No code or data repository is cited apart from PRIDE.
- `sdrf-tools channel-evidence` (gathering only): its bundle is the PRIDE record; no channel names.

## What would unblock it
1. The submitters' TMT channel sheet (channel -> DMSO_n / 8209_n), or the .pdResult or a PD export with the
   channel-labelled abundance columns and sample groups.
2. Or re-extraction of reporter-ion intensities from the deposited raw files, matched to the ten Table S1 columns.
   This was not attempted: raw files were not local, no raw reader is installed, and unattended mode installs nothing.
   It is the most promising route that needs no submitter contact; it is not guaranteed to resolve replicate numbers.

## Established facts for a later annotation
- Cells: UMRC2 (ccRCC), 1 uM UNC8209 or DMSO, 6 h (paper Results, Fig. 2C and Table S1 legend). Sex not specified
  by the paper.
- The link between this TMT deposit and Table S1 rests on the matching design (5 vs 5), the project code PC865-Zhang
  and 8,307 proteins (same count as one protein subset in the pdResultView).
- Runs: 20210806_PC865-Zhang_TMT10_F1..F24.raw, fraction = F number. 96 fractions concatenated to 24.
- Instrument Orbitrap Exploris 480; TMT MS2 HCD; 70 min gradient; LysC + trypsin, 2 missed cleavages.
- Search: TMT6plex (K, peptide N-term) and carbamidomethyl (C) fixed; oxidation (M) and protein N-term acetyl
  variable; 10 ppm / 0.02 Da. Not checked against raw headers.

## Conflicts to resolve when annotating
- The paper's "Global quantitative proteomic assay" Methods describe label-free analysis in technical duplicate on a
  Q Exactive HF. The deposit (file names, PRIDE protocol) and Table S1 (five columns per group) indicate TMT10 on an
  Exploris 480. The deposit should govern.
- The PRIDE protocol mentions "three TMT sets total"; this deposit (submission type PARTIAL) has one set of 24
  fractions.

## Follow-up check: per-channel abundances in the .pdResultView
Method: listed every table of the SQLite file with its column names and declared types, and summed storage per
table and index with `dbstat`.
- No table has a column for abundances, intensities or ratios, and none has a BLOB column. TargetProteins and
  peptide-group entries are ID and sort-position tables only.
- ReporterQuanResults (9,513,400 rows) holds Position, WorkflowID, QuanResultID and QuanChannelID, with no values.
- Tables and indexes sum to 582,561,792 bytes, the whole file, and the free-page count is 0.
- The other contents are schema, report and subset metadata and view settings.
There is therefore nothing to compare numerically with the ten Table S1 columns. No match was attempted and the
dataset stays BLOCKED. SHA-256 of the file examined:
e65f71d4222053d5b98737e67006883751ce5f42f485fdf7892d2cd2626fc264
