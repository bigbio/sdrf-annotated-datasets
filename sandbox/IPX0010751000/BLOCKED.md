# IPX0010751000 (PXD059796)

BLOCKED: the TMT16 channel-to-sample assignment (which CSF sample sits in which channel of which
batch) is not deposited. No SDRF is provided.

- iProX: IPX0010751000 — https://www.iprox.cn/page/project.html?id=IPX0010751000
- ProteomeXchange: PXD059796 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD059796
- Organism: Homo sapiens. Specimen: cerebrospinal fluid (CSF).
- Instrument (PX): Q Exactive HF (MS:1002523); acquisition: TMT16 shotgun.
- Publication: none linked (PX: dataset with its publication pending).

## What is known

- 180 Thermo `.raw` runs, all named `A2021/2022<date>yuel_NPH_TMT16_b<1..6>_<nn>.raw`: exactly six
  batches `b1`–`b6` with 30 runs each (the run-number suffix runs across the batch, so a batch
  looks like 30 fractions or 30 injections).
- Two Proteome Discoverer protein exports, `A20210315yuel_NPH_TMT16_b1_.xlsx` and
  `A20220507yuel_NPH_TMT16_b2-b6.xlsx`, plus an iProX subproject XML.
- Project description: 73 CSF proteomic samples — 37 pre-operative iNPH, 16 normal elderly
  controls, and 20 intra-operative/post-operative iNPH — profiled to find shunt-prognosis
  biomarkers.

## Why blocked

1. **The channel map is absent.** A TMT16 run carries 16 channels. The two PD exports only carry
   generic channel headers (`Abundance Ratio: (F1, 127N) / (F1, 126)`, `Found in Sample: [S2] F1:
   127N, Sample`); no patient ID, group or time point appears anywhere. 73 samples across six
   TMT16 batches (96 channels) cannot be assigned to channels from the deposit.
2. **The fraction-to-run mapping is absent.** The meaning of the 30-run suffix per batch (fractions
   of one TMT16 experiment vs 30 separate injections) is not stated.
3. **No sample table.** The study design (37/16/20) is a cohort summary; there is no sample sheet
   linking CSF draws to channels, so every per-row characteristic would be invented.
4. **No publication or supplementary table** is linked in PX or iProX to recover the design.

## What would unblock it

- The TMT16 batch/channel → CSF sample table (or the Proteome Discoverer study/design file and the
  search-engine input), plus the definition of the 30-run suffix within each batch.
