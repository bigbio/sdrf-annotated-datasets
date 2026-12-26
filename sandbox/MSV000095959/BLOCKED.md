# BLOCKED: MSV000095959

8 timsTOF Pro 2 TIMS-DDA runs (label-free) of mouse liver, hepatocyte-specific HAF (Sart1) knockout tumors vs control livers.
Run-to-group conflict between two deposited files:
- metadata/Meta_File_experimentalDesignTemplate.txt: pep-1,2 = HAF-KD_Liver_1,2; pep-3,4 = WT_Liver_1,2; pep-5 = HAF-KD_Liver_3; pep-6,7 = WT_Liver_3,4; pep-8 = HAF-KD_Liver_4.
- search/...MQ-Andromeda_summary.txt (Experiment column): pep-1..4 = Ethan_Koh_WT_Liver_1..4; pep-5..8 = Ethan_Koh_HAF-KD_Liver_1..4.
The paper (10.1097/HEP.0000000000001070) states 4 hepS-/- tumors vs 5 controls, but only 8 runs are deposited, so it does not settle the order. No group was assigned from abundances.
Unblock: the authors confirm which of the two maps is correct.
Other facts: male 18-month-old mice (paper); Lys-C + trypsin, TCEP, chloroacetamide (supplement s001); MaxQuant 2.2.0.0, Carbamidomethyl (C) fixed, Oxidation (M) and protein N-term Acetyl variable.
