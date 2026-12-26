# PXD061972: not ready for datasets/

The text below is the annotating agent's report.

# PXD061972: BLOCKED (no SDRF built)

Study: porcine oocytes, germinal vesicle (GV) versus metaphase II (MII), 4 samples of 200 oocytes per stage, DIA on a timsTOF Pro.
No publication is linked in PRIDE.

Reason: the deposit holds no raw spectra.
- original_date.zip contains eight .d.zip members and one Spectronaut .sne project.
- PGV1116 and PGV1118 (0.8 MB each): method files, PDF reports and chromatogram traces only; no analysis.tdf or analysis.tdf_bin.
- PGV1119 (79 MB, opened in full): cached view files only; no analysis.tdf or analysis.tdf_bin.
- PMII1118 (97 MB, opened in full): analysis.tdf present, analysis.tdf_bin (the spectra) absent.
- The other four members were not opened; the whole archive (939 MB) is far too small to hold the spectra of eight diaPASEF runs
  (an inference from size).
- Database_search_result.zip holds three result tables only.

The sample design itself (GV 1116, 1118, 1119, 1120; MII 1118, 1120, 1121, 1122) is consistent between file names, result table and protocol.
To unblock: the submitter re-deposits the complete .d folders (with analysis.tdf_bin).
