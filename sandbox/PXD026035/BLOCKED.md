# PXD026035: incomplete, partly blocked

The dataset is incomplete: 27 of 72 runs are complete, 45 are blocked.

Reason: no source that could be read states the cell line of the formaldehyde-concentration runs (15 files) or the organic-solvent optimization runs (30 files), so cell line and organism part cannot be given. Sources checked: PRIDE record, abstract, supporting information, raw headers, search tables. The abstract names 293T for Ti4+-IMAC capture only in general. The main article is closed access and was not read.

Unblock: someone with access to 10.1021/acs.jproteome.1c00788 (J Proteome Res 2022), or the submitter, states the cell line of these two optimization experiments. Then add it to the two partial SDRF files with the cell-lines template and remove the blockers.

State of the 72 runs:
- PXD026035-method-comparison (15, 293T): complete; passed the second independent review.
- PXD026035-lung-cancer (12, 95C and 95D): complete; passed the second independent review.
- PXD026035-FA-optimization (15): partial SDRF, blocked on the cell line.
- PXD026035-organic-solvent (30): partial SDRF, blocked on the cell line; also failed its second review.

Also open for organic-solvent: Supplementary Table S2 heads its unique-peptide columns in a different
solvent/ratio order than the deposited search columns (24 of 30 runs would change condition). Figure S5 agrees
with the file names, which the SDRF follows. The evidence manifest does not yet record this conflict.
(curator) record it, stop citing S2 for the assignments, and review again.
