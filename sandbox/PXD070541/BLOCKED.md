# PXD070541 - BLOCKED (no raw MS data in the deposit)

Dataset: "Salivary proteomics and metabolic responses to resistance training with and without blood flow restriction in young adults" (PRIDE; human saliva; label-free; Waters Xevo G2 Q-Tof with nanoACQUITY; searched with PLGS).

Reason: files-missing. The deposit holds two files only: Arquivos_Leitura.zip (listed as RAW) and arquivos_search_final_protein.zip (SEARCH). The archive listing of Arquivos_Leitura.zip shows PLGS outputs (peptide and fragment CSV tables, log text, workflow XML and binary) and macOS metadata, not the Waters .raw acquisitions. The logs name the acquisitions (2023OUT26_KARINA_R2_*.raw), and none of them is deposited, so comment[data file] has no valid value.
Unblock: The submitter adds the Waters .raw folders (zipped one per run) named in the PLGS logs to PRIDE.

## What is established
- Organism Homo sapiens; organism part saliva (PRIDE; paper abstract).
- Design: 10 participants, stimulated saliva before and immediately after two sessions (high-load training; low-load training with blood flow restriction) (PRIDE description; PMID 41453684 abstract).
- PLGS logs: instrument model XEVO-G2QTOF; trypsin, 1 missed cleavage; fixed Carbamidomethyl (C); variable Oxidation (M); mass tolerances set automatically from resolution (one log: precursor 5.4 ppm, product 13.5 ppm). Enzyme, missed cleavages and modification names agree across the 39 logs.
- PRIDE protocol: DTT reduction, iodoacetamide, trypsin, 70 min gradient.

## Run to sample map from the PLGS logs (39 runs)
Run number = N in 2023OUT26_KARINA_R2_N.raw.

| Participant | Before RT High | After RT High | Before BFR Low | After BFR Low |
|---|---|---|---|---|
| 01 | 1 | 11 | 21 | 31 |
| 02 | 2 | 12 | 22 | 32 |
| 03 | 3 | 13 | 23 | 33 |
| 04 | 4 | 14 | 24 | 34 |
| 05 | 5 | 15 | 25 | 35 |
| 06 | 6 | 16 | 26 | 36 |
| 07 | 7 | 17 | 27 | not deposited |
| 08 | 8 | 18 | 28 | 38 |
| 09 | 9 | 19 | 29 | 39 |
| 10 | 10 | 20 | 30 | 40 |

## Other points for a later annotation
- No output for participant 07 after BFR Low (run 37 by the numbering pattern, an inference).
- The participant 01 before BFR Low files are named "BFR LowIA"; the meaning is not stated.
- The logs give the sample description "REPET" and some raw paths include a folder "KARINA_CAROL_REPET"; whether these are repeat injections is not stated. PRIDE says all samples were analysed once.
- Age and sex were not found in the PRIDE record or the abstract; the full paper is closed access.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD070541
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/12/PXD070541/
- PMID 41453684, https://doi.org/10.1016/j.jprot.2025.105587

No SDRF or provenance record was produced.
