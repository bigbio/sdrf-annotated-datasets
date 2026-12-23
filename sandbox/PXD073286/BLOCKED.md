# PXD073286 — blocked: no map from run number to dose group

No SDRF was written.

## What the deposit holds

[PRIDE PXD073286](https://www.ebi.ac.uk/pride/archive/projects/PXD073286): 56 Waters RAW archives and 54 PLGS protein tables.
The names are `<date>_MAIKO_R<1-3>_<1-18>`: numbers 1 to 18, each in the series R1, R2 and R3, plus two extra runs (`2024FEV02_MAIKO_R3_3` and `2024FEV02_MAIKO_R3_4`).

The paper (Trevizol et al., Metabolites 2026, [doi:10.3390/metabo16070470](https://doi.org/10.3390/metabo16070470), PMC13413545) describes pancreas from 18 male C57BL/6J mice, n = 6 per group: control, 50 mg/kg/day and 125 mg/kg/day 8:2 FTOH by oral gavage for 90 days.

## What is missing

1. **Which of the numbers 1 to 18 belongs to which dose group.** The count fits 3 x 6 mice, but no source gives the order. Numbers 1 to 6 = control would be a guess.
2. **The meaning of R1, R2 and R3.** Repeated injections are likely, because number *n* has the same plate position in all three series (for example number 10 is always 1:D,2), but no source says so.
3. **The status of the two extra runs** (R3_3 and R3_4 of 4 February 2024). They were acquired again on 6 February; they have no PLGS table.

## What was checked

| source | result |
|---|---|
| PRIDE record and file list | no sample table |
| `_HEADER.TXT` in all 56 RAW archives | `Sample Description` is "PANCREAS" in every run; `SampleID`, `Conditions`, `User Name` and `Submitter` are empty |
| PLGS tables, e.g. <https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/09/PXD073286/2024FEV02_MAIKO_R1_1_IA_final_protein.csv> (2 of 54 opened) | protein columns only, no sample or group name |
| article text | group sizes and doses, no sample numbers |
| supplementary PDF of PMC13413545 | Tables S1 to S4: primers and lists of regulated proteins per dose; no sample numbers |

## What would unblock it

A list from the submitters with the dose group of numbers 1 to 18, the meaning of R1 to R3, and whether the two runs of 4 February should be excluded.
