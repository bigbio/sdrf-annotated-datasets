# PXD028020 - blocked

Reason: The deposit holds one label-free set of 24 sample runs (plus 3 HeLa QC runs), and two publications by the same group both cite PXD028020 for proteomics with an identical treatment and replicate layout but different organisms, so characteristics[organism] cannot be established for any row.

Unblock: The submitter states which experiment and organism(s) the runs 20190920_T2_002 to 20190920_T2_054 come from (A. baylyi ADP1 transformation assay, or the E. coli K-12 LE392 donor plus P. putida KT2440 recipient mating), or a search of the raw files against the three proteomes settles it.

## What is established

- The deposited run sequence file T2-20190920.csv maps each raw file to a sample code: CTRL, SER1, SER10, DUL10, FLU10, BUP100, ESC50, AGO50, each with suffix 1-3, plus 3 runs of HeLa digest (see runs.partial.tsv). The CTRL and drug codes agree with the concentrations (mg/L) both papers give for their proteomics samples. That the suffixes are the n=3 replicates is consistent with both papers but is stated by the file only as sample IDs.
- A range read of the header of 20190920_T2_002.raw shows sample name SER1-1 and "Q Exactive HF - Orbitrap MS". PRIDE lists "Q Exactive" and "LTQ Orbitrap Elite"; the paper text says "Q-Exactive H-X".

## Why the organism is open

- Transformation paper (PMID 37938640, doi 10.1038/s43705-022-00147-y): A. baylyi ADP1, proteomics on the same treatments as its RNA sequencing (control, duloxetine 10, sertraline 1 and 10, escitalopram 50, fluoxetine 10, bupropion 100, agomelatine 50 mg/L), n=3, data availability PXD028020.
- Conjugation paper (PMID 36054646, doi 10.1111/1462-2920.16165): E. coli K-12 LE392 (RP4) donor and P. putida (alloputida) KT2440 recipient, proteomics on the same treatments as its RNA sequencing (same list, Supplementary Texts 7 and 8), data availability PXD028020.
- PRIDE lists all three organisms and says proteomics was done on all three; the submission is partial.
- PRIDE and the transformation paper say the search used an E. coli MG1655 database; the conjugation paper says E. coli MG1655 and P. putida KT2440. No search result is deposited.
- The raw file header inspected does not name an organism. Peptide identification from the raw spectra was not performed (no raw reader or search engine available in this run).
