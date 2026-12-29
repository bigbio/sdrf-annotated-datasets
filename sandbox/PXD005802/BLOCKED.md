# PXD005802
Reason: no-channel-map. TMT 10-plex, but no readable source assigns time points or replicates to channels, or states how many labelled sets the runs belong to.
Unblock: the authors (or the article Methods/supplement, doi 10.1161/HYPERTENSIONAHA.121.18620) provide channel to treatment time and biological replicate, and raw file to labelled set.

## Checked
- PRIDE project record and file list: no publication linked, no sample or design file; 49 raw files and 6 .msf search results.
- Publication found by search (PMID 36082664, Peluso et al. 2022, Hypertension): abstract only. Human aortic endothelial cells, C21 1 uM for 0, 1, 3, 5, 20 min. Closed access; publisher article and supplement pages returned HTTP 403. MDC repository record shows no full text; SDU and KU portal pages returned 403. Figshare search returned nothing.
- Europe PMC review PMC11737475: mentions the study (C21, HAEC, TMT), no channel map.
- Deposited .msf files (one read in full, the other five in their first 12 MB): method "TMT 10plex", default channel names, no sample names. In the file read in full, all ten channels carry reporter signal.

## Facts for a later annotation
- Run groups by search file: glyco1 QHF2556-2564; glyco2 QHF2565-2573; phospho1 QHF2574-2579 and QHF2586; phospho2 QHF2580-2585 (Qhf2585) and QHF2587; unmodified 1 UHF2539-2547; unmodified 2 UHF2548-2555.
- QHF2564.raw is only 45,992 bytes (likely empty or truncated).
- From QHF2586_phospho1.msf: trypsin, 2 missed cleavages, 10 ppm / 0.02 Da; fixed Carbamidomethyl (C), TMT6plex (K, peptide N-term); variable Phospho (STY). Other searches may differ (not read).
