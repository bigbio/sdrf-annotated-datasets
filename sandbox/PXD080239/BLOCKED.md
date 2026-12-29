# PXD080239 - BLOCKED

**Project:** Extensive proteomic approach to assess protein alterations in human hepatoma Huh7 cells infected with West Nile virus
(Shaba et al., Int J Mol Sci 2026;27:9387, doi:10.3390/ijms27209387).

## What the deposit contains
- 214 files: 107 Mascot PMF result XML files and 107 archives of MALDI-TOF/TOF peak lists (flexAnalysis `pklist` XML, e.g. `1_peaklist.zip`; one archive is named `118_eaklist.zip`).
  PRIDE classifies the peak-list archives as RAW.
- No raw instrument data (no Bruker fid/acqus folders, no .raw, .d or .mzML).
- Only the top-down (2DE spot) part of the study. The LC-MS/MS label-free part is cited by the paper as PXD080593.

## Why no SDRF is proposed
- `comment[data file]` may only name raw files, and there are none: peak lists are processed data.
- Each file is one excised 2DE spot (a protein species), not a biological sample. Spots were cut from preparative gels
  of both control and infected cells; which gel and replicate each spot came from was not established from the sources read
  (PRIDE record, file list, article text; the supplementary tables were listed but not parsed).

## Sources tried
- PRIDE project record and full file list; two peak-list archives and one Mascot XML inspected.
- Open-access article text (PMC13705241) and the contents list of its supplement archive (Table S1-S4, figures).

## What would unblock it
- The raw MALDI spectra, plus a spot table giving, for each spot number, the gel (control or WNV) and biological replicate.
- Separately, PXD080593 may be annotatable if it holds the Orbitrap Exploris 240 raw files of the same samples (not checked here).
