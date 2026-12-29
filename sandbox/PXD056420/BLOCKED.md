# PXD056420: blocked

Reason: no public source says which genotype (Tsc2 knockout or wild type), chase time point or replicate each raw file is.

Unblock: the submitter provides a table mapping 20191001_HN_0060_SrCh_sample_01.raw to sample_40.raw to genotype, time point (0, 4, 8, 12 h) and biological replicate.

## What was checked

- PRIDE record (https://www.ebi.ac.uk/pride/archive/projects/PXD056420): pulse SILAC in mouse embryonic fibroblasts, time points 0, 4, 8 and 12 h, data processing compares Tsc2-/- with wild type. No per-file mapping.
- File list: 40 raw files named sample_01 to sample_40, plus 0060_SEARCH.zip. No sample table.
- 0060_SEARCH.zip (Spectronaut 13 setup, log and peptide export): every run has Condition "HN"; "Replicate" is just the sample number 1 to 40. The peptide export has no other sample annotation.
- Raw file headers (sample_01, sample_21, sample_40): file name, plate position and acquisition method, no genotype or time point seen.
- Related preprint (https://doi.org/10.1101/2024.09.27.615438): its full text and supplements were NOT read. Europe PMC returned errors and bioRxiv refused the requests (HTTP 429). No journal version was found in a Europe PMC search.

The run number does not establish genotype, time point or replicate, so no SDRF was built. Heavy/light ratios in the export were not used to infer time points.

## Technical notes for a later annotation

- The raw header of sample_01 names a Q Exactive HF-X (as does the protocol text); the PRIDE instrument field says Q Exactive HF.
- Data-independent acquisition, 48 MS2 windows. SILAC pulse (heavy Lys/Arg chased with light).
