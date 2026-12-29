# PXD066806: BLOCKED

Reason: files-missing - the deposit has no vendor raw file (only two Scaffold mzIdentML files and one MGF peak list); and no-channel-map - no source assigns TMT channels to the young and aged samples.
Unblock: the submitters deposit the Thermo .raw file(s) behind e201226e01.msf and supply the channel to sample table (channel, age group, biological replicate).

## Checked
- PRIDE record and file list (3 files; e201226e01_2.mzid is listed as category RAW but is mzIdentML).
- Paper (PMC12834909, full text) and both supplements (mmc1.pdf, mmc2.xlsx Table S5: Old/Young group values only).
- e201226e01.mzid: search settings, source file e201226e01.msf, spectra file is the MGF; no channel assignment found.
- MGF: first 4 kB only (TMT reporter ions present).
- No code or data repository other than PRIDE is named in the Data availability statement.

## Known for a later annotation
- Saccharomyces cerevisiae BY4743, isolated nuclei; young (~0-2 generations) vs moderately aged (~6-7 generations), 5 biological replicates each (paper).
- TMT, trypsin, 5 ppm precursor, 0.3 Da fragment (mzid).
- Instrument (Q Exactive vs Q Exactive HF-X) and Proteome Discoverer version (2.2 vs 2.4) differ between sources.

No SDRF and no provenance record were produced.
