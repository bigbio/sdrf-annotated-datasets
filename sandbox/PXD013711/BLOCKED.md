# PXD013711: BLOCKED (no SDRF written)

Reason: replicates-unknown. Six raw files map to two ricin preparations by file name (RKI x3, Vector x3), but nothing public says whether the three RKI files (suffix _1/_2/_3) are technical or biological replicates, or whether the three Vector files (Method2/3/4) are replicate injections or runs with different LC-MS methods.

Unblock: a statement from the submitters (or the paper's methods/supplement, read by a person) giving, for each of the six runs, the digest/vial it came from and what "Method2/3/4" changed (gradient, acquisition settings), plus the LC gradient and MS scan settings.

## Details
- Organism Ricinus communis (NEWT:3988), purified ricin (RKI and Vector Laboratories), trypsin, Q Exactive HF (per PRIDE protocol text; PRIDE metadata says Q Exactive), HCD; MS-GF+ fixed carbamidomethyl C, variable oxidation M, 20 ppm.
- File-name suffixes and run counts alone do not establish replicate numbers, so none were written.
- The protocol text mentions one digest per ricin source diluted into an autosampler vial, which suggests injections of one digest, but this is not stated for each file.
- Search settings were taken from the PRIDE processing protocol and the mzIdentML header; the paper's methods were not read.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD013711
- Deposit README, R scripts and mzid headers: https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/10/PXD013711/ (no replicate or method description found).
- Publication https://doi.org/10.1021/acs.jproteome.9b00377 (PMID 31566388): Europe PMC has the abstract only (subscription required); full text and supplement were not read.
