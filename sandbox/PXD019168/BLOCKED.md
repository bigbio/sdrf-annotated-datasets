# PXD019168 - BLOCKED (no TMT channel map)

## Established
- Publication: PMID 33275901, doi 10.1016/j.cell.2020.10.038. Its Key Resources Table assigns experiment wp-esf_117 to PXD019168.
- Deposit: 24 raw files (esf_2679.raw to esf_2702.raw) and one search result, wp-esf_117_f24_20190610.pep.xml, which lists those 24 files as one search.
- Supplementary Table S1 (mmc3), sheet "Database treatments": wp117 has RSS0680, DB0614 and DB0646, each in MOLT-4, 1 uM, 5 h, with 2 biological replicates.
- Methods: every multiplexed experiment has 3 DMSO biological replicates. This gives 9 samples (3 DMSO + 3 x 2 treated). The paper states that 10-, 11- and 16-plex sets were used.
- The header of esf_2679.raw names study wp-esf_117, instrument Orbitrap Fusion Lumos and a 190 min "10notch" method.
- Search log in the pep.xml: Proteome Discoverer 2.2; trypsin, 2 missed cleavages; 10 ppm precursor (the paper says 20 ppm) and 0.6 Da fragment; fixed Carbamidomethyl (C) and TMT6plex (K, peptide N-term); variable Oxidation (M), Deamidated (N,Q), Phospho (S,T,Y), Acetyl (protein N-term), Met-loss and Met-loss+Acetyl (M).

## Missing
No source read says which TMT channel holds which of the 9 samples, which plex size this set used, or what any unused channel holds.
Checked: the PRIDE record and file list; the article text; supplementary tables mmc3, mmc4, mmc6, mmc10, mmc11, mmc12 (searched for wp117), mmc5 (sheet names, the wp117 sheets' first rows and the combined sheet header) and mmc2 (text search); the beginning and one middle range of the pep.xml (no reporter intensities or sample names seen; the whole file was not read); the first 400 kB of one raw file.
Supplementary mmc7, mmc8 and mmc9 are other assays and were only skimmed. mmc1 (supplementary figures) was not text-searched.
The authors' web database (https://proteomics.fischerlab.org) has an API that answers 401 without a login; it was not used further.

Reason: the TMT channel-to-sample assignment is not given in any public source that could be read.
Unblock: the submitter supplies the channel table for wp-esf_117 (channel, compound or DMSO, replicate, plex kit).

A curator may also consider reconstructing the treatment groups from MS3 reporter intensities in the raw files against the published fold changes. This was not attempted: it would be an inference, not a deposited map.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD019168
- https://doi.org/10.1016/j.cell.2020.10.038
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10294644/
- https://ars.els-cdn.com/content/image/1-s2.0-S0092867420314458-mmc3.xlsx
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/04/PXD019168/wp-esf_117_f24_20190610.pep.xml
