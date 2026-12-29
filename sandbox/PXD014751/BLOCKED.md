# PXD014751: blocked (plasma channel-to-sample map not established)

Rat CDAA NASH model, liver and plasma, TMT (PMID 31992752, doi:10.1038/s41598-020-58030-6).
16 liver samples in two TMT 8-plexes; 16 plasma samples in one TMT 6-plex and one TMT 10-plex;
8 high-pH fractions per plex; Orbitrap Fusion Lumos; 32 zip archives.

## What is established (liver)

The deposited Proteome Discoverer 2.1 `.msf` files carry a study definition with a factor `Diet`
(`normal` / `CDAA`) per quantification channel (table `AnalysisDefinition`):

| files | normal (CSAA) | CDAA |
|---|---|---|
| `20171221_NASH_01_fraktion_1..8.zip` | 126, 127N, 127C, 128N | 128C, 129N, 130C, 131 |
| `20171221_NASH_02_fraktion_1..8.zip` | 126, 127N, 128C, 129N | 129C, 130N, 130C, 131 |

## What is missing (plasma)

| files | plex | channels |
|---|---|---|
| `20180125_NASH_Plasma_Fraktion1..8.zip` | TMT 6-plex | 126-131 |
| `20180406_PlasmaProteomics_x04-x08_2ug_fraktion1..8.zip` | TMT 10-plex | 126-131 |

No source states which channel holds which animal or diet. The paper says only that healthy and
diseased animals were distributed equally between the plexes.

## Sources tried

- PRIDE record and file list: no sample sheet.
- Both plasma `.msf` files (read over HTTP range requests): the study definition lists the channels
  with no factor values and only default sample names.
- Paper full text (PMC6987209): no channel table.
- Supplementary files MOESM1-3 (PMC6987209): MOESM3 (Supplementary Table S3) has per-animal protein
  values with animal ids (CSAA901-908, CDAA1101-1108) for liver and plasma, but no channel labels.
  Liver columns omit animal 906. The paper states that 906_CSAA was removed as an outlier.

## What would unblock it

1. A channel-to-animal sheet for the two plasma plexes from the submitters (also gives the liver animal ids).
2. Or a maintainer decision to accept record linkage: match the per-animal plasma values of Supplementary
   Table S3 to the reporter intensities in the two plasma `.msf` files. This was not attempted, because the
   campaign rules do not allow a sample map derived from abundance values.

The column order of Table S3 and the `x04-x08` in the file name suggest an assignment, but neither states it.
