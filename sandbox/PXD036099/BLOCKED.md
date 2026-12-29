# PXD036099 - BLOCKED (no-channel-map)

Reason: The deposit is one iTRAQ 8-plex experiment (deposited Mascot search: QUANTITATION=iTRAQ 8plex) comparing Streptomyces albulus M-Z18 (parent) with WG-608 (mutant). No source read states which reporter channel (113-119, 121) holds which strain or culture, or which channels are used. The paper mentions three separate fermentations but does not tie them to channels.

Unblock: The submitter provides the channel table for the 8-plex (reporter mass -> strain, biological replicate, pooled/unused channels) and confirms that 19P1162_1 to 19P1162_20 are the 20 high-pH fractions of that single plex, and which mass spectrometer acquired them.

## Checked

- PRIDE record and file list: 5 tar.gz raw archives, mgf, Mascot dat and packing scripts; no design file or sample sheet. raw.sh lists 20 raw files, 19P1162_1.raw to 19P1162_20.raw.
- Publication (PMC10157215, doi 10.3389/fmicb.2023.1123050): only says each sample was labelled with iTRAQ reagent; no channel or reporter numbers.
- Supplement Data_Sheet_1.docx: figure legends, primer tables and protein fold-change tables; no channel map.
- dat.tar.gz, first member F19FTSECKF2912_J200316022_rep1.dat (parameters, masses, quantitation sections): 8plex method with all ratios over 113 (the default form of the method, no sample names). A ratio denominator does not identify a sample.

## Not checked

- Raw file headers and the mgf archive (spectra carry no sample assignment).
- dat.tar.gz was not listed to its end (transfer exceeded the time limit after the first member), and only the start of the dat file was read.
- BioProject PRJNA869557 (the transcriptome deposit) was not opened; it cannot define iTRAQ channels.

## Conflicts for a future annotation

- Instrument: PRIDE record says Q Exactive HF; paper says Orbitrap Fusion Lumos; the path in QE_run.sh and the search database path contain LUMOS/LUMS.
- Organism: PRIDE record says Streptomyces sp. A494 Ydz-AH (NCBITaxon 493760) and organism part skin; paper says Streptomyces albulus strains grown in a bioreactor.
- Search parameters seen in the dat: Trypsin; 20 ppm precursor; 0.05 Da fragment; fixed Carbamidomethyl (C), iTRAQ8plex (N-term, K); variable Oxidation (M), Deamidated (NQ), iTRAQ8plex (Y).
