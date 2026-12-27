# PXD062492: not ready, second independent review failed

PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD062492

The SDRF here (2113 rows, one per deposited run) passes `parse_sdrf validate-sdrf`, but two independent reviews
failed it, so it has no approval. The first round's findings (scan window on 607 rows, missing treatment dose)
were repaired. One important finding of the second round is open.

## Open finding: the deposited `Drug ID` class or target is missing

Where `Drug ID` in the deposited `50-0121_Protac_metadata.tsv` is a class rather than a drug name, the SDRF keeps
only an AZ code in `characteristics[compound]` and a broad `characteristics[compound class]`:

| `Drug ID` | Runs | SDRF compound class |
|---|---|---|
| AR ligand | 90 | non-PROTAC |
| DHU | 9 | non-PROTAC |
| BRD4-PROTAC | 35 | Txn-PROTAC |
| ALK-PROTAC | 18 | Txn-PROTAC |
| Multi kinase, CDK9, CDK4, CDK4/6, BRD9, BRD7/9, TRIM24 and VHL-VHL PROTACs | 9 each | Txn-PROTAC |

AR-ligand controls cannot be told apart from marketed drugs, nor BRD4 degraders from ALK or CDK9 degraders.

## What would unblock it

Carry `Drug ID` in its own column (or refine `compound class`) for those rows from the metadata table, correct the
evidence claim that names a nonexistent `factor value[compound stock concentration]` column and the scan-window
claim that cites an "independent review" without a source entry, and pass a fresh review.

## Limits to check

- The doses 0.1, 1 and 10 uM are inferred from the authors' analysis code
  (https://github.com/BasuShaon/Proteomic-drug-discovery) and the stock level of each well. No source read states
  the dilution per file. The paper is closed access.
- Replicate columns are not given, and the ramped collision energy in the raw headers is not recorded.
