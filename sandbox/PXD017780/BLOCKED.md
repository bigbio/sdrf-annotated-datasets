# PXD017780 blocked

Reason: replicates-unknown (sample map incomplete for 5 of the 9 raw files)

Unblock: the submitter (or the Viruses 2020, 12(3):308 authors) states, per deposited raw archive, the virus isolate, host plant and biological sample/replicate identity.

## What is established
Nine raw archives (RAR of SCIEX .wiff) are deposited. The run-to-search mapping is confirmed from the deposited MGF TITLE lines and mzid SpectraData locations:
- 5BD_PPersica_1/2/3 = 5BD_fosfo_29sep17, CP_Prunus_8-11-17, CP_Prunus_12-1-18 (PPV-5'BD-GFP, R-CP, from Prunus persica)
- BOR3_1/2/3 = BOR3_fosfo, 4_BOR3_fosfo_26may17, BOR3_fosfo_29sep17 (PPV-BOR-3, strain Rec)
- SwCM_1/2 = SwCM_fosfo_29sep17, SwCM_CP_28-3-18 (chimera PPV-CPSwCM-R, N. benthamiana, "two replicas")
- WT_AThaliana = 1_WT_fosfo_26may17
Search settings (Mascot 2.6.1 and PEAKS 7.5; TripleTOF 5600; Lys-C/trypsin digest, searched with no enzyme restriction; fixed carbamidomethyl C; variable Oxidation M, Phospho S/T/Y, HexNAc S/T, and Deamidated in most files) are recoverable from the mzid files.

## What is not established
1. WT_AThaliana: no Arabidopsis thaliana LC-MS/MS sample is described in the paper, its supplement or the PRIDE record. Virus isolate and what "WT" refers to are unknown.
2. BOR3_1/2/3: the paper says two virion samples came from N. clevelandii and a third from N. benthamiana, but not which raw archive is which. Host differs between samples.
3. 5BD_PPersica_1/2/3: Table S3 states the Prunus phosphomapping comes from "two biological replicates", but three raw runs are deposited. Which two are the replicates, and what the third is, is not stated.
4. Nothing links the run suffixes to biological replicate numbers; run suffixes do not establish biological replicates.
A file-level SDRF would need host, isolate and replicate values that the evidence does not give, so none were written.
