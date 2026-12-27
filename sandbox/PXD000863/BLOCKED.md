# PXD000863: not ready for datasets/

The text below is the annotating agent's report.

# PXD000863 - BLOCKED (no SDRF built)

Helm et al., Mol Cell Proteomics 2014 (PMID 25106551), ion mobility DDA on a Synapt G2-Si.
The deposit holds 143 .mz5 runs in several experiments: HeLa gradient-length and dilution series,
phosphopeptide runs, seven tissue proteomes (12 gel bands each) and a Trichostatin A TMT 6-plex
chemoproteomic profiling (three X0164xx/X016500 runs).

## Blocker
The TMT channel to Trichostatin A concentration (or vehicle) map could not be established.
- PRIDE protocols name TMT 6-plex and cite Bantscheff et al. 2011; they give no channel assignment.
- Trichostatin_A_profiling_quantitation.xlsx reports ratios of each channel to 131 without doses.
- Trichostatin_A_profiling.sf3 (strings of the Experiment and DatabaseSearch blobs searched) showed no doses;
  the biological sample name seen is "Uncategorized Sample".
- Article: Europe PMC fullTextXML returned HTTP 500; Europe PMC supplementaryFiles then answered that
  PMC4256517 is not open access; NCBI efetch returned front matter only; the Europe PMC PDF render and
  the publisher PDF returned HTTP 403. No workaround was attempted.

## Other open points
- mapping_table_P-numbers2tissues.txt lists 832_A06_P005136_B00E_A00_R1 as kidney, while P005136 sits in the
  lung number series (P005132-P005143), lung lacks band E and kidney would have 13 files against 12 elsewhere.
  This needs confirmation by the authors.
- The number of donors behind the tissue proteomes and whether phospho R1/R2 are biological or technical
  replicates are not stated in the sources read.

## To unblock
The article or its supplement (TSA dose per TMT channel, sample design), supplied by a person with access.
