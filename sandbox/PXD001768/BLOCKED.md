# PXD001768 - BLOCKED (no channel map: ICPL label permutation is only in the publisher's Table S1)

## What is established
- MS proteomics, Canis lupus familiaris, ICPL triplex (light ICPL, UNIMOD:365; heavy ICPL:13C(6), UNIMOD:364; super-heavy ICPL:13C(6)2H(4), UNIMOD:866), Proteome Discoverer 1.2 channels named L, H, SH.
- Publication: PMID 27246553, DOI 10.1002/pmic.201600002 (accepted manuscript on HAL).
- 60 RAW files = 3 triplex experiments (suffix T1, T2, T3) x 20 gel pieces (E01-E20). The deposited Triplex1-3 result sheets and the MSF file list of triplex 1 agree with the suffix-to-triplex grouping.
- Each triplex mixes: a pool of skeletal muscle from three healthy dogs (same pool in all triplexes), one GRMD dog and one MuStem-treated GRMD dog. Three GRMD and three treated dogs; 9 months old; medial biceps femoris.
- The labels were permuted between the three triplexes.
- Triplex 1 MSF search settings: Arg-C, 1 missed cleavage, 10 ppm, 0.5 Da, fixed Carbamidomethyl (C), variable Oxidation (M), Acetyl (K and protein N-term), three ICPL labels (K and protein N-term). Instrument LTQ Orbitrap XL, data-dependent, CID.
- An SDRF would have 180 rows (60 runs x 3 channels).

Reason: Which sample carries the L, H and SH label in each of the three triplexes is not stated in any source that could be read. The paper gives it only in supplementary Table S1.

Unblock: Obtain Table S1 of DOI 10.1002/pmic.201600002 (curator with publisher access), or ask the submitter for the label-to-dog table for triplexes T1, T2 and T3.

## Sources checked
- PRIDE record and file list: protocol states that labels were permuted, without the assignment. No sample sheet; README.txt lists files.
- HAL accepted manuscript: refers to "Table S1, Supporting Information"; the table is not in the HAL file.
- Publisher article page: HTTP 403 (not retried by another route). Europe PMC supplementary files for this PMID: HTTP 404; no PMCID.
- MuStem_ProtPepTable.xlsx (sheets Triplex1, Triplex 2, Triplex 3): channels appear only as L, H, SH.
- Triplex 1 MSF (read by byte range): quantification method "ICPL 3plex L H SH", no sample names in the parts read.
- Two HAL conference posters on the same study: no label assignment found by text search.
- HAL author search, theses.fr, Zenodo and figshare searches: no supplement copy found.

## Note for a curator
Protein ratios per triplex are deposited, and the paper publishes combined ratios. Comparing them might point to a channel assignment, but that would be inference from results, not a stated map. It was not attempted or applied.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD001768
- https://hal.science/hal-01332030v1
- https://doi.org/10.1002/pmic.201600002
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/05/PXD001768/
