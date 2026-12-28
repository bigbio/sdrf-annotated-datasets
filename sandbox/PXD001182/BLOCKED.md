# PXD001182
Reason: iTRAQ 8-plex channel-to-sample map is not stated in any source read; 3 conditions x 3 biological replicates (9 samples) does not fit 8 reporters.
Unblock: Submitter (Centre for Proteomic Research, University of Southampton) to state which sample (condition and biological replicate) was loaded on each iTRAQ 8-plex reporter 113, 114, 115, 116, 117, 118, 119 and 121, and how this fits the stated 3 biological replicates of 3 conditions.

Checked
- PRIDE project record and file list (3 zipped raw files inj1-3, 3 MGF, 1 Mascot result).
- Article full text (Europe PMC XML, PMC4154835) and Figure 3 image; the XML lists no supplementary material. Europe PMC supplementaryFiles returned HTTP 500; guessed PLOS supplementary URLs returned 404.
- F005917.dat: search parameters, quantitation method, reporter signal (all 8 present).
- Not checked: raw files (2.4-3.2 GB each).

Notes for a curator
- Exploratory reporter-ratio comparison suggests 113/116 behave as planktonic, 114/117 as 1-day, 115/118 as 7-day; 119 and 121 are unresolved. This is inference, not a map.
- Search (F005917.dat): precursor tolerance 150 ppm (paper and PRIDE say 100 ppm), fragment 0.3 Da; fixed iTRAQ8plex (K, N-term), Methylthio (C); variable iTRAQ8plex (Y), Oxidation (M).
