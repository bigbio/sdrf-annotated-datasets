# IPX0003216000 (PXD026918)

BLOCKED: the TMT10 channel-to-sample map and the meaning of the run/fraction file names are not
deposited, and the available design statements contradict each other. No SDRF is provided.

- iProX: IPX0003216000 — https://www.iprox.cn/page/project.html?id=IPX0003216000
- ProteomeXchange: PXD026918 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD026918
- Publication: An H, Tao W, Liang Y, Li P, Li M, Zhang X, Chen K, Wei D, Xie D, Zhang Z.
  *Dengzhanxixin Injection Ameliorates Cognitive Impairment Through a Neuroprotective Mechanism
  Based on Mitochondrial Preservation in Patients With Acute Ischemic Stroke.*
  Front Pharmacol 2021;12:712436. PMID 34526899, doi:10.3389/fphar.2021.712436 (open access).
- Organism: Rattus norvegicus (Sprague-Dawley). Specimen: brain tissue around the ischemic core.
- Instrument (PX): Orbitrap Fusion Lumos (MS:1002732); HCD; Proteome Discoverer 2.4 / Sequest HT.

## What is known

- 39 Thermo `.raw` files named `1466-<n>_<k>.raw` with n = 1–10 and k = 1–4; `1466-3_3.raw` is the
  only missing member of the 40-file grid.
- Four PD search results (`1466-1.pep.xml` … `1466-4.pep.xml`); `1466-1` searched the ten files
  `1466-1_1.raw` … `1466-10_1.raw` together.
- Four `TMT results N.rar`, each holding a PD peptide-group export and
  `Protein quantitation N（大鼠脑组织）.xlsx`, whose columns are PD's generic channel labels
  `F1: 126, Sample` … `F1: 131, Sample` (ten channels: 126, 127N, 127C, 128N, 128C, 129N, 129C,
  130N, 130C, 131).
- Search settings (from `1466-1.pep.xml`): Trypsin (Full), 2 missed cleavages, carbamidomethyl C
  static, TMT (229.163 Da) on N-term and K static, oxidation M dynamic, acetyl/Met-loss N-terminal
  dynamic; Sequest HT 10 ppm / 0.02 Da (the Spectrum Files summary section says 20 ppm / 0.5 Da).
- Paper: only the model and DZXI groups were profiled, "four replicates in each group" (8 samples);
  in vivo n = 15/group across sham, model, DZXI and edaravone.

## Why blocked

1. **No channel → sample assignment.** Every export carries only PD's generic `[S1] … [S10]`
   channel labels. An SDRF requires one row per (source, channel); inventing which channel is
   model-1, DZXI-2, etc. would corrupt the comparison.
2. **The design statements conflict.** Paper: 8 proteomics samples (4 model + 4 DZXI). iProX
   subproject: `sampleVal = 36`, `replicateVal = 4`. Four TMT10 runs offer 40 slots; neither the 8
   nor the 36 can be placed without the design file.
3. **Run/fraction semantics are ambiguous.** Each `1466-<n>_<k>` set is searched as one PD
   experiment, but the quant export shows a single "F1" fraction with ten channels, so whether `n`
   indexes ten fractions of one TMT run or ten separate injections is undocumented.
4. **The search configuration contradicts itself** (TMT6plex label vs ten quant channels; 10 vs
   20 ppm precursor tolerance), so even the label metadata cannot be taken at face value.

## What would unblock it

- The PD study/design file behind `Protein quantitation N.xlsx` (channel → animal/group), and a
  statement of what `1466-<n>_<k>` indexes (fraction vs sample; run vs replicate).
