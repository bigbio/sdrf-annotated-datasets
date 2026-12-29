# PXD081820 - BLOCKED

Reason: no public source maps the 36 deposited raw files to HEK293 genotypes or biological replicates.
Unblock: the submitter provides a table giving, for each raw file, the clone (genotype) and biological replicate, including what the runs beyond the 32 described samples are.

## What is known

- Publication: DOI 10.3390/cells15222073 (PMC13801106). HEK28 (FVIII-expressing HEK293 clone) and seven GABARAP-family knockout clones (L0, L1, L2, L0L1, L0L2, L1L2, TKO); four biological replicates per clone for LC-MS/MS (Methods 2.13, Figure 3 legend, Table S4). That is 32 samples.
- The PRIDE deposit holds 36 raw files (numbers 109-144), and the DIA-NN log reports 36 files processed. The four additional runs are not explained. The paper mentions an untransfected parental HEK293 line, but no source says it was measured by proteomics.

## Sources checked

- PRIDE project record and file list.
- Full text and supplementary PDF (Tables S1-S4, supplementary figures' text).
- DIA-NN log, stats.tsv, protein group matrix header, QC report PDF and .pipeline file: samples are identified by raw file path only.
- First 256 KiB of three raw files (runs 109, 110, 114): the sequence row carries the run number (for example "P-576-OE 109"), a vial position and the method, and no genotype.

Run numbers and vial positions do not establish genotype or replicate. Genotypes were not inferred from protein abundances, because that is not a deposited sample map.

## Technical settings (for a later annotation)

Orbitrap Fusion Lumos (MS:1002732); DIA, HCD with stepped collision energy 23, 28, 33%; trypsin; propionamide on Cys (UniMod:24, fixed); Met oxidation and protein N-terminal acetylation (variable); up to one missed cleavage; DIA-NN 1.8.1; precursor range m/z 330-1155 in 47 variable windows (PRIDE sample processing protocol).
