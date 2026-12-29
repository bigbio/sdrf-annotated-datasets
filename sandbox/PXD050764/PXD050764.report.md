# PXD050764 - BLOCKED (no TMT channel map)

PXD050764 is a TMT proteomics study of porcine PK-15 kidney cells infected with porcine parvovirus (PPV1 HN-4), comparing mock, 6 hpi and 36 hpi in triplicate. The deposit holds ten raw files (P503-01.raw to P503-10.raw), consistent with the ten pooled SCX fractions of the paper, a submission summary (P503.msf) and a checksum file. Publication: Wang et al., Microbiol Spectr 2024, doi:10.1128/spectrum.03914-23 (PMC11237544).

Reason: the reporter channel of each sample is not stated in anything that was read. The paper gives the nine sample labels (Figure 4) and names TMT 16plex modifications, but no channel assignment. Assigning channels by sample order would be a guess, so no SDRF was built.

Unblock: the submitter provides the TMT channel used for each of MOCK-1..3, 6 hpi-1..3 and 36 hpi-1..3, and states whether other channels carried a reference or other material.

Checked: PRIDE record and file list; P503.msf (text px-submission summary, no channel or sample table); checksum.txt; full text from Europe PMC; the PMC article page; Europe PMC supplementaryFiles (figure images only; Figures 3, 4 and 6 viewed); a Europe PMC search for a related preprint (none found) and a figshare search (no result). Raw files were not downloaded: reporter intensities cannot tell which sample was put on which channel.

Other points for a later annotation: PRIDE lists "Top-down proteomics" and the submission summary "SWATH MS", but the paper describes a bottom-up TMT DDA experiment with trypsin; the paper names Proteome Discoverer 1.3 and the PRIDE protocol 1.4; the paper and PRIDE protocol differ on the analytical column, dynamic exclusion and SCX buffer pH.

https://www.ebi.ac.uk/pride/archive/projects/PXD050764
