# BLOCKED (partial): IPX0003988000 (PXD031021) — TMT subproject IPX0003988002

`datasets/IPX0003988000/IPX0003988000-pulldown.sdrf.tsv` annotates the label-free GA-probe pull-down
subproject IPX0003988001. The TMT subproject IPX0003988002 is not annotated:

- 60 raw files = 30 high-pH fractions x 2 runs of a TMT10 experiment that used 9 channels
  (WT-1..3 DMSO control, GA-1..3 100 uM GA, KO-1..3 SHMT2 knockout).
- The subproject record names the nine samples and the plex size but **does not map any sample to a TMT
  channel**, and no MaxQuant experimental-design file, mqpar with labels, or MaxQuant output is deposited
  for this subproject.
- Assigning channels (126..130C) to WT/GA/KO samples would be fabrication.

## Unblock

The TMT design (channel -> sample) or the MaxQuant `experimentalDesignTemplate.txt`/`mqpar.xml` for the
9-plex labeling.
