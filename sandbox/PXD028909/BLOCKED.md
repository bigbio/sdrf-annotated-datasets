# PXD028909 - BLOCKED

**Project:** Thiosulfate sulfurtransferase (Tst) knockout mouse liver: iTRAQ 8-plex proteome and persulfidome.
**Publication:** https://doi.org/10.1016/j.celrep.2021.109958 (PMID 34758301, PMC8595646).

## What the deposit contains (100 raw files)
- 98 Q Exactive files `1506{22,24,25,27}_o2_*_mo_i{1,2,3,4}_<fraction>.raw` (iTRAQ 8-plex, ERLIC fractions, four
  series), with four Mascot exports (`F015133`, `F015135`, `F015136`, `F015137`; CSV and XLSX).
- 2 Q Exactive HF files, `UM_Q_50cm_2017_0745.raw` and `UM_Q_50cm_2017_0748.raw`. Their sequence headers read
  "Banerjee / WT - 3" and "Banerjee / KO - 3".
- `Copy_of_Persulfidation_All_MS_data.xlsx` (label-free columns WT_1-3, KO_1-3) and seven `pr160523_*_IP_*.xls`
  tables (runs `160520_o2_*_mo_IP_*.raw`, which are not deposited).

## Why no SDRF is proposed
The study has 4 groups (Tst-/- or C57BL/6J, high-fat or control diet) with 4 mice each. No source read states
which iTRAQ channel (113-119, 121) of which series carries which mouse or group, or how the four series `i1`-`i4`
relate to the 16 mice (four series of 8 channels are 32 channel slots). The Mascot exports report only ratios to
channel 113. The paper says only that iTRAQ labels are confounded with the groups.

The two persulfidome files can be identified as WT and KO replicate 3, but they cover 2 of 100 raw files (and 2 of
the 6 samples in the persulfidation table), so they were not written as a stand-alone SDRF.

## Sources tried
- PRIDE record and file list; all deposited CSV, XLSX and XLS result files (headers, sheet names, text cells).
- Full text and supplements `mmc1.pdf` (text search) and `mmc2.xlsx` (GO term tables) and `mmc3.pdf` (article plus
  supplement, text search) from the PMC open-access set; no channel table found.
- First 1.5 MB of one raw file of each iTRAQ series and of both `UM_Q` files: no channel or group assignment for
  the iTRAQ files.

## What would unblock it
The iTRAQ channel-to-mouse table for each of the series `i1`-`i4` (and what the series are: separate 8-plexes or
repeat analyses), from the authors or the statistical analysis input (FIOS).
