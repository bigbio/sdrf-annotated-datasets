# IPX0004230000 (PXD064316)

BLOCKED: the run (Firmiana Exp number) -> patient / proteomic subtype map is not in the public
record. No SDRF is provided.

- iProX: IPX0004230000 — https://www.iprox.cn/page/project.html?id=IPX0004230000
- ProteomeXchange: PXD064316 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD064316
- Organism: Homo sapiens. Material: FFPE small cell lung cancer surgical resections.
  Instrument (PX): Q Exactive HF-X. Publication: Huo Z, et al. *Proteomic Stratification of
  Prognosis and Treatment Options for Small Cell Lung Cancer.* Genomics Proteomics Bioinformatics
  2024;22(2):qzae033. PMID 38961535, doi:10.1093/gpbjnl/qzae033 (open access, PMC11423856).

## What is known

- 225 raw runs = 75 samples x 3 fractions (`F1..F3`), named
  `Exp0xxxxx_{HFx|480}_GHTM_FFPE_30min_800nL_<date>_<100per|15per>_F<n>_R1.raw`.
- The paper analyses 75 surgically resected FFPE SCLC samples and stratifies them into three
  proteomic subtypes (S-I, S-II, S-III), plus separate validation cohorts (52 biopsy, 52
  immunotherapy).
- The only deposited supporting table, `sclc_back_up_list.txt`, has just three columns:
  `Instrument`, `FirmianaExpNo`, `Flag` — no sample ID, subtype or clinical data.

## Why blocked

1. **No run -> sample/subtype map.** The raw names carry only the Firmiana experiment number; the
   paper text does not reference these Exp numbers (`Exp0` occurs 0 times), and the deposited backup
   list contains no sample/subtype assignments.
2. The paper's Table S1 (clinical characteristics) is indexed by study sample IDs, not by Firmiana
   Exp numbers; without the crosswalk the three-subtype factor (the study's core variable) and the
   patient metadata cannot be assigned to runs.
3. Assigning subtype by run order would be fabrication.

## Unblock

The author's crosswalk between Firmiana Exp numbers / raw file names and the study sample IDs and
proteomic subtypes (S-I/II/III), or a sample sheet with that mapping.
