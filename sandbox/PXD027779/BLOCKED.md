# PXD027779: proteome runs blocked (run-to-clone map not public)

PXD027779 holds 50 raw files from Mtor-proficient (WT) and Mtor-deficient (KO) clones of the murine pancreatic cancer cell line PPT4-ZH363-Mtor deltaE3/lox (PMID 35253411).

- The 25 phosphoproteome runs name genotype, clone and replicate in the file name. They are annotated in `PXD027779-phospho.sdrf.tsv`.
- The 25 proteome runs (`20200908_SK_SA_50MM_num19.raw` to `20200912_SK_SA_50MM_num20_repeat.raw`) carry only sample numbers. They are blocked.

**What is missing.** A table that links `num01` to `num28` to clone and replicate.

**What was checked**
- [experimentalDesign_proteome.txt](https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/05/PXD027779/experimentalDesign_proteome.txt) and [summary_proteome.txt](https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/05/PXD027779/summary_proteome.txt): only numeric experiments (1 to 25) and seven numeric group codes (1, 10, 20, 30, 40, 50, 60).
- [proteinGroups.txt](https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/05/PXD027779/proteinGroups.txt): the sample columns have the same numbers.
- Headers of all 25 raw files: no sample name or comment, only vial positions.
- [Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9017755/), Supplementary Methods and Figures (docx) and Supplementary Table S1 (xlsx): no sample numbers.

**Why the group codes cannot be used.** `experimentalDesign_phospho.txt` uses the same seven codes, there with clone names. The codes do not mean the same clones in both files. Code 1 is clone KO 132 in the phospho file, with 2 runs. In the proteome file code 1 has 4 runs, but the supplement says that replicates 3 and 4 of clone 132 were left out of both data sets. The code with 2 runs in the proteome file is 60, which is clone WT 4 in the phospho file. Matching the other codes by run counts or order would be a guess.

**Also open.** `20200908_SK_SA_50MM_num20.raw` is not in the MaxQuant design; `20200912_SK_SA_50MM_num20_repeat.raw` is used there.

**Already verified for a later SDRF**
- Instrument Q Exactive HF-X in all 25 headers (PRIDE says Q Exactive HF); DDA, top 15, 27 NCE, MS1 300-1650 m/z.
- Label free, one run per sample; TCEP, chloroacetamide, Lys-C and trypsin.
- Search: Trypsin/P; Carbamidomethyl (C) fixed; Oxidation (M) and Acetyl (Protein N-term) variable.

**To unblock:** a table from the authors with clone and replicate for each `num` file.
