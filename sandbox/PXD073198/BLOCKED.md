# PXD073198: blocked, no run-to-sample map

Tissue collection method (needle biopsy vs surgical resection) in liver cancer; matched tumour and
non-tumour tissue, label-free DIA proteome and phosphoproteome (human).
Paper: https://doi.org/10.1002/2056-4538.70121

No SDRF was built. The 165 raw files are named `<number>[r|rr]_BR-LF-3[P_PO4]_C21.raw`
(90 proteome, 75 phosphoproteome). Nothing read links a number to a patient, to biopsy or
resection, or to tumour or non-tumour tissue, which are the study's variables.

## Sources checked

- PRIDE project record and file list: no sample sheet or experimental design file.
- Paper full text (https://pmc-oa-opendata.s3.amazonaws.com/PMC13771543.1/PMC13771543.1.txt).
- Supplementary Tables S1, S2, S4: per-patient clinical data and which patients entered each omics
  analysis; no run numbers. Table S3: differential statistics only. Supplementary PDF: figures.
- Deposited DIA-NN parameter file, logs, run statistics and phosphosite table: run names only.
- Raw file headers (first 100 kB of 001, 030, 043r proteome and 090 phospho): file name, plate well
  and method; no patient, tissue or collection field.

## Not read

- https://github.com/Trulsson/biopsy_vs_resection (the paper's code repository). Access was not
  granted to the annotation session, so its contents are unknown.
- EGA dataset EGAD50000002291 (RNA sequencing, controlled access): not queried.
- The deposited DIA-NN parquet reports were not opened.

## What would unblock it

A table giving, for each run number: patient (Table S1 letter), collection method (biopsy or
resection), tissue (tumour or non-tumour), and the meaning of the `r` / `rr` re-runs. The authors can
supply it; the code repository may already contain it.

## To settle when it is annotated

The paper and PRIDE record name an Orbitrap Exploris 480. The four raw headers read name a
"Q Exactive HF - Orbitrap MS", with 90 min or 60 min SWATH methods, and file names dated 2021-07-28.
Read every raw header before writing `comment[instrument]`.
