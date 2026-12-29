# PXD015185: BLOCKED

## Reason
16 of the 22 raw files (2010 LTQ Orbitrap runs) cannot be mapped to experimental conditions.
The study compares Ssa1 modifications in untreated yeast and yeast heated at 37 C for 30 min.
No source read says which of these runs is which:

- Run names, raw-header sample descriptions, Scaffold biological-sample names and the PRIDE
  README give only the labels "Andy 1A-1C", "Andy 2A-2C" and "Andy3 IR1, IR2, NIR1, NIR2".
- "IR" and "NIR" are not defined anywhere (not in the paper, supplement or record).
- The PRIDE record, the article, its supplement (PDF and interactome spreadsheet) and the deposited
  Mascot and Scaffold files do not state strain, temperature or purification for these runs.

## What would unblock it
The submitter or corresponding author states, for each of Andy 1A-1C, Andy 2A-2C and Andy3
IR1/IR2/NIR1/NIR2: yeast strain, temperature or other treatment, what IR and NIR mean, what was
purified, and which samples are biological replicates. Also useful for the six interactome runs:
whether Fwd n and Rev n come from the same cultures.

## Partial file
PXD015185-interactome.sdrf.tsv covers the six Q Exactive 18O runs only. It is not a complete
annotation of the dataset and has not been independently reviewed.
