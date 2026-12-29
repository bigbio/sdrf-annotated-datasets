# PXD006731

Reason: the deposit is an iTRAQ 8-plex experiment, and no public source says which sample is in channel 115, which carries reporter signal, or states that channel 114 is unused.
Unblock: the submitter or authors provide the full channel table (113-121) for both replicates, and say which raw archives belong to which replicate.

## Established

- Reagent and channels: the Mascot result files declare the "Applied Biosystems iTRAQ 8-plex" method (components 113-119 and 121) with iTRAQ8plex fixed on N-term and K.
- 113 = healthy (PF), 116 = PaWB-infected (PFI), 117 = PFI + 20 mg/L MMS, 118 = PFI + 60 mg/L MMS: column headers of Table S3 of the PeerJ paper (PMC5497676).
- 119 = PFI + 15 mg/L DMS, 121 = PFI + 75 mg/L DMS: column headers of Supplementary Table 1 of a second paper (PMC5605944), with 113 = PF and 116 = PFI. It reports the same total of 458,154 spectra, two biological replicates and a TripleTOF 5600. That these are the same runs is an inference from those facts; neither paper cites the other's data as shared.

## Not established

- 115: present in 76/148, 109/294, 120/146 and 92/165 spectra of four excerpts of Paulownia_1.dat and Paulownia_2.dat; median 115/113 intensity ratio 0.10-0.57. No source names its sample. A guess (for example the 100 mg/L MMS group, which the paper says it dropped) would be an invention.
- 114: near zero in the same excerpts (median ratio 0.0), but no source declares it unused.
- Raw archive to replicate assignment (Rawdata1_*, Rawdata2_*) was not verified.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD006731
- Search results (byte ranges only): https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/06/PXD006731/Paulownia_1.dat and Paulownia_2.dat
- Paper full text: https://europepmc.org/articles/PMC5497676
- Supplementary spreadsheets S1-S15: https://www.ebi.ac.uk/biostudies/studies/S-EPMC5497676
- Related paper and its Supplementary Table 1: https://europepmc.org/articles/PMC5605944
- Related paper with a different search database and spectrum count, used only to rule it out: https://europepmc.org/articles/PMC5344924
- Europe PMC search for the spectrum total: only the two papers above.
- The PeerJ article page refused the request (HTTP 403); Europe PMC and BioStudies copies were used.
