# PXD030159 - BLOCKED

**Project:** Cubilin is a Novel Target Antigen in Anti-Brush Border Antibody Disease (human, immunoprecipitation + DIA).
**Publication:** Morelle et al., Kidney Int 2022;101(5):1063-1068, PMID 35276203, https://doi.org/10.1016/j.kint.2022.02.021

## What the deposit contains

- 8 `.mzML` files named `Arkana_032521_Sample_02` to `_07`, `_09` and `_24`, converted from Thermo RAW
  (Orbitrap Exploris 480, from the mzML header), with matching `.dia` and `.dia.elib` files.
- One Scaffold DIA project, `Arkana_032521_upload.sdia`.

## Why no SDRF is proposed

No source read says what any of the 8 runs is: which run is the patient with LRP2-negative anti-brush
border antibody disease, which are controls, what antibody or serum each immunoprecipitation used, or
whether any runs repeat a sample. The deposited file names carry only sample numbers. Disease status and
the factor value would have to be invented.

## Sources checked

| source | result |
|---|---|
| PRIDE project record and file list | Protocol and settings only; no sample sheet. |
| Publication | Subscription only; Europe PMC lists no open full text, no PMC copy and no supplementary files, and holds no abstract. |
| mzML header of `Sample_02` | Sample list holds only the name `1`. |
| Scaffold DIA project `.sdia` (tables `MSSample`, `Categorization`, `Attribute`, `AttributeToSample`) | Sample names are the file names; the three category and attribute tables returned no rows. |
| `Sample_02.dia.elib` metadata | Search settings and file names only. |

PubMed (`eutils.ncbi.nlm.nih.gov`), `pmc.ncbi.nlm.nih.gov` and Unpaywall are refused by the session network
policy and were not read. Protein abundances were not used to assign samples.

## What would unblock it

A run-to-sample table from the article or the submitter: for each of the 8 files the sample (patient or
control, or other), the antibody or serum source and the antigen source used for the immunoprecipitation,
and any replicate relationship.

## Technical settings already found (for a later annotation)

Orbitrap Exploris 480 (`MS:1003028`); DIA; trypsin (`[KR]|{P}`, 1 missed cleavage); carbamidomethyl C as
the only modification in the library search; precursor tolerance 10 ppm and fragment tolerance 25 ppm
(Scaffold DIA identification parameters).
