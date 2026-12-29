# PXD028074: draft, review not passed

Kapb1 silencing in MDCK cells, 20 DDA runs and 4 PRM runs. The sample behind each run comes from the sample name in
the raw file headers and was confirmed, as were the acquisition values, but two independent reviews failed.

**Open important finding**

- Genotype is missing. The deposited search (`2EsiRNA_MGF__F058370_.mzid.gz`) identifies GFP peptides in 19 of the 20 DDA
  runs, so the cells express an EGFP construct. The header names start with "2xE"; the paper has lines with 2xEGFP,
  2xEGFP-NES and 2xEGFP-NLS, and no source says which one was used.

**Open minor findings**

- PRM runs: the deposited file gives +-5 ppm and +-0.01 Da, the draft 10 ppm and 0.02 Da. Matches up to 10 ppm support
  the first value; 0.02 Da is inferred by analogy and needs an `unresolved` conflict.
- `characteristics[disease]`: `normal` may fit better than `not available`.

**Left out:** 005 to 009_JK-KapB1_PRM_C21.raw (Dil1 to Dil5), a dilution series that no source describes.
