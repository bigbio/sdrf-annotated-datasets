# PXD032843 - blocked: no sample-to-TMT-channel map

Study: Zhang et al., Genome Biology 2023 (PMID 36944993, PMC10031968, doi:10.1186/s13059-023-02892-2).
Phosphoproteomes of heart, liver and kidney from one female and one male mouse of 58 Collaborative Cross
strains (116 mice), TMT-multiplexed. This is a genetic reference panel study, not a liver disease study.

## What is established
- 267 raw files and 267 `.mzIdentML` files; the file names give tissue, TMT plex and fraction or FAIMS method.
- Heart and kidney: 8 TMT 16-plexes each, 15 samples plus a pool of all samples in one channel.
- Liver: 12 TMT plexes, using the sample preparation of the earlier liver proteome study
  (Keele et al. 2021, PMC9536773, PXD018886; TMT 11-plex).

## What is missing
Which mouse (strain and sex) sits in which channel of which plex, for all three tissues.

## Sources tried
- PRIDE record and full file list (no design or sample sheet); start of one liver `.mzIdentML` (no sample
  names) and method strings of one heart `.raw` header (no sample names).
- Genome Biology article and all seven supplementary files (strain list, result tables, review history).
- Keele et al. 2021 supplements (PMC open-data bucket): protein abundance is given per `mouse.id`
  (e.g. `CC001_F`), without plex or channel. Its PXD018886 file list has only raw and `.mzIdentML` files.
- Authors' GitHub `gkeele/CC-proteomics` (only a README) and `gkeele/CCexplore` (no proteomics data).
- Refused by the network policy of the annotation session, so **not checked**:
  `api.figshare.com` (Zhang et al. project 137673 and Keele et al. figshare 10.6084/m9.figshare.12818717,
  "processed data and data analysis scripts", "starting from the raw data") and
  `churchilllab.jax.org` (QTLViewer data files).

## What would unblock it
- Access to the two figshare projects or the QTLViewer data files, and a sample annotation table in them
  that gives plex and channel per mouse (likely, not verified); or
- the channel layout from the authors.
