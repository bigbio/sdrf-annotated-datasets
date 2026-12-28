# PXD030301: blocked

Reason: The TMT 11-plex channel-to-sample map cannot be established. Six samples are described (DMSO and dTAG-47, biological triplicate, 6 h), but no public source says which channels carry them, or what the other five channels hold.
Unblock: The submitter (or authors) supplies the sample for each of the 11 TMT channels, including unused, pooled or unrelated channels.

## Established from public sources

- One TMT 11-plex set, fractionated into 24 fractions; 24 RAW files (esf_3650.raw to esf_3673.raw) and one Proteome Discoverer pepXML.
- Samples: clonal HUDEP-2 cells (BCL11A-FKBP12F36V knock-in) treated with DMSO or 0.1 uM dTAG-47 for 6 h, in triplicate. The article states that a single clone was processed for proteomics.
- Orbitrap Fusion Lumos, SPS-MS3; LysC then trypsin.
- pepXML search settings: trypsin, 2 missed cleavages, precursor 10 ppm (Sequest HT node; the spectrum-file node and the article give 20 ppm), fragment 0.6 Da; fixed TMT (K, peptide N-term) and carbamidomethyl (C); variable oxidation (M), phospho (S,T,Y), protein N-terminal acetyl, Met-loss and Met-loss+acetyl. Quantification method name "TMT 11plex_TF270152".
- The article's key resources table gives PXD030307 for the TMT analysis; the PXD030307 files listed in PRIDE are the DIA study.

## Sources checked

- https://www.ebi.ac.uk/pride/archive/projects/PXD030301 (record and file list)
- wp-esf_159_f24_20200319.pep.xml in the deposit (header and tail only): no sample names for channels seen
- Header of esf_3650.raw (partial download): no channel assignment seen
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9391307/ (DOI 10.1016/j.chembiol.2022.06.007, PMID 35839780)
- Publisher supplement mmc1.pdf and article-plus-supplement mmc2.pdf (text searched): no channel assignment
- https://www.ebi.ac.uk/pride/archive/projects/PXD030307 (record and file names)

Channel assignments were not inferred from reporter ion intensities.
