# PXD006247: blocked

Reason: no-sample-map - 25 mzXML runs carry a bait gene name and a locus tag that point to different proteins, and no public source says which one was purified: yajG with b3404 (the paper's Table S1 gives b3404 as envZ): 6 runs; yodA with b1901 (the paper's Table S1 gives b1901 as araF): 3 runs; cydD with b0878 (the paper's Table S1 gives b0878 as macA): 3 runs; cydA with b0886 (the paper's Table S1 gives b0886 as cydC): 2 runs; cusS with b0572 (the paper's Table S1 gives b0572 as cusC): 1 runs; bcsG with b0577 (the paper's Table S1 gives b0577 as ybdG): 3 runs; slt with b1193 (the paper's Table S1 gives b1193 as emtA): 6 runs; yjjP with b4363 (the paper's Table S1 gives b4363 as yjjB): 1 runs. PRIDE has no sample table and the supplement has no run-level table; the other runs are identified only by their file names.

Reason: replicates-unknown - 658 of 1944 locus-tag and detergent combinations have more than one run. The supplementary notes say some baits have at least two biological replicates per detergent but not which runs, and the file-name tokens (for example 2FA, Newbuffer, AH_X, AmH, trailing numbers) are not defined.

Unblock: A run-level sample sheet giving for every run the bait (gene and locus tag), detergent, purification method and elution, including the runs with conflicting names. Also: The biological replicate, technical replicate and purification or elution condition of every run.

## Runs with conflicting names

- `HG120306_ORBI_ECMP1235_b3404_yajG_C12E8_2FA_1.mzXML`
- `HG120306_ORBI_ECMP1235_b3404_yajG_C12E8_Newbuffer_2.mzXML`
- `HG120306_ORBI_ECMP1236_b3404_yajG_DDM_2FA_3.mzXML`
- `HG120306_ORBI_ECMP1236_b3404_yajG_DDM_Newbuffer_4.mzXML`
- `HG120306_ORBI_ECMP1237_b3404_yajG_TRITON_2FA_5.mzXML`
- `HG120306_ORBI_ECMP1237_b3404_yajG_TRITON_Newbuffer_6.mzXML`
- `HG120412_ORBI_ECMP1352_b1901_yodA_C12E8_Newbuffer_37.mzXML`
- `HG120412_ORBI_ECMP1353_b1901_yodA_DDM_Newbuffer_38.mzXML`
- `HG120412_ORBI_ECMP1354_b1901_yodA_TRITON_Newbuffer_39.mzXML`
- `GR120803_ORBI_ECMP1562_b0878_cydD_C12E8_Newbuffer_40.mzXML`
- `GR120803_ORBI_ECMP1563_b0878_cydD_DDM_Newbuffer_41.mzXML`
- `GR120803_ORBI_ECMP1564_b0878_cydD_TRITON_Newbuffer_42.mzXML`
- `HG110721_ORBI_ECMP425_b0886_cydA_C12E8_2FA.mzXML`
- `HG110721_ORBI_ECMP425_b0886_cydA_C12E8_Newbuffer1.mzXML`
- `HG131018_ORBI_ECMP2649_b0572_cusS_DDM_AmH_26.mzXML`
- `GR120705_ORBI_ECMP1523_b0577_bcsG_C12E8_Newbuffer_1.mzXML`
- `GR120705_ORBI_ECMP1524_b0577_bcsG_DDM_Newbuffer_2.mzXML`
- `GR120705_ORBI_ECMP1525_b0577_bcsG_TRITON_Newbuffer_3.mzXML`
- `HG110707_ORBI_ECMP780_b1193_slt_C12E8_2FA.mzXML`
- `HG110707_ORBI_ECMP780_b1193_slt_C12E8_Newbuffer.mzXML`
- `HG110707_ORBI_ECMP781_b1193_slt_DDM_2FA.mzXML`
- `HG110707_ORBI_ECMP781_b1193_slt_DDM_Newbuffer.mzXML`
- `HG110707_ORBI_ECMP782_b1193_slt_TRITON_2FA.mzXML`
- `HG110707_ORBI_ECMP782_b1193_slt_TRITON_Newbuffer.mzXML`
- `CS_130704_ORBI_EMCP2265_b4363_yjjP_DDM_AmH_X_15.mzXML`

## Public sources checked

- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD006247 and https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD006247/files/all (2877 mzXML runs, with peak lists, SEQUEST output and mzid files; no sample sheet)
- Babu et al. 2018, Nat Biotechnol, PMID 29176613, PMC5922438: supplementary notes and Tables S1-S5 (BioStudies S-EPMC5922438)
- The head of one mzXML and one mzid file (they repeat the file name only)
