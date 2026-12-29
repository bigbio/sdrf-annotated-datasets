# PXD052360: 24 timsTOF runs not annotated

BLOCKED: the 24 runs in `TimsTOF_raw_file.zip` (D3_1 to D3_12 and D5_1 to D5_12). The nine Orbitrap Fusion Lumos runs are annotated in `datasets/PXD052360/`.

## Blocking issue

Dataset 4 of the paper lists DMSO, sotorasib, JWJ-01-306 and the combination in triplicate for day 3 and day 5. The archive names and the `SampleInfo.xml` of all 24 runs hold only the sample ID (for example D3_1), a plate position and the time. No source ties the running number to a treatment, and the order of the table columns is not a proof.

## What is missing

A table that gives treatment and replicate for D3_1 to D3_12 and D5_1 to D5_12. The submitters could provide it.

## Sources checked

- PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD052360
- `SampleInfo.xml` of all 24 runs in `TimsTOF_raw_file.zip`, `Dataset2.xlsx`, `Dataset4.xlsx`
- Papers PMC13576644 and PMC11142081

## Possible way out

The archive also holds DIA-NN `.quant` files. Matching them to Dataset 4 might establish the map; this was not done.
