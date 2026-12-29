# PXD068041 - BLOCKED (runs cannot be assigned to study groups)

Dataset: "Shotgun proteomics differentiates COPD from asthma patients and controls" (PRIDE; human serum; Agilent Q-TOF; label-free DDA).

Reason: no public source says which of the Sample<N> runs belongs to which of the four groups (COPD, asthma, smoking control, non-smoking control), and the deposit holds 31 runs while the study reports 40 subjects (10 per group).
Unblock: the submitter supplies a table from each run (Sample1-Sample30, Sample38) to subject and group, and either deposits the missing runs or says which subjects they are and why they are absent.

## What is established
- PRIDE file list: 31 samples, Sample1-Sample30 and Sample38, each as .d.zip, .mzML and .mzXML. No search result, sample sheet or SDRF file. Submission type: PARTIAL.
- Preprint (doi:10.21203/rs.3.rs-9441451/v1): 40 serum samples, 10 each of COPD, asthma, smoking and non-smoking controls, 5 female per group. Abundant proteins depleted, trypsin, dithiothreitol and iodoacetamide, Spectrum Mill search against UniProt, FDR 1.2%, mass error below 10 ppm. Its Tables 1-3 are group summaries and protein lists; Figures 1 and 2 show groups without run names.
- Raw headers: instrument model G6520B (PRIDE lists 6520A); sample names Sample<N> with vial positions and acquisition times (8 to 16 October 2022). No group, comment or description value was seen in the sample information.
- Instrument worklists stored inside the runs name Sample1-Sample38 in total; Sample31-Sample37 appear in a worklist but are not in the deposit.
- Variable and fixed modifications of the search and the fragment tolerance are not stated in the preprint or the PRIDE record.

## Why blocked
Sample numbers, vial positions and run order do not establish group membership. Assigning groups from them would invent the sample map.

## Not read
The published article (doi:10.1038/s41598-026-77319-6) returned HTTP 503 from the publisher and was not found in Europe PMC. It could contain information the preprint does not.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD068041
- https://doi.org/10.21203/rs.3.rs-9441451/v1
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/10/PXD068041/

No SDRF or provenance record was produced.
