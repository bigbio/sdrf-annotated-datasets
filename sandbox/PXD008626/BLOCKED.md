# PXD008626: BLOCKED

Reason: no-channel-map. No source read gives which TMT10 channel holds which compound concentration and heat temperature, or which raw-file series is which experiment (compound; intact cells or cell extract; temperature pair; replicate).

Unblock: Submitter or authors provide the 2D-TPP experiment table: for every raw-file series (for example 01710_F1_R1_P0155540) the compound, cells or extract, replicate, and for each TMT10 channel the concentration and temperature (the TPP-package 2D configuration table).

## Dataset
Human THP-1 cells. 2D thermal proteome profiling with TMT10. The paper's methods give DMSO or JQ1 / I-BET151 at 0.1, 1, 5 and 20 uM, 12 temperatures, two experiment types (in cells, 42.0-63.9 C; in cell extracts, 42.0-60.1 C; the extract paragraph names JQ1 only). 243 TMT10 raw files and 243 Mascot .dat files, matching one to one.

## Checked
- PRIDE record and file list: no design table, sample sheet or parameter file besides the .dat files.
- Publication full text (PMID 29551266): no channel layout; the labelling refers to earlier work. A layout from another study was not transferred to this one.
- Supplementary files mmc1-mmc6 (from BioStudies S-EPMC5871718): the table titles concern GREB1, estrogen-responsive genes and HSP90, not 2D-TPP; a text search of the two PDFs found no TPP or TMT layout.
- Headers of all 243 Mascot .dat files (PXD008626.dat_headers.json): raw-file name and search settings; the QUANTITATION field is empty in the header inspected and no channel layout was seen.
- Raw-file headers of three runs (read by byte range): method names and instrument model; no sample or channel description seen.
- Mendeley Data 10.17632/8pzhg2tdyb.1: the description lists a "Figure 3" archive for the JQ1 2D-TPP, but the download returned a bot check and was not retried another way. Its listed contents (a figure PDF and a results workbook) were not read, so it may or may not help assign the series; a person can open it in a browser.
- sdrf-tools channel-evidence and curated: lookups failed (timeout; truncated GitHub listing).

## Notes for a later annotation
- File names give 18 distinct P-codes (P0155500-550, P0162535-585, P0165415-465), some split into R1 and R2. What they stand for is not stated; no assignment was made.
- Search settings from the .dat headers: Mascot, Trypsin/P, 10 ppm precursor, 0.02 Da fragment; fixed Carbamidomethyl (C) and TMT6plex (K); variable Acetyl (protein N-term), Oxidation (M), TMT6plex (N-term).
- Instrument: the PRIDE record and the paper say Q Exactive; the three raw headers read say Q Exactive Plus (two) and Q Exactive HF (one). Check each run's header.
