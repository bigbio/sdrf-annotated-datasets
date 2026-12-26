# PXD004127 - BLOCKED (no SDRF built)

Reason: SP_RL_Rat3_03222013.raw cannot be assigned to a treatment. The paper reports three insulin and four
phenylephrine (PE) experiments; no per-experiment supplement table uses Rat3, and no source says what it is.
Its search (msf) shows heavy/medium ratios lower than those of the insulin runs (median of the Table S3 proteins
1.49, against 2.8-4.0); that is not a sample assignment.

Unblocks with: the authors (Liu et al., Mol Cell Proteomics 2016, doi 10.1074/mcp.M115.054312) stating what the
Rat3 run is (treatment and channel), or a curator deciding to leave it out of the SDRF.

Established for the other files (supplements from the PMC open-access bucket, PMC5054342)
- SILAC: Medium (Lys4/Arg6) = control or stimulus alone, Heavy (Lys8/Arg10) = treated. The methods do not say it;
  it follows from Table S3 "Insulin vs Ctrl" / "PE vs Ctrl" matching the searched Heavy/Medium ratios.
- Insulin vs control, experiments 1-3: Rat1, Rat2, ZnsvsCtrlpSILAC (peptide tables' Spectrum File).
- PE vs control: experiment 1 = PEvsCtrl_pSILAC, 2 = EP2_july24_repeat, 4 = EP4_july24. Experiment 3 = EP3_july24
  by elimination: the "PE exp 3" supplement table repeats the insulin exp 3 spectra, and Table S3 protein counts
  (n) agree with the searched ratios when EP3 is included.
- Rapamycin runs: the tables name raw files 12AUG14_Rui_cardiac_PE_C, E, D (Ins+Rapa 1-3) and PE_A, B, F
  (PE+Rapa 1-3); the deposit renames them Ins_Rapa_1, InsRapa_2-3, PERapa_1-3. The one-to-one rename must still be
  checked against the msf FileInfos or scan numbers of the deposited results.
