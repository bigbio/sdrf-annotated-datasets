# PXD039252: BLOCKED

Reason: no-sample-map. Six of the nine deposited samples cannot be assigned to a bait or control.
Unblock: the submitter supplies a table of T511-1-1 ... T513-3 with construct/genotype, treatment and biological replicate, and says where the NT and YFP control runs are.

## What is established
- Deposit: 27 raw files = 9 samples (T511-1-{1,2,3}, T511-2-{1,2,3}, T513-{1,2,3}) x 3 fractions, one .msf per sample (plus MS191687--T511-1-3-01.msf, same size as T511-1-3.msf, not opened).
- T511-1-2, T511-1-3, T511-2-1 = PMF1 replicates 1, 2, 3 of Dataset S1 (identical PSM and peptide counts for every protein).
- Arabidopsis thaliana seedlings, BioID2 proximity labeling, streptavidin pull-down, gel slices, trypsin.
- Q Exactive (raw headers; PRIDE says LTQ Orbitrap), NCE 27. Search (.msf): TAIR10, trypsin full, 2 missed cleavages, 20 ppm, 0.02 Da, Carbamidomethyl C fixed, Oxidation M variable.

## Why the rest is not established
- The other six samples match no NT or YFPN column of Dataset S1.
- The PRIDE protocol (4 conditions x 3) and the SI Appendix (3 conditions) disagree, and neither matches the file name grouping.
- A PMF1.3-only peptide seen only in T513 is a hint, not a sample map.

## Sources checked
PRIDE record and file list; article full text; SI Appendix; Dataset S1 (Datasets S2 and S3 are described as homolog sequences and primers and were not opened); the nine .msf files; raw headers. The Europe PMC supplementaryFiles endpoint returned HTTP 500; the files were taken from the PMC open-access bucket.
See evidence/msf_supplement_match.tsv.
