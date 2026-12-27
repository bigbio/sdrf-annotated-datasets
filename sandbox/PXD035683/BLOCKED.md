# BLOCKED: PXD035683 - no source names the sample of the six runs

Human esophageal squamous cell carcinoma LC-MSMS.
Paper: Chen Y et al., Cell Death Discovery 2023, 9:399, PMID 37891174, https://doi.org/10.1038/s41420-023-01693-7

`PXD035683.sdrf.tsv` in this folder is a draft. It has the technical values that the sources state.
The sample columns are `not available`. They are not guessed.

## What the deposit contains

- Six Thermo raw files, `LKC-dda1.raw` to `LKC-dda6.raw`, data-dependent acquisition, 13 July 2021.
- A Proteome Discoverer study, `lkc-.pdStudy`. It lists the six files as fractions 1 to 6 of one sample with the name "LKC-dda".

## What is missing

- The cell line or tissue of the sample "LKC-dda", and its treatment.
- If the sample is one culture or a pool of several samples.
- The runs of the published experiment. The paper describes data-independent runs of cells with peptide 58 and control. Its
  supplementary table 4 names them `P58-1.raw` to `P58-3.raw` and `CK-1.raw` to `CK-3.raw`. They are not in the deposit.

The method name in the raw files contains `dda_lib`. So the six runs are probably a spectral library for the data-independent runs.
No source confirms this, and no source says which cells the library comes from.

## What was checked

| Source | Result |
|---|---|
| PRIDE record | "Homo sapiens" and "Cell culture". No cell line. The protocol describes only data-independent acquisition |
| Paper, Methods and legends | uses several cell lines, does not describe data-dependent runs or a library |
| Supplementary files of the paper (2 documents, 2 tables) | no information about the six runs |
| `lkc-.pdStudy` | one sample "LKC-dda", no study factors |
| Headers of the six raw files | sample names equal to the file names, no cell line or treatment |

## Source of the values in the draft

- Instrument, collision energy, MS1 range and charge range: instrument method in the raw files (Orbitrap Fusion Lumos). The PRIDE record names the LTQ Orbitrap Elite, but the raw files and the paper name the Fusion Lumos.
- Tolerances and modifications: Sequest HT settings in `lkc-.pdStudy`.
- Trypsin, dithiothreitol and iodoacetamide: protocol in the PRIDE record and the paper. The protocol is for the published experiment. It is not confirmed for these six runs.
- Fraction numbers: `lkc-.pdStudy`. The fractionation method is not stated.

## To unblock

The authors must say what the sample "LKC-dda" is: cell line, treatment, and one culture or a pool. The six data-independent raw files would also be needed for the published comparison.
