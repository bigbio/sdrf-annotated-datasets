# PXD055171: blocked

Reason: replicates-unknown. The deposit maps each raw file to a condition and a number 1-3, but no readable source says whether 1-3 are different mice, separate preparations or re-injections.

Unblock: the Methods of https://doi.org/10.1002/biot.202400329, or an author statement, giving the number of mice and what runs 1-3 of each group are.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD055171 (21 RAW files and Result_All.xlsx; no animal or replicate counts in the protocols).
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/09/PXD055171/Result_All.xlsx, all three sheets (Proteome Discoverer 2.5 export).
- Publication (PMID 39295555): only the abstract was readable; Europe PMC has no full text, the publisher returned HTTP 403.
- CUHK repository record https://irepository.cuhk.edu.cn/handle/3EPUXD0A/24074: HTTP 503.
- Web search for a preprint or thesis: none found.

## Established file-to-condition map (sheet "Sample info")

| raw files | deposit's sample type |
|---|---|
| HY-0908-G-M-{1,2,3}.raw | Per+Mesh-{1,2,3} |
| HY-0908-NG-M-{1,2,3}.raw | Mesh-{1,2,3} |
| HY-0908-G-NM-{1,2,3}.raw | Per-{1,2,3} |
| HY-0908-NG-NM-{1,2,3}.raw | Ori-{1,2,3} |
| 0901-1640-{1,2,3}.raw | Cul-{1,2,3} |
| 0901-Ag-{1,2,3}.raw | Per D-{1,2,3} |
| 0901-CUT-{1,2,3}.raw | Reg D-{1,2,3} |

The export holds two comparisons: tissue pre-treatments (12 runs) and dissociation methods (9 runs).
