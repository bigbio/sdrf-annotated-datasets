# PXD030362 - BLOCKED: sample labels in the deposit do not fit the study

Project: https://www.ebi.ac.uk/pride/archive/projects/PXD030362 (18 runs: 9 samples, P8997 to P9005, two injections each).
Paper: https://doi.org/10.1016/j.celrep.2022.111288. Its resource table calls this dataset "Smndc1 Co-IP in alpha cells +/- RNAse A".

## What the deposit says

`CC_SKu-41.pdStudy` and the study definition inside `CC_SKu_41-Compare-All-Smndc1Norm.pdResult` give these conditions:

| Samples | Condition | Replicate |
|---|---|---|
| P8997, P8998 | Beads Only Control | 1, 2 |
| P8999 | Gphn KO CONTROL | 1 |
| P9000, P9001 | Gphn KO | 1, 2 |
| P9002, P9004 | alpha1-4 | 1, 2 |
| P9003, P9005 | alpha3-5 | 1, 2 |

## Why no SDRF is proposed

- The paper describes Smndc1 antibody against a no-antibody control, with and without RNase A. It has no Gphn knockout and no "alpha1-4" or "alpha3-5" samples. The labels may come from another project or from a template; no source explains them.
- No source assigns a P number to an antibody, to RNase A treatment or to a cell line.
- The raw headers hold only vial positions and row numbers, no sample description.
- The instrument also differs: all 18 raw headers name an Orbitrap Fusion Lumos, the PRIDE text a Q Exactive.

## Checked

- Raw headers and embedded methods of the 18 files, the pdStudy file, and the study definition and input file table of the pdResult file: https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/07/PXD030362/
- The 7 GB pdResult file was read only in part. Its protein abundances were not used.
- Full text of the paper (https://repositori.upf.edu). The supplementary tables are only at the publisher, which refuses automated access; they were not read.

## What would unblock it

A table from the authors that links P8997 to P9005 to antibody, RNase A treatment and cell line.
