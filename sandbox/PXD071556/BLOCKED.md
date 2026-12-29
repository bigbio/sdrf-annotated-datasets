# PXD071556: BLOCKED

Reason: replicates-unknown. Table S1 (Summary sheet) gives replicates as 'protein preparations, labeling campaigns per preparation, experiments per campaign': ErbB3 AMP-PNP-Mg2+, bosutinib and compound-2 3,1,3; gefitinib and dasatinib 1,1,3; unliganded 1,2,3; EphA10 and EphB6 1,2,3 per ligand. No source assigns any run or date to a protein preparation or campaign, so ErbB3 source names (one per preparation) cannot be set. File names, PRIDE record and sampled raw headers carry no preparation identifier. Counts also do not match the deposit: ErbB3 bosutinib has four dated run sets (20210704, 20211231, 20220102, 20220105) for three preparations; the ligand-free-named 20210704_ErbB3_TFA_<time> runs have no stated state (unliganded or AMP-PNP-Mg2+). EphA10 and EphB6 runs named ATP (20220302, 20220315) have no stated ligand (the paper reports AMP-PNP, not ATP), and EphB6 20220302_EphB6_s10 runs without a ligand name match no reported condition.

Unblock: Submitter provides a run table giving, for every deposited run, the protein preparation, labeling campaign, ligand state, labeling time and technical replicate, including the 20210704 plain, ATP and EphB6 s10 runs and the fourth bosutinib set.

## What was checked

- PRIDE record and file list (448 zipped Waters raw files, 18 peptide CSVs).
- Paper (Sheetz et al., Structure 2026, doi:10.1016/j.str.2026.08.013), Figures S1-S11 text, and Table S1.
- _HEADER.TXT of five runs (no sample or preparation fields filled; one run named 10sec has the condition string 'TimePoint 0 seconds').
- Study: HDX-MS of recombinant human ErbB3, EphA10 and EphB6 intracellular regions made in Sf9 cells, Waters Synapt G2-Si, HDMSe.
