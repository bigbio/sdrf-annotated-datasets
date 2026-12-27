# PXD059172: BLOCKED

A Proteogenomic View of Synchronous Endometrioid Endometrial and Ovarian Cancer
(PMID 40145935, PMC12203618, doi:10.1158/1078-0432.CCR-24-1763).

## Reason

The deposit does not contain the raw data of the study samples, and the raw data it does contain
cannot be tied to a described biological sample.

- PRIDE holds two files: `Rawfiles_FractionatedLibrary.rar` (53.9 GB) and `MaxQuant_results.zip`.
  Submission type is PARTIAL.
- The RAR file headers show acquisition files for six runs only, all peptide library fractions
  (F3 to F8). Folders for F9 to F16 are present but empty. There are no tumour or stroma runs.
- The MaxQuant `summary.txt` lists 168 runs: 153 sample runs (`SA_002` to `SA_171`) and 15 library
  runs (F1, F3 to F16). None of the 153 sample runs, and only 6 of the 15 library runs, are deposited.
- The library is not described in the PRIDE record, the article, the supplementary figures and
  legends, or the supplementary tables. Which patients, organs or compartments went into it is
  unknown, so `organism part` and `disease` cannot be established for the six deposited runs.

## Deposited runs (inside the RAR)

| run folder | library fraction |
|---|---|
| `20190614_Tims1_nLC10_FaCo_AF22_SA_Library_F3_C2_1_284.d` | 3 |
| `20190614_Tims1_nLC10_FaCo_AF22_SA_Library_F4_D2_1_285.d` | 4 |
| `20190614_Tims1_nLC10_FaCo_AF22_SA_Library_F5_E2_1_286.d` | 5 |
| `20190614_Tims1_nLC10_FaCo_AF22_SA_Library_F6_F2_1_287.d` | 6 |
| `20190614_Tims1_nLC10_FaCo_AF22_SA_Library_F7_G2_1_288.d` | 7 |
| `20190614_Tims1_nLC10_FaCo_AF22_SA_Library_F8_H2_1_289.d` | 8 |

The fraction numbers are read from the run names.

## Sources checked

- PRIDE project record and file list.
- `MaxQuant_results.zip`: `parameters.txt`, `summary.txt`, `Sample_annotation.txt`
  (the large result tables were not read).
- RAR file headers, read by HTTP range requests (no raw data downloaded).
- Article full text (NCBI efetch of PMC12203618; Europe PMC refuses full-text XML as not open access,
  and its supplementaryFiles request returned no archive).
- Supplementary figures and legends and Supplementary Tables 1 to 6 (figshare).
- No linked code or data repository is named in the article beyond PXD059172.
- No existing annotation or duplicate found in `datasets/` or `sandbox/` (text search for the
  accession and title).

## What would unblock it

1. The submitters add the sample raw files (`SA_002` to `SA_171`) to PXD059172. The deposited
   `Sample_annotation.txt` already maps each `SA_` identifier to patient, tumour type (EEC, EOC,
   SEOC), organ, collection site and compartment, so annotating them would be straightforward.
2. The submitters describe the composition of the fractionated library (source samples, organ,
   compartment, pooling), and ideally add fractions F1 and F9 to F16.

Item 2 alone would allow an SDRF for the library fractions only.
