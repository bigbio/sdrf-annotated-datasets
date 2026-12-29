# PXD045462 blocked

Reason: no-channel-map. SILAC light/heavy conditions are not established for 194 of 270 raw files (all 174 files with prefix 190, and the 20 files 210810/210816 5hRelPPM1Di_vs_HU5hRel).

Unblock: the submitter provides a file-level table (raw file, cell line, fraction, biological replicate, treatment in the light and in the heavy channel). Curator may first retry the paper supplement.

Checked:
- PRIDE project record and file list (270 raw; search results pep.xml and mzXML/mzML). Deposited search files were not opened; parameters would not give channel conditions.
- Paper full text (PMC13886015, EMBO Reports, doi 10.1038/s44319-026-00989-w): HCT116 SILAC, labeling inverted in replicates; two comparisons (PPM1Di vs mock during HU release; HU arrest vs release). No file-to-channel table in the text.
- Files whose names state channels (76): 03312021/040721 HU REV2 (5hRel light, 13hHU heavy), 210920 (light PPM1Di, heavy HU5hRel), 211122 Fwd and Rev.
- Not read: supplement and Dataset EV1. Europe PMC supplementaryFiles returned 500, 429 or truncated archives; Springer links returned 503.
