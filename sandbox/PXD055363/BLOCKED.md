# PXD055363 - BLOCKED

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD055363
- Paper: PMC12073402, PMID 40363807, doi:10.3390/molecules30092001

BLOCKED: the TMTpro 18-plex channel-to-sample map is not deposited or published. No SDRF is provided.

## What the deposit contains

- 24 Thermo RAW files (Orbitrap Eclipse): 12 basic pH reversed-phase fractions of one TMTpro 18-plex, measured as
  total proteome (`PANC1_18plex_TotalProteomics_Eclipse_F1-F12.raw`) and after Fe(III)-NTA IMAC phosphopeptide
  enrichment (`PANC1_18plex_Phospho_Eclipse_F1-F12.raw`).
- 2 Proteome Discoverer 2.5 results (`.pdResult`, 17 and 18 GB).
- Design in the paper: PANC-1 cells, compound 51-106 at 10, 5, 2.5, 1.25, 0.625 and 0 uM (0.1% DMSO) for 2 h, in triplicate.
  Six conditions in triplicate fit the 18 channels, but this is only a matching count.

## Why it is blocked

No source says which channel (126 to 135N) holds which dose or replicate. Checked:

| Source | Result |
|---|---|
| PRIDE record and file list | "TMT 18-plex reagents as per the manufacturer's instructions"; no sample sheet |
| `PANC1_18plex_TotalProteomics_Eclipse_12F.pdResult` (HTTP range reads: tables StudyInformation, AnalysisDefinition, WorkflowInputFiles, Workflows) | all 18 channels are named only `PANC1_18plex_TotalProteomics_Eclipse_12F - [126]` to `[135N]`; sample type "Sample" for all; factor values, sample groups and ratios are empty |
| `PANC1_18plex_Phospho_Eclipse_12F.pdResult` (same tables) | the same: channel names only, no groups, no ratios |
| Raw file headers (first 1.5 MB of each of the 24 files) | file name, vial position and instrument method only |
| Paper, section 3.7 and Figure 4 | doses and triplicates; no channel assignment; the heat map shows fold changes per dose |
| Supplement (`molecules-3571308-supplementary.pdf`, 25 pages) | Figure S3 shows fold changes per dose; the tables are KiNativ data of another experiment; no channel assignment |

URLs:

- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055363/PANC1_18plex_TotalProteomics_Eclipse_12F.pdResult
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD055363/PANC1_18plex_Phospho_Eclipse_12F.pdResult
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD055363/files/all
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12073402/supplementaryFiles
- https://www.mdpi.com/article/10.3390/molecules30092001/s1

The reporter intensities were not used to infer the doses: that would be a guess, not a documented map.

## What would unblock it

A table from the authors with 18 rows: TMTpro channel, 51-106 concentration (or DMSO), replicate number.
