# PXD035418 annotation report

**Status: BLOCKED.** No SDRF was built. See `annotations/PXD035418.BLOCKED.md` for every source checked.

## Why

The deposit holds no mass-spectrometry data files. The live PRIDE file listing (`/ws/archive/v3/projects/PXD035418/files`) returns three files:

- `Phytotron_raw_data_metrics.pdf` (category RAW, 1.1 MB). This is a PDF report, not a vendor RAW file.
- `2022-07-20-Supplementary_table_4-Complete_sequence_data.xlsx` (SEARCH)
- `2022-07-04-Fasta_file-full_proteome_of_cowpea.xlsx` (FASTA)

The paper (Selinga et al., Front Plant Sci 2022, doi 10.3389/fpls.2022.954527) describes Q Exactive label-free LC-MS/MS of cowpea leaves quantified in Progenesis QI. Its Data Availability statement points only to PXD035418. With no `.raw` files deposited, `comment[data file]` cannot name any acquisition, and an SDRF would describe data that does not exist in the archive.

## What would unblock it

The Thermo RAW files for the phytotron and field experiments, deposited to PXD035418 (or a new accession) by the submitters.

Evidence copies: `annotations/evidence/PXD035418/`. Not committed.
