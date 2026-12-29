# PXD068686: BLOCKED (duplicate of PXD064053)

## Reason

PXD068686 is a resubmission of the raw data of PXD064053, which is already annotated in
`datasets/PXD064053/PXD064053.sdrf.tsv`. The two raw files are the same, under different names:

| PXD068686 (GNP2.zip > original_data.zip) | PXD064053 (original_data.zip) | size (bytes) | CRC-32 |
|---|---|---|---|
| GNP2-GST_Gnp4.raw | huqianfeng-gn2.raw | 658114649 | f7316994 |
| GST_Gnp4.raw | huqianfeng-st.raw | 627875894 | 695947d9 |

CRC-32 and sizes come from the zip central directories of both archives.
`Database_search_result.zip` and `Codex.xlsx` have the same SHA-1 in both deposits
(70003c0130df1f0c547674d8f0467cb710635468 and 9b46817385b0063f3571d73351bea284feef09d6).
Both projects come from the same laboratory. The paper (doi 10.1038/s41467-025-64564-y) cites
PXD068686 in its Data availability statement, while its reporting summary cites PXD064053.

## What would unblock

A maintainer decision: keep one annotation for the two accessions, or move the canonical
annotation to PXD068686 (the accession in the paper's Data availability statement).

## Possible errors in the published PXD064053 annotation (not changed here)

| column | published value | evidence |
|---|---|---|
| comment[instrument] | LTQ | both raw headers read "Q Exactive - Orbitrap MS" (the PXD068686 record says Q Exactive HF) |
| comment[cleavage agent details] | not applicable | paper Methods and PXD068686 record: trypsin |
| comment[modification parameters] | not available | PXD068686 record: Carbamidomethyl (C) fixed; Oxidation (M), Phospho (ST), Phospho (Y) variable |
| mass tolerances | not available | PXD068686 record: 20 ppm precursor, 0.02 Da fragment |
| reduction / alkylation reagent | not available | paper Methods: DTT, iodoacetamide |
| characteristics[organism part] | flower | recombinant Gnp4/LAX2-C-MBP phosphorylated in vitro with GNP2-GST or GST; no plant tissue was analysed |

The record also implies a gel-excised band (phos-tag SDS-PAGE) from an in vitro kinase assay,
with GST as the negative control.

## Evidence checked

- PRIDE records and file lists: https://www.ebi.ac.uk/pride/archive/projects/PXD068686 and https://www.ebi.ac.uk/pride/archive/projects/PXD064053
- Paper full text (PMC12501298) and Europe PMC supplementary files
- Deposited archives of PXD068686 (complete) and the raw-file headers
- PXD064053: Database_search_result.zip, Codex.xlsx, the central directory of original_data.zip
