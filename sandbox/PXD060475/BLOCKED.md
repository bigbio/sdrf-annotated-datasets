# PXD060475 — blocked: irradiation state and cell line of samples A to D are not documented

No SDRF was written.

## What the deposit holds

[PRIDE PXD060475](https://www.ebi.ac.uk/pride/archive/projects/PXD060475): 60 Thermo RAW files (samples A to D, Rep1 to Rep3, gel bands FrA to FrE) and 5 mzIdentML files, one per band.
The file names carry only the letter codes A, B, C and D.

The paper (Shen et al., Nucleic Acids Res. 2025, [doi:10.1093/nar/gkaf983](https://doi.org/10.1093/nar/gkaf983), PMC12489472, Fig. 4A) describes four groups with n = 3:
Myc-Vector, Myc-STN1, Myc-Vector + 4 Gy, Myc-STN1 + 4 Gy; anti-Myc co-IP 30 min after irradiation.

## What is missing

1. **Which letter is which group.** No source pairs A, B, C or D with a construct and a radiation dose.
2. **The cell line.** The results text says MP2 (MIA PaCa-2) cells. The mzIdentML files are named `ASPC1_STN1_A.mzid` to `ASPC1_STN1_E.mzid` (AsPC-1). The PRIDE record says only "pancreatic cancer cells".

## What was checked

| source | result |
|---|---|
| PRIDE record and file list | no sample table, no description of A to D |
| headers and embedded methods of the 60 RAW files (first part of each file) | acquisition folder `20210806_141_0001_01A_STN1InGelDigest`; no sample description |
| the 5 mzIdentML files, e.g. <https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/10/PXD060475/ASPC1_STN1_B.mzid> | spectrum titles repeat the run names; no group names |
| article text and Fig. 4 | group names only, no letter codes |
| supplementary files of PMC12489472 (PDF, DOCX, Tables S1 to S4) | Table S3 and Table S4 use a third code, Group1 to Group4, without a key |

## What the data suggest (not used as a mapping)

- STN1 (Q9H668) spectra per sample, summed over the five mzIdentML files: A 2, B 235, C 1, D 198. B and D are therefore the Myc-STN1 samples, A and C the vector samples.
- Table S3 gives the group with the highest and the lowest mean for each protein. Spectral counts from the mzIdentML files agree best with A = Group1, B = Group2, C = Group3, D = Group4, but not cleanly: C is above A for 77 of 99 proteins with Group3 highest and Group1 lowest, and B is above D for 17 of 22 proteins with Group2 highest and Group4 lowest.
- Table S4 compares G2 with G1, G4 with G3 and G4 with G2. ATM, DICER1, CEP164 and CEP250 are highest in Group4 in Table S3 and highest in irradiated Myc-STN1 in Fig. 4C and 4D. This points to Group1 = vector, Group2 = STN1, Group3 = vector + IR, Group4 = STN1 + IR.

The likely key is A = vector, B = STN1, C = vector + 4 Gy, D = STN1 + 4 Gy. It rests on spectral counts and on the reading of an undocumented group code, so it is an inference and not a sample map. It does not settle the cell line.

## What would unblock it

A statement from the submitters: the group of samples A to D, and whether the cells were MIA PaCa-2 or AsPC-1.
The PRIDE text also says that each lane was divided into 4 fractions, while 5 bands per lane (FrA to FrE) are deposited.
