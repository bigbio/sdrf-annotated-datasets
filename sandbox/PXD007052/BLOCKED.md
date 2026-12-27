# BLOCKED: PXD007052

96 raw files in four or more designs: two TMT10 experiments (tumor/peritumor and center/periphery, 16 fractions each), one TMT6 spatial experiment (MDmix_TMT_1-16), DIA sector runs (DIA-1A..2C), mouse LFQ and library runs.
Blocking points:
1. TMT10: no source gives channel -> specimen/region. Fig. 1A shows the pairing schematically without reporter channels; the deposited PSM exports label channels only Sample/Control; supplement peptide/protein tables carry channel numbers only.
2. TMT6: no channel -> sector (TS1-TS3, TC, PT) statement.
3. DIA file letters (1A-1E, 2B, 2C) are not defined against sectors; mouse runs are not mapped to genotypes in any source read.
Tried: paper full text (PMC5880102), supplementary tables and PDF, deposited PSM export headers. The multi-GB .msf files were not opened.
Unblock: author channel and run sheet, or the PD study definition from the .msf files (range-read) if it names samples.
