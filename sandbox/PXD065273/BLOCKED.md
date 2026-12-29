# PXD065273: BLOCKED

No SDRF was built (163 raw files).

**Reason:** No source assigns a cell line, knockout clone, treatment, time point or replicate to the TMT channels of any set, and no source says which experiment any run group holds.

**Unblock:** The submitters provide, for every run group below, the experiment it holds, the labelling reagent and a channel-to-sample table (cell line or clone, subunit knocked out, compound, dose, time, biological replicate), and say what the Req164 runs are.

## Run groups (raw files in the PRIDE list)

| run group | runs | premix runs | deposited Proteome Discoverer study: channels of its quantification method |
|---|---|---|---|
| iLab12-KL-Downs | 24 | 1 | 11 (126-131C); the premix study file downloaded empty |
| iLab192-KL-Downs | 24 | 1 | 11 (126-131C) |
| Req281-KL-Downs | 24 | 1 | 18 (126-135N) |
| iLab20240214-KL-Downs_CH-ATPase | 12 | 0 | 18 (126-135N) |
| iLAB132-KL-Downs-Chromatin-RPE1 | 12 | 0 | 18 (126-135N) |
| iLAB191-KL-Downs_Chromatin | 12 | 0 | 10 (126-131) |
| Req92-KL-Downs-LMS1_Chromatin | 8 | 0 | 10 (126-131) |
| Req92-KL-Downs-LMS1_MS3_Chromatin | 8 | 0 | 10 (126-131) |
| Req92-KL-Downs-LMS1_MS2_Chromatin | 4 | 0 | none deposited |
| Req328-PZV-Downs_CH | 12 | 0 | none deposited |
| Req164-KL-Downs (rep01-rep18) | 18 | 0 | none deposited |
| HeLa 50 ng runs (20240305, 20240307) | 2 | 0 | none deposited |

In the study files that could be read, samples are named only after the channel, are all of type "Sample", and no study factor is defined. The deposited protein tables likewise label every abundance column "Sample".

## What was checked (2026-12-29)

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD065273 and /files/all. The protocols name TMT11plex and TMTpro but give no sample layout.
- All .pdStudy files and *_Proteins.txt tables in the deposit. The .msf, .pdResult and view files (up to 46 GB) and the raw headers were not opened.
- Article: Lane et al., PMID 43127792, PMC13830018, https://doi.org/10.1093/nar/gkag1309 (Methods, legends, Data availability).
- Its supplementary PDF and Supplementary File 2 (xlsx), from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13830018/supplementaryFiles. They give per-knockout summaries, not channels.
- Mendeley Data https://doi.org/10.17632/vw24sst2kv.2: folder and file listing, and the headings of the Figure2-5 workbooks. No channel table was found. Images and presentations were not opened.
- GEO GSE308091, listed by PRIDE, is an ATAC-seq series of a different article (PMID 42002776).

## Related

The article places the ARID1A knockout data in PXD063556 and the PBRM1 whole-proteome data in PXD043209. Both are in the sandbox for lack of a channel map.
