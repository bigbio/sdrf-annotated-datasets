# PXD010412 — BLOCKED

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD010412
- Publication: https://doi.org/10.1038/s41467-018-05767-4 (PMC6138742)

## Status

**BLOCKED — no SDRF generated.** The TMT10plex channel-to-mouse (or channel-to-group) map is not public.

## Dataset

Liver proteome and phosphoproteome of germ-free and SPF female C57BL/6N mice (n=5 per group), one TMT10plex
combined before IMAC. 30 Thermo raw files: 24 hSAX fractions of the IMAC flow-through (`01459_*`, listed in the
full-proteome `mqpar.xml`) and 6 IMAC phosphopeptide fractions (`01455_*`).

## What was checked

- `Samples_to_TMTchannel.docx` (PRIDE, and the copies inside both search-result zips): lists only the ten TMT10
  channels with reagent lot numbers, no sample or group names.
- `FullProteome_searchresults.zip` and `PhosphoProteome_searchresults.zip`: `mqpar.xml` has empty experiment names;
  no experimental design or sample sheet is among the zip entries.
- Article text and Supplementary Data 1-4: per-group results only (mean GF, mean SPF); no per-channel or
  per-mouse table. Supplementary Data 1 is transcriptomics.

The group of each channel could possibly be back-calculated from reporter intensities and the published group means.
That was not done: a sample map is not taken from abundance values.

## What would unblock it

The submitter's table stating which mouse (GF or SPF) was labelled with each TMT10 channel.
