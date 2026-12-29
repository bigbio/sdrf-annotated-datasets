# PXD000865: blocked

Reason: no-channel-map. 284 of the 309 "Cellzome adopted" raw files are multiplexed (iTRAQ, TMT, SILAC) and no public source says which sample or condition is in which channel.
Unblock: a channel-to-sample table from the submitters (ProteomicsDB project 4155) for sample numbers P27049, P45751, P46365, P55506, P55510, P55598, P73514, P74740, P75412, P75878, P76637, P77628, P78199 and P79992.

## Scope

The deposit holds two separate analyses.

- Human body map (1055 label-free raw files, 46 sample numbers): annotated in PXD000865-bodymap.sdrf.tsv, awaiting external review.
- Cellzome adopted (309 raw files): not annotated. PXD000865-cellzome-runs.tsv lists each file with its sample number, the name in the deposited mapping table, the label tag in the file name and whether it appears in the deposited search tables. The 25 P74830 files (iES human cardiomyocytes) carry no label and could be annotated without the channel table.

## Checked

- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD000865 and its file list
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2014/05/PXD000865/ (mapping tables, search table archives, README)
- https://doi.org/10.1038/nature13319 (article and supplementary information; no channel assignments found)
