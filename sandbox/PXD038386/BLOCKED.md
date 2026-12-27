# PXD038386: BLOCKED (TMT channel-to-sample map not available)

## Reason
The deposit is a TMT11plex experiment (global proteome, 24 fractions; IMAC phosphoproteome,
12 fractions). No source that could be read says which sample is in which reporter channel.
The sample count per condition, the replicate numbering and the cell line in each channel
(RPE-1 CDK5-as or CDK5-dTAG) are also not established. No SDRF was written.

## Sources checked
- PRIDE project record (PXD038386) and full file list: 36 raw files and 2 MaxQuant zips; no
  design or sample sheet.
- MaxQuant `summary.txt` and `parameters.txt` of both zips: no experiment or channel names.
- `proteinGroups.txt` of the IMAC zip: reporter columns are numbered 1-11 only. All 11 carry
  signal, which does not identify the samples.
- Paper (PMID 39232161, PMC12307448, author manuscript text through NCBI efetch): names the
  TMT11plex kit, but gives no channel assignment.
- Supplements not read: Europe PMC supplementaryFiles answers that the article is not open
  access; the PMC file link returned an HTML page instead of the file; nature.com and
  static-content.springer.com returned HTTP 503. These refusals were not worked around.
- figshare search: no paper supplement found. A related Purdue thesis (figshare 25676127) has
  no match for TMT, channel or the accession.
- `sdrf-tools channel-evidence`: did not run to completion (Europe PMC HTTP 500).

## What would unblock it
A table of TMT11 channel (126 to 131C) to sample (cell line, treatment DMSO / 1NM-PP1 /
dTAG-13, biological replicate, any pooled reference or empty channel), and whether the global
and IMAC fractions come from the same plex. Sources: the authors, or Supplementary Table 1 of
the paper if its column headers carry channel labels (not verified).

## Facts established for a later annotation
- Organism Homo sapiens; cell line hTERT RPE-1 derivatives; mitotic shake-off 50 minutes after
  release from RO-3306 (paper Methods; the figure legend says 60 minutes).
- Files: `XZ061421_061621_GLBL_Fxn_01..24.raw` (global), `..._IMAC_Fxn_01..12.raw` (phospho).
  Global and phospho are separate analyses.
- Instrument: Orbitrap Eclipse with FAIMS (CV -40, -60, -80), from the headers of GLBL_Fxn_01
  and IMAC_Fxn_01 and the paper. PRIDE lists Orbitrap Fusion, which
  the header contradicts.
- Label TMT11plex (paper); acquisition method file is named TMT10Plex_MS2_140min (GLBL_Fxn_01
  header), and the paper states a 150 minute gradient. MS2 reporter quantification.
- Digestion: Lys-C then trypsin (paper); search used Trypsin, up to 2 missed cleavages.
- Search (MaxQuant 1.6.17.0): fixed Carbamidomethyl (C); variable Oxidation (M), plus
  Phospho (STY) for IMAC only; FTMS MS/MS tolerance 20 ppm. Alkylation with iodoacetamide.
