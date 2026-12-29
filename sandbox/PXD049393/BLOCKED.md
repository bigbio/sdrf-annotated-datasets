# PXD049393 - blocked

SpyMask bispecific binders; intact-protein LC-MS of purified recombinant proteins (PMID 38493197, PMC10944524, https://doi.org/10.1038/s41467-024-46599-9).

**Reason:** No SDRF can tie each sample to its own deposited data file. Of 32 proteins listed in results.csv, 18 were run on the Agilent RapidFire Q-TOF and are spread over six sequence1.d archives. Each archive is one continuous acquisition whose sample record says only "sequence1", position A1; no injection order or RapidFire log is deposited, so a sample cannot be located within its file. The other 14 (Waters Xevo G2-S) each have a named .raw folder, but all 14 are inside the single archive waters-mass-spec.zip, which is the only deposited file name.

**Unblock:** The submitters provide (1) the RapidFire injection table or per-injection split files giving, for each of the 18 samples, the .d file and injection, and confirm the dates in results.csv; (2) the Waters .raw folders as separate deposited files, or curators accept archive member names in comment[data file].

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD049393 (9 files: six *_sequence1.d.zip, waters-mass-spec.zip, results.csv, protein_sequences.txt).
- results.csv (https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/03/PXD049393/results.csv): protein, instrument, acquisition name, expected and observed mass.
- ZIP central directories of all seven archives, read by range requests. Agilent members sample_info.xml and Worklist.xml; Waters _HEADER.TXT members.
- Paper full text and supplementary files (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10944524/supplementaryFiles): the Methods give one acquisition per sample but no injection order. The sheet names of the Source Data workbook are figure panels; no run table was seen there.

## Discrepancies between results.csv and the deposit (Agilent)

| results.csv acquisition | deposited archive (acquisition time in file) | samples |
|---|---|---|
| 2022_01_19 | 2022-01-19 (2022-01-19) | Masked SpyCatcher003, DoubleCatcher, DoubleCatcher H-Lock |
| 2023_01_03 | none with that date; possibly 2023-03-01 (day/month order) | alpha-Lock reduced, AffiHER2-SpyTag |
| 2022_05_12 | 2022-05-13 (2022-05-12) | MBP-SuperTEV, MBPx-MBPx-SpyTag003 |
| 2022_07_07 | 2022-07-07 (2022-07-07) | alpha-Lock oxidised, Tras, MF3958, H2-18, 39S, nanoHER2 |
| 2022_07_12 | none with that date; possibly 2023-07-12 | beta-, delta-, epsilon-Lock, Tras NoLink |
| 2022_09-12 | none with that date; possibly 2023-09-12 (2023-09-13) | SpyTag-(AffiHER2)x3 |

The paper states SpyTag-(AffiHER2)3 was analysed on the Waters instrument, while results.csv assigns it to RapidFire. The paper reports 33 runs; results.csv lists 32 proteins.

## Waters mapping (explicit, for a later annotation)

All folders are inside waters-mass-spec.zip. "affiHER2" etc. give the N- then C-terminal binder on DoubleCatcher.

| .raw folder | acquired name | date |
|---|---|---|
| DoubleCatcher_γ-Lock | MH-Claudia-gammaLock-T7-ox | 03-Nov-2023 |
| Pert-SpyTag003 | MH-Pertuzumab_H-L | 20-Nov-2023 |
| DoubleCatcher-affiHER2-nanoHER2 | MH-affi-nano | 03-Nov-2023 |
| DoubleCatcher-affiHER2-Tras_NoLink | MH-affi-FabNL_old | 27-Nov-2023 |
| DoubleCatcher-Tras_NoLink-affiHER2 | MH-FabNL-affi_old | 27-Nov-2023 |
| DoubleCatcher-Tras_NoLink-nanoHER2 | MH-FabNL-nano_old | 27-Nov-2023 |
| DoubleCatcher-nanoHER2-Tras_NoLink | MH-nano-FabNL_new | 27-Nov-2023 |
| DoubleCatcher-nanoHER2-affiHER2 | MH-nano-affi_GL | 22-Nov-2023 |
| DoubleCatcher_H-Lock-nanoHER2-affiHER2 | MH-nano-affi_HL | 22-Nov-2023 |
| DoubleCatcher_⍺-Lock-nanoHER2-affiHER2 | MH-nano-affi_alpha | 22-Nov-2023 |
| DoubleCatcher_β-Lock-nanoHER2-affiHER2 | MH-nano-affi_beta | 22-Nov-2023 |
| DoubleCatcher_γ-Lock-nanoHER2-affiHER2 | MH-nano-affi_gamma | 22-Nov-2023 |
| DoubleCatcher_δ-Lock-nanoHER2-affiHER2 | MH-nano-affi_delta | 22-Nov-2023 |
| DoubleCatcher_ε-Lock-nanoHER2-affiHER2 | MH-nano-affi_epsilon | 22-Nov-2023 |
