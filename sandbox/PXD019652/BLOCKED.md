Reason: duplicate. All 56 raw files (28 wiff/wiff.scan runs) of PXD019652 are also deposited in PXD026468 with identical size and checksum (two names differ by a doubled underscore: H2O__B2, 004__B2). The community repository already holds datasets/PXD026468/PXD026468.sdrf.tsv, which lists all 28 runs. A second SDRF would annotate the same acquisitions twice.
Unblock: A curator decides whether PXD019652 gets its own SDRF (a subset of PXD026468) or is recorded as a duplicate; any correction of the VPA rows belongs in the PXD026468 SDRF.

Sources checked
- PRIDE records and full file lists of PXD019652 and PXD026468: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD019652 , https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD026468
- MethodsX 2020 paper (PMC7508989) and its supplement mmc1.docx; Sci Rep 2022 paper (PMC8786925), which cites PXD026468 and includes the VPA validation.
- Deposited search output F005384 (mzid): Arg-C, 1 missed cleavage, 10 ppm / 50 ppm, fixed propionyl (K, peptide N-term).
- The existing community SDRF for PXD026468 (file list and column values of its VPA rows only).

Observations on the existing PXD026468 SDRF, for the curator (not changed here)
- The LDC_SV_VPA_DDA_BH_1-3 rows are Homo sapiens embryonic stem cell. By run name, and the MethodsX statement that three bovine histone standards were run with the batch, they are probably Bos taurus standards (inferred).
- It has no column for VPA concentration; its factor value is organism part.
- The VPA rows of concentration and H2O groups all carry biological replicate 1, although the run names end in A-D and the MethodsX paper states quadruplicates.
- What the QC_1-3 runs contain was not established here.
