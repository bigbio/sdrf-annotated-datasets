# PXD012081: TMT channel map missing

**Update 2026-12-23:** `datasets/PXD012081/PXD012081.sdrf.tsv` now exists. It lists the runs with "not available" for the sample values. The information described below is still missing.

**Status:** blocked.

Dataset: hiPSC-derived insulin-producing cells after Wnt modulation, with adult human islets. Paper: PMC6518024 (PMID 31139151, doi:10.3389/fendo.2019.00293).

## What is missing

No source says which sample is in which TMT channel. The deposit has three TMT 11-plex sets of 12 runs each (36 raw files), so 33 channel assignments are open. It is also not stated which of the three hiPSC lines belongs to which set.

## What is known

- Runs: a04000-a04011 (raw header sample names `HV_01_..`), a04013-a04024 (`HV_02_..`), a04064-a04075 (`HV_03_..b`). The headers give set and fraction, not the content of the channels.
- Design in the paper: three hiPSC lines; conditions S6, S7d7, S7d14, WNT3A, WNT4, WNT5A, WNT5B, WNT5A&5B and TKi; two aliquots of one islet pool per set. That is 9 conditions + 2 islet aliquots = 11 channels, but the order is not given.
- Instrument in all 36 raw headers: Orbitrap Fusion Lumos. The paper and PRIDE say Orbitrap Fusion.
- WNT5B dose conflict in the paper: 400 ng/mL in the methods, 80 ng/mL in the results and Supplementary Table 1.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD012081 - 36 raw and 36 mzIdentML files, nothing else.
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/11/PXD012081/README.txt - links files only.
- Two mzIdentML files, first 200 kB and last 20 kB only (271348_a04000_HV_wt, 271621_a04075_HV_set3B): identifications; no channel or sample description in these parts.
- Header and instrument method of all 36 raw files (first 1.5 MB).
- Paper full text, Figure 4 and Supplementary Tables 1 and 2 (viability; pathway activation scores).

## What would unblock it

A table from the authors with set, TMT channel (126-131C), hiPSC line and condition, or a protein quantification table with labelled channels.
