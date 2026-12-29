# PXD030260: blocked

Reason: no-sample-map. No public source found links the sample numbers 1-38 in the raw file names to the 12 patients or their sampling days.
Unblock: The submitter provides a table with one row per sample number (1-38) giving patient study ID and sampling day relative to the first IFN dose, and confirms that a given number denotes the same plasma sample in all three run series.

## What is known

- PRIDE PXD030260, Homo sapiens blood plasma, Ebola virus disease; Q Exactive.
- The deposit has 114 raw files in three series of 38: 20190401_Ebola_N, 20190913_AV_plasma_ebola_PCA_DIA_sample_N and 20190913_AV_plasma_ebola_PCA_DDA_sample_N.
- The paper (PMID 35446128, DOI 10.1128/mbio.00567-22, PMC9239184) reports 38 sequential samples from 12 patients. Table S1 (mbio.00567-22-s0006.xlsx) gives, per patient, number of samples (4, 5, 2, 6, 4, 3, 5, 4, 2, 1, 1, 1), age, sex, IFN doses and outcome.

## What was checked and did not give the mapping

- PRIDE record and file list: no sample table.
- PRIDE search outputs 20190401_EbolaPlasma_ProteinReport.xlsx and results_PCA_DIA_EBV.txt: columns are the numbers 1-38 (or raw file names with those numbers) only.
- Supplementary Text S1 and Tables S1-S4, and Figure 1: patient-level or group-level data only, no sample numbers. The supplementary figures S1-S4 are captioned as method, coverage and spectrum figures and were not opened.
- The first 256 KiB of two raw files (20190401_Ebola_38 and DIA sample_2): a well position, no patient identifier.

Patient order cannot be assumed from the per-patient sample counts. Without the mapping, individual, biological replicate, age, sex, outcome, IFN treatment and time point are unassignable for every file.

## Other observation

Supplementary Text S1 says 8 patients were treated with IFN beta-1a; the main text and Table S1 give 9.
