# PXD009505: blocked (sandbox)

Reason: replicates-unknown. No public source states which cell-culture runs (A/B labels, _01/_02, acquisition dates) are separate preparations and which are re-injections.
Unblock: the submitters give the preparation and injection of each cell-culture run; then review the revised files independently.

Checked: PRIDE record (https://www.ebi.ac.uk/pride/archive/projects/PXD009505), publication and supplement (PMC6504207), deposited MaxQuant summaries (experiment labels are one per run).

All three SDRFs are held as drafts. In the cell-culture file each run has a neutral source name and biological replicate is `not available`, which parse_sdrf rejects. The two seroma files pass validation and now use maXis impact (MS:1003462); they have not been reviewed again. Minor review findings remain open.
