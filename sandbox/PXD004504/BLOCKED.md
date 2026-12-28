# PXD004504: blocked

Reason: The paper reports two groups of 6 rats each and says that, after technical problems, 11 replicates of the control group and 10 of the diacetyl group were used. No public source says which of the 21 runs belongs to which animal, so biological replicates cannot be told apart from repeated injections or separate preparations. Acquisition names stored in the .baf headers carry a group letter, tray position and counter (for example PD_Tray01-E2_01 to _03), but no animal identifier; it is also not stated whether the runs from different dates and methods (including names with drsp, RDET_TRI_LYS and LISADO) belong to the reported analysis or are method trials.

Unblock: A table from the authors giving, for each of the 21 .baf files, the animal (1-12), the preparation and the injection number, and whether every file is part of the reported study.

## Metadata established so far (for a later annotation)

- Organism Rattus norvegicus (Wistar), male, 8-12 weeks, organism part lung (record and paper).
- Groups: PBS by gavage (file prefix PC, 11 runs) and diacetyl by gavage for 4 weeks (prefix PD, 10 runs). The paper gives 540 mg/kg/day, the PRIDE description 500 mg/kg/day.
- Label free, shotgun, DDA. Bruker micrOTOF-Q II (MS:1000704), as named in the paper, the protocol and the .baf headers; the PRIDE instrument field says micrOTOF II.
- Digestion: trypsin and Lys-C (paper). The reported search enzyme is trypsin with 2 missed cleavages.
- Modifications: carbamidomethyl C (fixed); oxidation M, acetyl K and R (variable, paper). The deposited peptide tables also report acetyl on H, so H was searched as well.
- No fractionation is described. Gradient 150 min (paper); the peak lists checked end near 130 min.

## Runs

| deposited file | acquisition name stored in the file header | acquisition method (three distinct method files, labelled A-C) |
|---|---|---|
| PC_1092.baf | pulmao-C_Tray02-A3_01_1092.d | A |
| PC_1097.baf | pulmao-C_Tray02-A3_01_1097.d | A |
| PC_1100.baf | Pulmao-C_drsp_Tray02-A5_01_1100.d | A |
| PC_1151.baf | 20131105_PC_LISA_RDET_TRI_LYS_Tray01-A1_01_1151.d | B |
| PC_1207.baf | 20131123_PC_Tray01-E4_01_1207.d | A |
| PC_1208.baf | 20131123_PC_Tray01-E4_02_1208.d | A |
| PC_1209.baf | 20131123_PC_Tray01-E4_03_1209.d | A |
| PC_1210.baf | 20131123_PC_Tray01-E5_01_1210.d | A |
| PC_1212.baf | 20131123_PC_Tray01-E5_03_1212.d | A |
| PC_1405.baf | LISADO_LET_PC_Tray01-D1_01_1405.d | C |
| PC_1407.baf | LISADO_LET_PC_Tray01-D1_01_1407.d | C |
| PD_1092.baf | Pulmao-T_Tray02-A4_01_1093.d | A |
| PD_1101.baf | Pulmao-D_drsp_Tray02-A6_01_1101.d | A |
| PD_1152.baf | 20131105_PD_LISA_RDET_TRI_LYS_Tray01-A2_01_1152.d | A |
| PD_1201.baf | 20131123_PD_Tray01-E2_01_1201.d | A |
| PD_1202.baf | 20131123_PD_Tray01-E2_02_1202.d | A |
| PD_1203.baf | 20131123_PD_Tray01-E2_03_1203.d | A |
| PD_1204.baf | 20131123_PD_Tray01-E3_01_1204.d | A |
| PD_1205.baf | 20131123_PD_Tray01-E3_02_1205.d | A |
| PD_1206.baf | 20131123_PD_Tray01-E3_03_1206.d | A |
| PD_1410.baf | LISADO_LET_PD_Tray01-D2_01_1410.d | C |
