# PXD011929: Meltome Atlas, thermal proteome stability across the tree of life

Reason: 272 of the 1867 run files (P040084-P040101, P023948-P023950, P024082) cannot be tied to an organism or sample from the public sources read, and the channel temperatures table was not retrievable.
Unblock: A file-to-sample table (organism, replicate, condition) for all runs, and Supplementary Tables 1 and 2 of doi:10.1038/s41592-020-0801-4.

## Checked

- PRIDE record and file list (1867 run files: 359 are .raw.rar archives, the rest .raw; 548 other files).
- Submitted manuscript (Utrecht University repository). Publisher supplement and Europe PMC supplement not retrievable; the figshare project 75567 holds figure source data only, judging by its file names (not opened).
- A sample of deposited result archives, protein group tables, Mascot files and raw headers.

## Established so far (useful for a later draft)

- TMT10 layout; TMT126 is the lowest temperature of each experiment (manuscript Methods).
- Many P-numbers map to organism or cell line through result archive names; most prokaryote replicate P-numbers and the files listed above do not.
- Deposited melting-curve PDFs plot the 10 points per experiment, so temperatures can be measured from them (G. stearothermophilus R1: about 55 to 85 degC).
- The deposit mixes search branches (Mascot with IPI human; MaxQuant per the manuscript) and instruments, so it needs several SDRF files.

No draft SDRF was built.
