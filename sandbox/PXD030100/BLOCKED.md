# PXD030100 is blocked

Reason: it is not stated whether the repeated runs of 34 of the 64 RAW files are biological replicates or repeat analyses of one sample.
Unblock: the submitter (or the authors of doi:10.1016/j.molcel.2026.06.003) states, for each group listed as "not stated" below, whether runs 1, 2 and 3 (or 1 and 2) are independent biological samples or repeat injections of one sample.

## What the public record establishes

Preprint of the study (https://www.researchsquare.com/article/rs-1083624/v1), legend of Figure 3A: the EZH2 co-immunoprecipitation lists from C006-M1, LM-MEL28:B4:F3, IGR37, A375 and LM-MEL45 cells are "all data derived from n=3 biological replicates". The B4:F3 comparison reported in the preprint's supplementary table is the MG arm (B4F3_MG vs IgG).

| Group (deposit file names) | RAW files | Biological replication |
|---|---|---|
| C006: EZH, IgG | 6 | stated (n=3) |
| B4F3: MG, MG_IgG | 6 | stated (n=3) |
| IGR37: EZH2, EZH2_IgG | 6 | stated (n=3) |
| A375: EZH, IgG | 6 | stated (n=3) |
| LM (LM-MEL45): EZH, IgG | 6 | stated (n=3) |
| IGR37: MG, IgG_MG | 6 | not stated |
| A375: MG_EZH | 3 | not stated |
| LM: MG_EZH | 3 | not stated |
| B16: Cyto, Cyto_IgG | 6 | not stated |
| B16: Nuclear, Nuclear_IgG | 6 | not stated |
| Tumor1 (PDX): EZH, IgG | 6 | not stated |
| BM: EZH, IgG (runs 1-2) | 4 | not stated |

Run suffixes and run counts were not taken as evidence of biological replication.

## Other points to settle

- The preprint describes CD34+ bone marrow progenitor cells, while the deposit (txt_BM_CD36.7z) and a preprint supplementary table say CD36+. The submitter should confirm the cell population.
- "MG" is read as MG132 treatment from the preprint's reagent list; dose and duration were not found in the text searched.
- The published article was not open access; only the preprint and its supplementary tables were read.

## Technical settings already checked (MaxQuant txt archives in the deposit)

MaxQuant 1.6.5.0, nine separate searches, each with match between runs. Trypsin/P, up to 2 missed cleavages. Fixed: Carbamidomethyl (C). Variable: Oxidation (M), Acetyl (Protein N-term). Fragment tolerance 20 ppm (FTMS). SwissProt human for the human samples and SwissProt mouse for B16. Instrument per the PRIDE record and preprint: Q Exactive HF. Label-free, data-dependent acquisition, no fractionation.
