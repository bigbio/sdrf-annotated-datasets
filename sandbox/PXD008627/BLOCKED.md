# PXD008627: BLOCKED

Reason: no-channel-map. No public source read assigns the TMT10 channels of the four sample sets to condition and donor.

Unblock: a table giving, for each TMT10 set (P0138779, P0138789, P0139049, P0139059) and channel, the condition (vehicle, 17-AAG, anti-CD3/CD28, 17-AAG plus anti-CD3/CD28, or other) and donor, plus unused channels. Ask the submitter. A curator can also check the Mendeley Data archive "Savitski et al Figure 6-7.zip" (https://doi.org/10.17632/8pzhg2tdyb.1), whose download was refused (HTTP 403) and which was not read.

## What is established

- MS proteomics; Homo sapiens; primary CD3+ T cells from buffy coats; 17-AAG (10 uM) or vehicle for 16 h, then 7 h with or without anti-CD3/anti-CD28 stimulation (Methods; Figure S6C/D). The PRIDE description mentions stimulation only; Figure S6 also shows unstimulated arms, with two donors.
- Deposit: 64 .raw.gz files (four sets x 16 fractions, B02 to B17) and 64 Mascot .dat files.
- One .dat header read (F279390, set P0138779): Trypsin/P, Carbamidomethyl (C) and TMT6plex (K) fixed; Acetyl (protein N-term), Oxidation (M) and TMT6plex (N-term) variable; 10 ppm and 0.5 Da.
- Raw headers read for one file of each of sets P0138789, P0139049 and P0139059: Orbitrap Fusion Lumos. PRIDE registers Q Exactive (conflict).
- Not established: channel map, donor of each set, and why there are four sets for four conditions and two donors.

## Public sources checked

- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD008627 and /files/all
- Paper text, PMID 29551266, PMC5871718 (NCBI efetch); Europe PMC fullTextXML and supplementaryFiles returned HTTP 500
- Supplementary tables S1 to S6 from the publisher (ars.els-cdn.com), Figures 6 and S6. BioStudies S-EPMC5871718 served files with the right names but contents of unrelated papers; they were discarded.
- Mendeley Data 10.17632/8pzhg2tdyb.1: file list read; Figure 6-7 archive refused (403)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/05/PXD008627/ (one .dat header, partial raw headers)
