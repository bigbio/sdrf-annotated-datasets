# PXD041592 - BLOCKED

**Project:** Proteomics via immune-precipitation assisted Mass-Spectrometry of Androgen receptor in INS1 cells (Xu et al. 2023, Cell Rep, PMID 37200193, PMC10312392).
**Reason:** the deposit has no vendor RAW files. `comment[data file]` takes vendor raw files only.

## What the deposit contains
Checked in the PRIDE file list (30 entries) and in the directory https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/04/PXD041592/ (no name containing "raw")

- 12 converted files, classified RAW in PRIDE: `Franck_Ingel_14`, `15`, `17`, `18`, `20`, `21`, `23`, `24`, `26`, `27`, `29`, `30` (`.mzML`)
- Proteome Discoverer files (`.msf`, `.pdResult`, `.pdStudy`, views), `.xlsx` exports, one FASTA file, `Metadata_information.docx`
- one archive, `results.zip`: 12 `.mzid` files and nothing else (central directory read)

The header of `Franck_Ingel_14.mzML` names the source `Franck_Ingel_14.raw` (Thermo RAW format, SHA-1 1a6415cb7b75f801cb4ebf642f3fd83c9398c5eb, instrument Q Exactive HF-X). That `.raw` file is not in the deposit.

## The sample map is known
`Franck_Reanalysis.pdStudy` (https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/04/PXD041592/Franck_Reanalysis.pdStudy) assigns every run to a group and a fraction. All 12 runs belong to the AR immunoprecipitation from INS-1 832/3 cells.

| Group in the study file | Fraction 1 | Fraction 2 | Fraction 3 | Fraction 4 |
|---|---|---|---|---|
| AR_V | 14 | 15 | 17 | 18 |
| AR_DHT | 20 | 21 | 23 | 24 |
| AR_DHT_GLP1 | 26 | 27 | 29 | 30 |

The protocol also names a rabbit IgG control. None of the deposited runs is assigned to it.

## What would unblock it
The submitters add the 12 Thermo files `Franck_Ingel_<number>.raw` to the deposit. With the map above an SDRF can then be written directly.
