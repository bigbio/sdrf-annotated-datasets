# PXD000198: blocked

Reason: no-sample-map. No source reached says which serum sample, pool or gel the excised 2D-DIGE spots came from, so no run can be assigned a source name, disease group or biological replicate.

Unblock: The submitter states which gel(s) the spots were picked from and what was loaded on each (one patient, or a pool and its members with their POAG, PEXG or cataract-control group), with a spot ID to gel table if there was more than one gel.

## Established
- 282 mzXML run files: 267 named by spot number (header of the two checked: Bruker autoFlex TOF/TOF, MALDI) and 15 named Orbitrap_<spot> (headers of 14 checked: LTQ Orbitrap XL, nanospray; PRIDE lists LTQ Orbitrap Elite, which the headers do not support).
- 130 mzid files for MALDI spots and 15 Mascot .dat files for nLC-MS/MS spots. README.txt maps search files to run files only.
- The one .dat read (Orbitrap_100.dat): trypsin, carbamidomethyl (C) fixed, oxidation (M) variable, 5 ppm and 0.5 Da.
- Supplemental tables 1-3 map spot IDs to identified proteins; no sample or gel assignment was found in them (first rows, footnotes and a keyword search).
- Study design per the PRIDE description: serum from POAG (n=73), PEXG (n=59) and cataract control (n=70) patients, with a 2D-DIGE discovery phase and an ELISA validation phase. Human serum is established; the donor composition behind each spot is not.

## Sources tried
- PRIDE project record, file list and README.txt: https://www.ebi.ac.uk/pride/archive/projects/PXD000198
- Paper (PMID 24355480, doi 10.1016/j.jprot.2013.12.006): abstract only. Europe PMC has no open full text; OpenAlex and Semantic Scholar list it as closed. The methods section was not read and may state the gel loading.
- Publisher supplementary files mmc1.xlsx, mmc2.xlsx and mmc3.xlsx (https://ars.els-cdn.com/content/image/1-s2.0-S1874391913006416-mmc1.xlsx and likewise mmc2, mmc3).
- Europe PMC search for the accession and the group's related articles: no other article was identified from its title as this study's data; their full texts were not read.
- Deposit: mzXML headers, one mzid and one .dat.
