# PXD030633 - BLOCKED

**Project:** Cellular Protein Client Recovery by Human Hsp40s DNAJB1 and DNAJB8 (HEK293T, TMT AP-MS)
**Publication:** Montoya et al., Anal Bioanal Chem 2024, PMID 38850318, PMC11271386
**Reason:** no source states which sample each reporter channel holds in the 4-plex experiments (DNAJB1 and DNAJB8, WT or J-domain mutant, with or without DSP crosslinker).
**Unblock:** a table from the submitters giving, for each of the 25 experiments, the TMT reagent of every channel, its bait, crosslinker concentration, temperature, lysis buffer and biological replicate, and the figure the experiment belongs to.

## What is missing

1. 4-plex channel map. The paper's Fig. 3A shows four coloured tags for DNAJB8 (WT, WT+DSP, H31Q, H31Q+DSP) without reporter numbers; no schematic for the DNAJB1 4-plex (Fig. 5, Fig. S7) gives a channel order.
   - `psm_MM-IV-158_...`, `psm_MM-V-63_...` (DNAJB8), `psm-MM-IV-148-149-...`, `psm_25_MM-V-22_...`, `psm_26_MM-V-26_...`, `psm_MM-V-72_...` (TBS), `psm_MM-V-108_...` (RIPA) (DNAJB1): reporter columns are named `1` to `10`; the signal is in columns 3, 5, 7 and 9.
   - `psm_MM-IV-159_...` and `psm_MM-IV-167-174_...`: columns 3, 5, 7, 9 are named WT, WT, QPD, QPD; the DSP state of each is not stated.
2. Allocation of experiments to the paper's replicates. Fig. 5 reports three DNAJB1 replicates, but more than three DNAJB1 4-plex experiments are deposited (IV-148, IV-167, V-22, V-26 and, by name RIPA, V-108). Which were used, and what V-22 ("HPD-QPD") and V-26 ("MM_v_32") hold, is not stated.

Bait reporter intensities and the bar charts of Fig. 3B and 5A suggest an order, but that is inference from the data and was not used.

## What is established (useful once the table exists)

- 633 files: 304 Thermo RAW, 304 mzML, 25 PSM tables (one per experiment). Runs are MudPIT salt steps (the `10C`, `90C` suffixes are salt fractions, not temperatures).
- 6-plex layouts from the paper's schematics, reporters 126 to 131 in order:
  - Bait vs mock (Fig. 2A, Fig. 4): three mock (eGFP), then three bait (V-70, V-109, V-110, V-113, V-114, V-120; V-147 and V-150 by their names).
  - Heat shock, DNAJB8 H31Q (Fig. 6A): 37, 40, 43, 45, 47 C, mock at 47 C (V-122, V-145, V-146).
  - Heat shock, DNAJB8 WT (Fig. 6D): 37, 39, 41, 43, 45, 47 C (V-68, V-75, V-76). The Fig. 6E axis shows 40 where Fig. 6D and Table S5 say 41.
  - DSP concentration series (Fig. S2B, S4B): increasing crosslinker; concentrations 0, 0.25, 0.5, 1.0, 1.5, 2.0 mM are listed in Fig. S2C and S4C (m-4-16, V-65).
- The methods describe variable and fixed modifications differently from the deposited PSM tables, which also carry Met oxidation (15.9949) and Ser TMT (229.1629). Precursor tolerance is 20 ppm in PRIDE and 1 Da in the paper.

No partial SDRF was written.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD030633 and `/files/all`
- Headers and reporter columns of all 25 PSM tables: https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/03/PXD030633/
- Paper full text and supplementary files (Europe PMC, PMC11271386), including the figures of the supporting information
- Preprint 10.1101/2022.03.31.485989: the publisher site refused the full-text request (HTTP 429), so it was not read
