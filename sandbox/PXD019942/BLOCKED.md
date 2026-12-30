# PXD019942 - BLOCKED

Reason: no source states which sample each TMT channel of the two plexes (TMT1, TMT2) holds, including the channel of the pooled reference. The paper's methods say the samples were labeled "with the labeling scheme in the end of the report", and that report is neither published nor deposited.

Unblock: the submitter (or the labeling facility's report) provides, for plex TMT1 and TMT2, channel -> genotype (WT or larp1), treatment (mock or Torin2), biological replicate, and the pooled reference channel.

## Checked
- PRIDE project record and file list: 24 phosphoproteome raw files (TMT1 and TMT2, fractions F01-F12), Phospho_TMT.mzML, Exp8_Phospho.mzid.gz. No design, annotation or parameter file.
- Europe PMC full text of PMC7584452 (eLife 58795).
- eLife supplementary tables 1-10, Figure 5 source data 1 and the transparent reporting form: no channel labels found. Tables were scanned by their strings and leading rows, not read cell by cell.
- mzid: TMT6plex modification and the searched raw file names. No sample labels seen in the elements inspected.
- mzML: only the header and first spectra (no sample labels).
- `sdrf-tools channel-evidence` did not complete (tool path error, then read timeout and premature response from Europe PMC), so it gave no result. The sources above were checked by hand.

## Other points for whoever resumes
- No raw files for the global proteome are deposited; only the phosphopeptide runs.
- The paper says the search used a human UniProt database, although the samples are Arabidopsis.
- PRIDE lists Q Exactive (as does the paper), but the original file paths in the mzid are under a "LUMOS" folder. Check the raw headers for the instrument.
- The mzid also references two "QC_1to25" raw files that are not deposited.
- The paper states TMT 10plex reagents, while the mzid names the modification TMT6plex (same mass tag).
