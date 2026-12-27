# PXD046632: BLOCKED (no run-to-sample mapping)

## Reason
The 32 deposited RAW files are named only `220401_HS-1` to `220401_HS-32`. No source that was read says which
strain (HelD-FLAG LK_2651, untagged LK_2980, or possibly RNAP-FLAG LK_1468), growth phase, benzonase treatment
or replicate any run belongs to. Without that, no SDRF row can be written for any run.

## Sources read
- PRIDE project record and file list: the deposit has RAW, mzML, MaxQuant apl/secpep/apar files and one mzTab;
  no experimental design, summary or sample sheet.
- mzTab metadata: `ms_run` entries point to Andromeda apl chunks, with no sample or assay description.
- Article full text (Europe PMC PMC11464796, doi 10.1038/s41467-024-52891-5).
- Europe PMC supplementaryFiles: Supplementary Information, description of additional files, peer review file and
  Source Data. Supplementary Tables 1-2 and Source Data Figure 1b list proteins, enrichment and p values only.
  The movies and MOESM8 were not searched for a run table.
- First 64 KiB of each of the 32 RAW files: original file name, vial position and method `120Grad_01.meth`;
  no sample name or condition was found. Vial positions repeat across runs (for example RB1) and do not identify samples.

## Also inconsistent
The paper reports the HelD-FLAG against No-Tag analysis from three biological replicates, while the PRIDE data
processing protocol mentions "three of four biological replicates". A benzonase-treated and an untreated dataset
were searched together. The design therefore cannot be reconstructed from the run count.

## What would unblock it
A table from the authors (or the MaxQuant `experimentalDesign` / `summary.txt` with sample names) giving, for each
of HS-1 to HS-32: strain/bait, growth phase and harvest time, benzonase treatment, and biological replicate.
