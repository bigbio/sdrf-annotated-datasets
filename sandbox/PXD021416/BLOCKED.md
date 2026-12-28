# PXD021416: BLOCKED

Reason: no-channel-map. Six cultures of Skeletonema marinoi (three at ca. 400 ppm CO2, three at ca. 1,000 ppm) were labelled with iTRAQ 8-plex reporters 113, 116, 117, 118, 119 and 121, but no readable source says which reporter is which culture.

Unblock: a reporter-to-treatment/replicate table from the authors, or the paper's supplementary workbook (AEM.02614-20-s0001.xlsx) if it states one.

## Checked
- PRIDE record and file list: 20 RAW files (P180747_1 to P180747_20), one MGF, one Mascot .dat; no design file.
- Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC8090871/ (doi:10.1128/AEM.02614-20). Methods gives the reporter set only. It is not linked in the PRIDE record; it cites PXD021416 in Data availability.
- Supplement: not retrieved (PMC browser check, publisher HTTP 403, Europe PMC not open access). Its content is unknown.
- Mascot .dat header: iTRAQ 8plex method with ratios to 113; no sample names.

## For a later build
- One 6-channel plex across 20 high-pH fractions (paper: RP-HPLC fractionation; the file-to-fraction order rests on the file names).
- Mascot search settings: trypsin; carbamidomethyl (C) fixed; iTRAQ8plex N-term and K fixed, Y variable; oxidation (M) variable; 20 ppm precursor, 0.05 Da fragment.
- PRIDE lists Q Exactive HF; the paper says Q Exactive HF-X.
