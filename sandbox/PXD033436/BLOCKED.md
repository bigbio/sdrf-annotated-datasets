# PXD033436 - BLOCKED

**Project:** Impact of graded calorie restriction on mouse liver protein expression.
**Paper:** Wang et al., J Gerontol A 2023, PMID 36757838, doi:10.1093/gerona/glad017 (PMC10329235).

## What the deposit and paper support
- *Mus musculus* C57BL/6, male, liver; 48 mice, 6 diet groups of 8 (24AL, 12AL, 10%CR, 20%CR, 30%CR, 40%CR), allocated at 20 weeks of age, 3 months of restriction.
- Trypsin (FASP), 8-plex iTRAQ, off-line reversed-phase fractionation, TripleTOF 5600, ProteinPilot 4.5.
- 80 `.wiff` files (plus `.wiff.scan`): runs 1-8, fractions F1-F10 each.
- One ProteinPilot protein summary and one FDR workbook per run. All eight summaries report the ratios 113-119 over 121.

## Why no SDRF is proposed
No source states which mouse, or which diet group, was labelled with which iTRAQ channel in which run. It is also not stated what occupies channel 121 (the ratio denominator) or how the 64 channels of eight 8-plexes hold 48 mice. Any channel-to-sample assignment would be invented.

## What was checked
- PRIDE project record and file list, including `checksum.txt`: no sample sheet or design file.
- Paper full text: Methods give group sizes and "8-plex iTraq-reagents"; no channel, run or pooling layout. The data availability statement names only PXD033436.
- Supplementary PDF (`glad017_suppl_supplementary_material.pdf`): correlation tables and figure legends; no channel table.
- ProteinPilot summary headers (all 8 runs) and the run 1 FDR workbook: channel numbers only, no sample names.
- The F1 `.wiff` of each of the 8 runs: the sample entries read from them hold generic names (such as `Sample054` or `sample069`), the file name and the method name `iTRAQ_0329.dam`; no channel annotation.
- `sdrf-tools channel-evidence PXD033436` did not complete (request to www.ebi.ac.uk timed out), so the sources above were read directly.

## What would unblock it
A table from the submitters: for each of runs 1-8, the sample in each of channels 113, 114, 115, 116, 117, 118, 119 and 121 (mouse ID and diet group, or pool/reference/empty). Once that exists, the technical columns can be filled from the deposit.
