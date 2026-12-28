# PXD015620-human: annotation report

Templates: ms-proteomics v2.0.0, human v1.1.0, cell-lines v1.1.0 (human cell line, DDA). No affinity-proteomics layer: this is affinity purification followed by MS, not an affinity-reagent assay platform.

40 rows: HCT116 cells; GFP or HSF1-GFP; 37 C or 42 C heat shock; GFP or NELF (control) RNA aptamer; 5 biological replicates per condition.

## Run to condition mapping (the main thing to check)
The deposit does not state the condition per run. File names are apt<r>-<n>. Each Mascot .dat names its run; peptide hits (score >= 25) per protein were correlated with the 40 spectral-count columns of supplementary Table S1a and assigned one-to-one. All 40 runs have their assigned column as best match (Pearson r 0.907-0.989; smallest margin over another condition 0.009, apt3-7), and the result is fully regular:

| n | genetic modification | temperature | aptamer |
|---|---|---|---|
| 1 | GFP | 37 C | GFP |
| 2 | GFP | 37 C | NELF |
| 3 | HSF1-GFP | 37 C | GFP |
| 4 | HSF1-GFP | 37 C | NELF |
| 5 | GFP | 42 C | GFP |
| 6 | GFP | 42 C | NELF |
| 7 | HSF1-GFP | 42 C | GFP |
| 8 | HSF1-GFP | 42 C | NELF |

r equals the column position within the condition and the mgf folder "Sample <r>"; it is used as the biological replicate (the paper reports five independent biological replicates).

## Technical metadata
Q Exactive HF-X (raw headers and paper; PRIDE field says Q Exactive). Trypsin; HCD 28% NCE; 10 ppm / 0.5 Da. Methylthio (C) fixed; Oxidation (M) and Deamidated (NQ) variable (Mascot headers); Acetyl (K) and Phospho (S,T) variable in the paper's additional searches.

## Open points
- Ancestry, cell type: not available.
- "HCT 116" (Cellosaurus name) is reported by the validator as not found in CLO/BTO/EFO.
