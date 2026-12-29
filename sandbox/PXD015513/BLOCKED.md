# PXD015513 - BLOCKED

**Project:** Development and Characterization of a Wee1 Kinase Degrader
**Publication:** Li et al., Cell Chemical Biology 2019, PMID 31735695, PMC6980656, doi:10.1016/j.chembiol.2019.10.013
**Reason:** no source that was read states which TMT channel holds which sample, so the channel rows of the SDRF cannot be written.
**Unblock:** the submitters provide a table of TMT channel to treatment, time point and biological replicate.

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD015513): 24 raw files and one pep.xml search export; no design or annotation file. README.txt of the FTP folder lists the files only.
- Paper text, author manuscript (https://pmc.ncbi.nlm.nih.gov/articles/PMC6980656/): MOLT4 cells treated with DMSO or 100 nM ZNL-02-096 for 2 or 4 hours in biological triplicates and lenalidomide in biological duplicates for 4 hours. No channel is named.
- Search export (https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/11/PXD015513/wp-esf_106_f24_20190615.pep.xml): the header lists the 24 raw files and the search settings, and the log names the quantification method 'TMT 11plex'. No sample name per channel was found in the header or log.
- Raw file header of esf_2726.raw (first 200 kB only): instrument method name and LC gradient, no sample or channel names seen. This was a text search, not a full reading of the raw file.
- Europe PMC supplementaryFiles: refused, the article is not open access. PMC supplementary file links returned a reCAPTCHA page and were not pursued. The publisher pages returned a browser challenge (HTTP 403).
- Data S2 is described in the manuscript as the limma output for ZNL-02-096 2 h against DMSO; it was not read.

## Known from the sources, for whoever finishes this

- Human MOLT4 cells; one TMT set; 24 fractions (esf_2703.raw to esf_2726.raw), pooled from 96 high-pH reverse-phase fractions.
- Eleven samples follow from the design (DMSO, 2 h and 4 h in triplicate, lenalidomide in duplicate) if there is one DMSO group. The manuscript says "10-plex labeling reactions" but gives an eleven-part mixing ratio; the search used TMT 11plex.
- Orbitrap Fusion Lumos, SPS-MS3, LysC then trypsin.
- Search export: precursor 10 ppm, fragment 0.6 Da, static carbamidomethyl (C) and TMT (K, peptide N-terminus); variable oxidation (M), deamidation (N, Q), phosphorylation (S, T, Y), protein N-terminal acetyl, Met-loss and Met-loss+acetyl. The manuscript states 20 ppm precursor tolerance; the PRIDE record states 10 ppm.
