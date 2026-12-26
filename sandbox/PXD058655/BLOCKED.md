# PXD058655: BLOCKED

## Reason
The deposit holds 11 sample runs labelled 0h (3), 24h (4) and 48h (4), plus 7 gas-phase-fraction library runs.
The publication describes GPF-DIA proteomics only for T47D cells treated with DMSO or 10 uM compound 48 (C48) for 24 h (n=4 each).
No source states the treatment of the four 48h runs or whether their Rep01-Rep04 are independent biological samples.
They could be, for example, a longer C48 exposure or a 48 h harvest of a control or treated arm; none of these can be chosen from the record.

## Evidence checked
- PRIDE project record, protocols and file list.
- Watt et al., Nature Cell Biology 2025 (doi:10.1038/s41556-025-01786-8, PMC12611764), full text; bioRxiv preprint v2 (doi:10.1101/2023.09.16.558067).
- Deposited DIA-NN report.pdf, protein-group, gene-group and precursor matrices.
- Cellosaurus (T-47D).
- Not retrieved: article supplementary files (server errors at Europe PMC and the publisher), the Code Ocean capsule 10.24433/CO.4525673.v1 (refused, DOI did not resolve).

## What is partly established (no SDRF is included)
The 0h runs are the DMSO arm and the 24h runs the C48 arm, replicate numbers preserved.
This is inferred: a PCA of the deposited matrix for those runs reproduces the published proteomics PCA.
This covers 7 runs only, so no partial SDRF is contributed.

## What would unblock it
A statement from the submitters (or a sample sheet) giving, for the 48h runs, the treatment, exposure time and biological replicate identity,
and which digest the seven library runs were made from. The raw file for 0h_Rep04, which was searched but not deposited, would complete the DMSO arm.
