# PXD010568 - BLOCKED (no TMT 10-plex channel map)

## Established
- Study: Dobrovolsky et al., Blood, "Bruton's tyrosine kinase degradation as a therapeutic strategy for cancer"; PMID 30545835; PMCID PMC6396177; DOI 10.1182/blood-2018-07-862953.
- Human Mino mantle cell lymphoma cells, 4 h treatment with DMSO, 200 nM DD-03-171 or 200 nM DD-04-118, in biological triplicate (PRIDE sample protocol).
- One TMT 10-plex, high-pH fractionated and pooled into 24 fractions; 24 raw files (esf_1051.raw to esf_1074.raw) and one pepXML search export.
- Orbitrap Fusion Lumos, SPS-MS3, LysC then trypsin.
- The deposited pepXML (Proteome Discoverer 2.2) lists all 24 raw files in one search with quantification method "TMT 10plex".
- Search settings in the pepXML: Sequest HT precursor 10 ppm, fragment 0.6 Da, 2 missed cleavages; static carbamidomethyl (C), TMT6plex (K, peptide N-term); variable oxidation (M), deamidation (N, Q), phosphorylation (S, T, Y), protein N-term acetyl, Met-loss, Met-loss+acetyl.

Reason: no public source retrieved states which TMT channel carries which treatment or replicate, or what the tenth channel holds (three conditions in triplicate account for nine of ten). Checked: PRIDE record and file list, article text on PMC, pepXML (search summary and quantification messages; no channel annotation), and the header of one raw file (esf_1051.raw; no channel annotation). The article supplements (blood862953-suppl1.pdf, blood862953-suppl2.xlsx) could not be downloaded: PMC returned a browser interstitial page, Europe PMC and the publisher returned HTTP 403, and the Europe PMC supplementary-files service reports the article as not open access. A figshare search by DOI returned nothing. Whether the supplements state the channel map is unknown.

Unblock: the submitter provides the channel-to-sample table (126 to 131) for this 10-plex including the tenth channel; or a curator opens the two supplement files in a browser and checks them (supplemental Methods and supplemental Table 4) for channel labels.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD010568
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6396177/
- https://doi.org/10.1182/blood-2018-07-862953
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/01/PXD010568/wp-esf_055_f24_20180724_4manu.pep.xml
