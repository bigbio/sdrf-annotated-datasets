# BLOCKED: PXD028303 - TMT channel map not documented

No SDRF is provided. The samples are known, but no source says which TMT channel holds which sample.

## What is known

- Ten raw files, `1.raw` to `10.raw`: one TMT 6-plex experiment. The labelled peptides were separated by high-pH reversed-phase chromatography. The embedded method is `TMT_6plex_60min_1.5ul.meth` on a Q Exactive HF-X.
- Six samples: PANC-1 cells without (`PANC1_1` to `PANC1_3`) and with 40 uM maslinic acid for 24 h (`MA_PANC1_1` to `MA_PANC1_3`).

## What was checked

| source | result |
|---|---|
| Paper (PMC8544341, doi:10.18632/aging.203623), full text | "labelled using a TMT reagent"; no channel is named |
| Supplementary Figures 1-2 (`aging-13-203623-s001.pdf`) | gel lanes C1-C3 and M1-M3, no channels |
| Supplementary Tables 1-3 (`-s002.xlsx`, `-s003.xlsx`, `-s004.xlsx`) | RNA and protein tables with sample names, no channels |
| PRIDE record, https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD028303 | no channel is named |
| https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/02/PXD028303/Protein_identification_list.xlsx and `Peptide_identification_list.xlsx` | columns `Abundances PANC1_1` ... `Abundances MA_PANC1_3`, no channels |
| Raw file headers (first 1.5 MB; readable in 9 of 10 files; the first 256 KB of the deposited `8.raw` are zero bytes, so its header is damaged) | file names 1 to 10 and vial positions, no sample or channel text |

The order of the abundance columns is not a map: the deposit lists PANC1 first, Supplementary Table 2 lists MA_PANC1 first.

## Unblock

The channel (126, 127, 128, 129, 130, 131) of each of the six samples, from the submitters.
Comparing the reporter ion intensities in the raw files with the deposited peptide abundances might recover the map. This was not tried, and the result would be inferred, not documented.
