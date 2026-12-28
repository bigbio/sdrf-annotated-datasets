# PXD004251 blocked

Reason: the role of the three iTRAQ 8-plex sets (biological replicates, repeats or different material) is not stated in any accessible source, and the meaning of the channel indices 1-3 (presumably developmental stages) is only inferred.

Unblock: the methods/supplement of https://doi.org/10.1096/fj.201600974R, or a sample sheet from the submitters.

## Established

- Organism Hippophae rhamnoides, fruit; TripleTOF 5600; iTRAQ 8-plex; SCX; trypsin.
- 15 raw archives: three sets of five (Rawdata_1x, 2x, 3x), each holding one .wiff file.
- Channels: 113=R1, 115=R2, 117=R3, 114=Y1, 116=Y2, 118=Y3 (Mascot ratio names). 119 and 121 show almost no reporter signal in the spectra sampled.
- Search: precursor 0.05 Da, fragment 0.1 Da; fixed Carbamidomethyl (C), iTRAQ8plex (N-term, K); variable Oxidation (M), Gln->pyro-Glu (N-term Q), iTRAQ8plex (Y).

## Checked

- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD004251
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/03/PXD004251/ (Mascot .dat, mgf and raw archives, leading bytes)
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD004194 (companion deposit, leaf drought study, not this design)
- https://www.ebi.ac.uk/ena/browser/view/PRJEB12839 (transcriptome of the same study: samples R11-R32 and Y11-Y32, two per colour and index; no description of the protein sets)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6191307/ (same group, different cultivar and design)
- Europe PMC, Unpaywall, publisher page, figshare search for the article: no open full text or supplement
