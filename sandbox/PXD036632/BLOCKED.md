# PXD036632 - BLOCKED

**Project:** Proteomes of 46 metastatic pancreatic ductal adenocarcinomas from the PanGen study, KRAS wild type against KRAS mutant (Topham et al. 2022, PMID 36209277, PMC9547977). TMT, Orbitrap Eclipse, seven plexes.

## What the deposit contains
Checked in the PRIDE file list and in the directory https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/10/PXD036632/

- 77 `.mzML` files named `20210705_Eclipse_SS_EPPIC_PDAC_B{1-7}F{1-12}` (some with the suffix `_redo`)
- `protein.txt` with the columns `set_1_1` to `set_7_10`, that is 7 sets with 10 channels each
- no Thermo `.raw` file. The reporting summary says that the raw files were converted to mzML with ThermoRawFileParser.

## Why no SDRF is proposed
1. `comment[data file]` takes vendor raw files only, and the deposit has none.
2. There is no channel map. `protein.txt` numbers the channels, but does not name the patient, the TMT label or a reference channel. The paper text and the supplementary files of PMC9547977 were searched for one (Supplementary Information, Supplementary Data 1 to 7, Source Data, Reporting Summary). They use names such as `sample_53` and never mention a set or a channel. A row per channel would have to be invented.

## What would unblock it
- The original `.raw` files of all fractions, with a note on which `_redo` runs replace which first runs.
- The table plex and TMT channel -> patient sample (`sample_N`), including any reference or empty channel.

Supplementary Data 7 lists normalized PROX1 and VTCN1 protein values per `sample_N`. Matching them to the columns of `protein.txt` might recover the channel order, but this was not tried, and it would not replace the missing raw files.
