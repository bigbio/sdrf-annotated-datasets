# PXD020873 blocked

**Reason:** No source states which TMT channel holds which sample, and no source states which of the paper's experiments this deposit (wp-esf_038) is.

**Unblock:** The submitter states, for wp-esf_038 (esf_702.raw to esf_725.raw), the TMT kit used and the treatment, dose, time point and replicate in every reporter channel.

## What the sources establish
- MS proteomics: MM.1S cells (CVCL_8792), TMT with SPS-MS3, 24 pooled high-pH fractions, Orbitrap (PRIDE record and paper).
- The deposit has 24 raw files (esf_702.raw to esf_725.raw) and one pepXML, esf_7_rerun_20200811.pep.xml.
- The pepXML header names the run folder wp-esf_038, lists those 24 raw files, and is dated 2018-03-10.
- The Key Resources table of the paper assigns wp-esf_038 to PXD020873, wp-esf_061 to PXD020881, wp-esf_098 to PXD020882 and wp-esf_194 to PXD020865. It does not say which figure or experiment each one is.

## What is missing
- Figure S1A shows one design: 6 h DMSO (n=3), XL188 (n=2), XL177A (n=2), XL203C (n=1), XL177B (n=1). It gives no reporter channel labels, and nothing read ties it to wp-esf_038. The paper also reports a time course and singlicate inhibitor panels.
- Data S1 (mmc2.xlsx) holds limma result tables per treatment, with no channel or accession columns.
- The paper names 10plex, 11plex and 16plex TMT kits without saying which experiment used which.
- The part of the pepXML read (first 60 kB, holding the processing workflow) names no quantification channels or samples.

## Notes for a later annotation
The deposited search settings in the pepXML differ from the paper's methods, and the SDRF should follow the deposited search:
- Trypsin (Full), 2 missed cleavages; precursor tolerance 10 ppm in the Sequest HT node (20 ppm in the spectrum-file recalibration node and in the paper); fragment tolerance 0.6 Da.
- Variable: Oxidation (M), Deamidated (N, Q), Phospho (S, T, Y), Acetyl (protein N-terminus), Met-loss (M), Met-loss+Acetyl (M).
- Fixed: Carbamidomethyl (C), TMT6plex (K and peptide N-terminus).

## Checked
- https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD020873 and its file list
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/01/PXD020873/esf_7_rerun_20200811.pep.xml (first 60 kB)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7855594/ (PMID 33007217; text read through NCBI efetch)
- https://ars.els-cdn.com/content/image/1-s2.0-S2451945620303779-mmc1.pdf (Figures S1 to S4, Table S1)
- https://ars.els-cdn.com/content/image/1-s2.0-S2451945620303779-mmc2.xlsx (Data S1)
- https://ars.els-cdn.com/content/image/1-s2.0-S2451945620303779-mmc3.pdf (article with supplement)
- Europe PMC fullTextXML and supplementaryFiles for PMC7855594: not served (article is not open access).
