# PXD086382 - BLOCKED

Reason: no-sample-map. No source read states which of the 15 runs (GC10-GC12, GD1-GD12) belongs to which group or replicate (YO, MO, YMO).
Unblock: submitter provides a run-file to group/replicate table (MO_1-5, YO_1-5, YMO_1-5) and confirms whether the material is cultured cells or adult fly tissue.

## Checked
- PRIDE project record and file list (15 .d.zip run files, peptideSummary.xls); no publication linked, no SDRF or design file.
- peptideSummary.xls: sample columns MO_1-5, YO_1-5, YMO_1-5; no link to run file names.
- SampleInfo.xml in all 15 archives (HTTP range reads): vial position GC10-GD12, sample ID 26NP16070001-015, empty Description. analysis.tdf was not read.
- Europe PMC search: preprint doi 10.64898/2026.07.29.741437 (same lab, not linked from PRIDE); abstract only. It reports mop knockdown in S2 cells and in adult fat body.
- Preprint full text and supplement not obtained: bioRxiv returned HTTP 429, Europe PMC returned HTTP 500. They were not checked for a run map.

## Notes
- PRIDE describes Drosophila cells without DCV infection; Yolk-GAL4 > UAS genotypes suggest adult fly tissue.
- The group definition given for MO reads "UAS-mCherry / UAS-mop shRNA".
