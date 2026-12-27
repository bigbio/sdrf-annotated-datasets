# PXD020828 blocked: no TMTpro channel to sample map

Zinn et al., J Proteome Res 2021, "Improved Proteomics-Based Drug Mechanism-of-Action Studies Using
16-Plex Isobaric Mass Tags" (https://doi.org/10.1021/acs.jproteome.0c00900, PMID 33621079).
Checked 2026-12-27.

## Blocker

Nothing that could be read says which sample is in which TMTpro 16-plex channel.

## What the deposit shows

- 26 `.raw.gz` files, `02889_F1_R1_P0231249B01..B13_TMTPRO16` and `...P0231265B01..B13_TMTPRO16`,
  plus 26 Mascot `.dat` results. No design, sample or parameter table.
- The `.dat` headers that were read search for TMTpro together with SILAC K+8 and R+10, which points to
  the dynamic SILAC (mPDP, Indisulam) experiment of the paper. This is an inference.
- The first raw file header (`P0231249B01`) names the acquisition method `65min_TMTpro_NCE31`;
  no sample names or channel assignments were seen in the part read.
- The PRIDE record does not give time points, treatments per channel, or the cell line of this experiment.
  The sibling accessions of the study (PXD020827, PXD020829, PXD020830, PXD020831, PXD020848) were listed
  by file name only for the first ten non-raw, non-`.dat` entries; no design file appeared.

## Sources tried and not readable

- Article full text: Europe PMC has the abstract only (not open access); no preprint was found by a
  Europe PMC preprint search.
- Supplementary information on pubs.acs.org: this session's network policy refuses the host.

## What would unblock it

The article's supplementary information or a table from the authors giving, for each of the two sample
sets (`P0231249B`, `P0231265B`), the treatment, chase time and replicate of all 16 channels, and the cell line.
