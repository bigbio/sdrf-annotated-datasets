# PXD052946: BLOCKED

Reason: no-channel-map. TMT DNA pull-down from Drosophila OSS and S2 nuclear extracts (probes FITS, FPSE1, FPSE2), 5 fraction raw files, 18 reporter channels in the search output; no source assigns channels to samples.

Unblock: the authors or submitter provide the TMT reagent type and the channel table (channel, probe, cell line, replicate).

## Checked
- PRIDE record, file list, deposited proteinGroups.txt, evidence.txt, mzTab, tables.pdf (MaxQuant column documentation). No parameter file or sample sheet is deposited.
- Cell Reports article (PMC12094058) and its supplement: Figure S4 names replicate samples (FPSE1 OSS, FPSE2 OSS, FITS OSS, FPSE2 S2) but no channels. The spreadsheets are ChIP-seq peak tables.
- Matching the Figure S4 z-scores to deposited reporter intensities: not unique or consistent, so no map was derived.
- Header of the first raw file: instrument and method name (TMT16), no channel table seen.
- Not readable: the 2026 erratum (403), the bioRxiv supplement (429).

## Established (for a later annotation)
- Orbitrap Exploris 480 with FAIMS (CV -50, -57, -64), DDA, HCD; trypsin, 2 missed cleavages; 6 ppm precursor, 20 ppm fragment.
- Files 20221019_NL_RKG_Prot_1..5.raw are fractions 1-5.
- The mzTab lists Phospho (STY) as a variable modification, which the Methods omit.
