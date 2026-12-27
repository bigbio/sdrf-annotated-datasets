# PXD009198 - BLOCKED (no channel-to-sample map)

**Project:** MC1R stabilizes the podocyte actin cytoskeleton (Bergwall et al., Sci Rep 2018, doi:10.1038/s41598-018-34004-7, PMC6200758). Mouse conditionally immortalized podocytes overexpressing MC1R, treated with BMS-470539; Orbitrap Fusion, TMT, phospho-enriched and total proteome.

## What the deposit contains
- 45 raw files: total proteome `Fusion_161116_123-134`, `Fusion_161206_12-23`, `Fusion_161206_43-54` (3 sets x 12 fractions); phosphoproteome `Fusion_161206_29,30` + `161212_51`, `161206_33,34` + `161212_54`, `161206_37,38` + `161212_57` (3 sets x 3 runs).
- 6 Proteome Discoverer 1.4 `.msf` files, one per set and analysis.

## Why no SDRF is proposed
No source states which reporter channel is which sample, time point or replicate.
- Paper methods and supplement (PDF; its tables list pathway analyses at 5, 10, 30 and 60 min): no channel or sample table.
- PRIDE record: no design or sample sheet.
- `2456_Phospho_Set1_incl_Fusion_161206_29_30_161212_51.msf`: stores a "TMT 10plex" quantification method with channel numbers only, no sample names.
- The paper states 6-plex TMT, but in that file nine channels carry reporter signal (126, 127N, 128N, 128C, 129N, 129C, 130N, 130C, 131; 127C near zero). Even the reagent set is therefore unsettled.
- The other five `.msf` files were not opened.

## Search settings read from that `.msf` (for a later annotation)
Mascot, SwissProt (Mus musculus), Trypsin, 0 missed cleavages, 5 ppm precursor, 500 mmu fragment; static TMT6plex (K, N-term) and Methylthio (C); variable Oxidation (M), Phospho (ST), Phospho (Y); reporter quantification on HCD MS3 spectra.

## What would unblock it
A table from the submitters giving, for each of the three TMT sets, the sample (treatment, time point, replicate) in every used channel, and the TMT kit used.
