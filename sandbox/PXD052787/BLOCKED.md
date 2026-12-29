# PXD052787: blocked, run to donor/group map not established

"MASH human liver - secreted proteome" (medium from cultured precision-cut human liver slices; DIA, Q Exactive HF-X).
Paper: De Nardo et al., Cell Rep Med 2025, https://doi.org/10.1016/j.xcrm.2025.102085 (PMC12147855).

No SDRF was built. Nothing read so far says which raw file belongs to which donor or histology group
(no pathology, MASL, MASH).

## What was checked

- PRIDE record and file list: 106 DIA raw files (`20191016_QEHFX4_BenP_A1` to `_I10`), 5 DDA raw files and
  `SpectronautRESULTS.sne` (45 GB). The paper reports 96 donors for the liver-secreted proteome, so the raw
  file count does not match the donor count.
- Raw file headers of A1, D7 and I10 (ranged download): file name, method and a vial position only; no donor
  code or group.
- Paper text and supplementary tables. Table S11 gives group sizes and summary characteristics. Table S12
  (`mmc7.xlsx`) has one column per sample, headed only by group (`Normal`, `MASL`, `MASH`; 95 columns), with
  no donor or run identifier.
- Code repository linked by the paper (https://github.com/willdepower/MASH_human_liver_plasma_proteomics):
  analysis scripts only, with no sample sheet.
- `SpectronautRESULTS.sne`, first 60 MB and last 200 MB: the search log lists all 106 run names; no
  condition or donor annotation was found in these parts. The rest of the file was not read.
- File lists of the sibling plasma datasets PXD052784 and PXD052798 (different samples and runs; not a
  source for this map).

## What would unblock it

- A run table from the authors: raw file name, donor code (or anonymous ID), histology group, and which of
  the 106 runs are repeats, controls or excluded.
- Or the Spectronaut condition setup / run overview exported from `SpectronautRESULTS.sne` (needs
  Spectronaut or the full 45 GB file), if the authors set conditions there.

Plate position, file order, group sizes and protein abundance are not used to assign groups.
