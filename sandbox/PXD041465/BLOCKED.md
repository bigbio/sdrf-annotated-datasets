# PXD041465: BLOCKED (not mass-spectrometry proteomics)

## Reason
The dataset is metabolomics (urine) and lipidomics (liver) of mice, acquired by LC-QTOF. It holds no proteomics data, so no SDRF-Proteomics file is produced.

## Evidence
- PRIDE record (https://www.ebi.ac.uk/pride/archive/projects/PXD041465): "Mouse livers were analyzed by lipidomics and urine by metabolomics". The sample preparation is solvent extraction of urine and liver lipids, with no protein digestion. The processing is Mass Profinder and Mass Profiler Professional, with no sequence database search. The archive's experiment type "Shotgun proteomics" contradicts its own protocol text.
- Search_result.zip: three feature tables only (Urine-positive.csv, Urine-negative.csv, lipidomic-liver.csv), keyed by compound mass and retention time. No peptides or proteins.
- Raw_data.zip (file listing only): 185 Agilent .d run folders under LC-MS/ (79 Urine-ESI+, 78 Urine-ESI-, 28 lipidomic-liver).
- Publication: PMID 37232578, DOI 10.1021/acs.jproteome.3c00093. The abstract describes liver lipidomics, urine metabolomics and gut microbiota phylum analysis. Full text was not open in Europe PMC.

## What would unblock it
Nothing for SDRF-Proteomics. Only a separate proteomics raw data deposit for this study would change the outcome, and none is indicated.
