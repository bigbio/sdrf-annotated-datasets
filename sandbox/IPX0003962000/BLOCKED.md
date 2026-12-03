# IPX0003962000 (PXD030946)

BLOCKED: the caffeine dose levels are encoded only as opaque run-name codes, and the paper that
defines them is closed access. No SDRF is provided.

- iProX: IPX0003962000 — https://www.iprox.cn/page/project.html?id=IPX0003962000
- ProteomeXchange: PXD030946 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD030946
- Organism: Homo sapiens (HepG2 cells). Instrument (PX): Q Exactive HF. Acquisition: DDA.
- Publication: Li Y, et al. *Using transcriptomics, proteomics and phosphoproteomics as new approach
  methodology (NAM) to define biological responses for chemical safety assessment.* Chemosphere
  2023. PMID 36427571, doi:10.1016/j.chemosphere.2022.137359 (closed access; no PMC/OA copy).

## What is known

- PX description: HepG2 cells treated with 6 doses of caffeine for 24 h.
- 63 raw runs = 7 dose codes (`0`, `001`, `01`, `1`, `10`, `100`, `1000`) x 3 replicates x 3 fractions
  (`F1..F3`), named `0000_XP_LKX_24_<dose>_<rep>_F<frac>_...DDA...`.
- Non-raw files include MaxQuant outputs (`mqpar.xml`, `parameters.txt`, `summary.txt`,
  `proteinGroups.txt`, etc.) and `tables.pdf`, which turned out to be the MaxQuant column
  documentation, not a study design table.

## Why blocked

1. **The dose -> concentration map is not public.** The run codes `0/001/01/1/10/100/1000` are not
   explained by the PX record; the paper that defines the multi-dose design is closed (no PMC, no
   open full text), and the deposited MaxQuant outputs contain no concentration/design table.
2. The dose is the designed variable of the study, so a `factor value[dose]` cannot be written
   without the concentration values; the code strings are not concentrations.
3. Other design details (fractionation chemistry for F1-F3, exact treatment protocol) are likewise
   in the closed paper.

## Unblock

The paper's Methods/design table (or an author statement) giving the caffeine concentration for each
dose code and the fractionation method. Do not infer concentrations from the code strings.
