# BLOCKED: PXD055503 - digestion enzyme not named

No SDRF is provided. `comment[cleavage agent details]` is a required column that does not allow
`not available`, and no source names the protease.

## What was checked
- PRIDE record: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD055503 . The sample protocol names only the
  Cell Fractionation Kit (CST); the data protocol names Proteome Discoverer 2.4 and a mouse UniProt database.
- Paper: PMC12804714 (PMID 41350522, doi:10.1038/s41467-025-67197-3). Methods: membrane proteins of KPC cells,
  measured by a service provider (Lianchuan Biotech). No enzyme, reduction, alkylation or search setting.
- Supplement of the paper: MOESM1, 3 (Supplementary Data 1-19), 4, 5 (https://pmc-oa-opendata.s3.amazonaws.com/PMC12804714.1/).
- Deposited result table: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/10/PXD055503/diffEXp.xlsx (gene statistics only).
- Header and embedded method of both raw files (first 1.5 MB).

## What is known
| file | sample |
|---|---|
| `Membrane_protein_peptides_of_KPC_TNK2.raw` (originally `4.raw`) | KPC#3 cells, TNK2 overexpression |
| `Membrane_protein_peptides_of_KPC_Vector.raw` (originally `5.raw`) | KPC#3 cells, vector control |

- Mouse PDAC cell line KPC#3, derived from KPC mouse tumors, DMEM with 10% FBS; no Cellosaurus entry found under this name.
- Raw files: Q Exactive (PRIDE lists LTQ FT), method `90MIN-LFQ`, DDA top 20, NCE 30, MS1 100-1500 m/z. Label-free.
- One run per condition; no replicates are deposited.
- Tolerances and modifications are also not stated (these columns allow `not available`).

## What would unblock
The digestion enzyme, from the submitters or the service provider's report. Trypsin is likely but would be a guess.
