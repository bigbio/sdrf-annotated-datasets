# PXD030419: 9 of 102 raw files blocked (dataset incomplete, for sandbox)

| Raw files | Reason | What would unblock |
|---|---|---|
| 2833_MC_1_2, 2_2, 3_2, 4_2, 1_3, 2_3, 3_3, 4_3 (.raw) | Protein tables support CPEB2 bait, but no source says which of j=2 and j=3 is BirA-CPEB2 or CPEB2-BirA. The HA tag peptide at j=2 is a match-between-runs hit in two replicates only, at a level comparable to one in a BirA control. | The authors' sample sheet (SampleNames.txt read by their R code), or another run-to-construct map. |
| 2833_MC_1_7.raw | No detectable CPEB4 or other bait; identity rests only on its position in the replicate grid. It may be a failed pull-down, a control or another sample. | The same sample sheet, or confirmation from the authors. |

The other 19 runs of batch 2833 are in PXD030419-cpeb234.sdrf.tsv.
