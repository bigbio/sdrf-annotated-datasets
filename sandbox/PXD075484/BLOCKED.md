# PXD075484 - BLOCKED (failed independent review; possible TMT channel swap)

Surface and global proteomes of 22 osteosarcoma patient-derived xenografts plus a cell-line reference pool, TMT11. Two draft SDRFs (surface 54 rows, global 648 rows) are kept here.

Reason: two independent reviews failed. The second found that in the global data, plex 4, channels TMT128C (deposited layout: OS43SJ_R2) and TMT129N (OS55SJ_R2) behave as if swapped: over 1465 shared proteins, OS43SJ_R1 vs OS55SJ_R2 correlates 0.75 and OS43SJ_R2 vs OS55SJ_R1 0.85, while OS43SJ_R1 vs R2 is 0.06, and the surface data do not show this. It also found that the split-sample technical replicates (OS525, OS526, OS774) should share one source name per model with technical replicates 1 and 2.

Unblock: the depositor confirms the plex 4 channel assignment (or a curator decides and records the conflict); then fix the technical replicate modelling and review again.

Checked: PRIDE record and file list, article full text and supplements (PMC13671662), deposited layout file and PSM exports, some raw headers (reviewers).

https://www.ebi.ac.uk/pride/archive/projects/PXD075484
