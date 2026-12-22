# IPX0016696000 (PXD077365)

BLOCKED: the twelve runs are fractions of one TMT-16 experiment and no source gives the
channel-to-sample assignment. No SDRF is provided.

- iProX: IPX0016696000 — https://www.iprox.cn/page/project.html?id=IPX0016696000
- ProteomeXchange: PXD077365 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD077365
- Organism: Homo sapiens, JHH-7 liver cancer cells. Instrument: Q Exactive HF-X.
- Publication: Lu X et al., *Nature* 2026, doi:10.1038/s41586-026-10613-5 (PMID 42271059, PMC13372664).

## What is known

- Twelve `.raw` files `CangYong_QE_HFX_20210916_50cm_120min_16TMT_J1`…`J12` — the 12 fractions of
  one 16-plex TMT pool.
- Protocol: WT JHH-7 and CRBN-knockout JHH-7 cells treated with compound pools, biological
  triplicates, 1 µM for 2 h; TMT labelling; PD 3.0 search.
- The deposited `J-original.xlsx` (PD export) carries only generic channel columns
  (`Abundance Ratio: (F1, 127N) / (F1, 126)` …), no sample labels.
- The paper describes the screen (CRBN WT vs KO, compound pools) but gives no channel map.

## Why blocked

1. **No channel → sample map.** A 16-plex has 16 samples across the WT/KO and compound-pool arms;
   neither the deposit, the protocol nor the paper says which channel holds which sample.
2. **Fractions only.** The 12 runs are fractions of the same plex, so without the channel map a row
   cannot be attributed to a condition.

## What would unblock it

- The TMT-16 channel → (genotype, compound, replicate) table or the Proteome Discoverer study file.
