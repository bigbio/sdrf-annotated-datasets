# PXD004185: BLOCKED

Reason: metadata-missing (with source-inaccessible). The lysate of the 16 in-gel SILAC linear hexaubiquitin runs, and the origin of the mouse NPC samples, are not stated by any source that could be read.
Unblock: read the STAR Methods and supplements of DOI 10.1016/j.molcel.2017.01.004 (or ask the submitters) for (1) the cell line of the in-gel experiment, (2) how the NPCs were obtained, and also (3) whether the replicates are biological or technical and (4) what the SILAC comparator pull-down contained.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD004185
- MaxQuant parameters.txt and summary.txt in the nine deposited txt zips: https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/02/PXD004185/
- Headers of all 188 raw files; proteinGroups.txt of the two SILAC searches.
- Europe PMC (no full text); the repository copies of the article and of the protocol (DOI 10.1038/nprot.2017.147) returned HTTP 403 and were not fetched by another route.

## Draft files
Nine draft SDRFs (188 raw files, each in exactly one), each with an evidence manifest and provenance record. All pass parse_sdrf with cached ontologies.
Three fail `sdrf-tools rules` on organism part: linear-hexaub-ingel-silac, diubiquitin-mouse (NPC rows), proteome-mouse (NPC rows). The other six have no rules blocker.

## Findings worth keeping
- Deposited `Hela_FASP_Control4` and `Doxorubicin4` were acquired as `Control2tr` and `Doxorubicin2tr` (raw headers); the search output uses the acquisition names.
- Deposited mES `Linear_2` and `Linear_3` were acquired as `Linear_1_<timestamp>`; the submitter's search treats them as replicates 2 and 3, which the drafts follow.
- SILAC orientation (inferred from reciprocal ratios of IKBKG, TNIP1, TAX1BP1, SQSTM1): bait is heavy in Forward and light in Reverse.
- The `Hela_FASP_IBAQups2` runs are mouse IB10 and NPC samples by the search design (mouse plus UPS FASTA), despite "Hela" in the file name.
- The length-series search also reuses nine HeLa diubiquitin-series runs; they are listed once, in diubiquitin-hela.
