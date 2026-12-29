# PXD003334

Reason: the deposited data contradict the record (files named as 2-DE spots are fractionated iTRAQ 4-plex Orbitrap runs), and no source gives the channel-to-sample or replicate map.

Unblock: the submitter confirms the study and organism these runs belong to, and supplies the sample in each reporter channel per set and a run table (set, fraction, injection, biological replicate).

## Details
- PRIDE record: Sinopodophyllum hexandrum, 22 (control), 4 and 10 degrees C, 2-DE and MALDI-TOF, 35 spots. It also tags iTRAQ and Q Exactive.
- 105 files Rhizome_Spot_No.N-M.mzML.gz have internal names A426_iTRAQ_RGr_Bio3_F<fraction>-<n>_<date>: spots 19-35 are fractions F1-F17 from 2014-03, spots 1-18 are fractions F1-F18 from 2014-07.
- Two files sampled (first 6 MB): HCD 30, reporter ions 114-117.
- The .msf.gz (first 300 MB decompressed): report iTRAQ4plex_RGr_Bio3x, database TAIR10_20110103, quantification ratios by reporter number only.
- Cited paper (PMID 27314513): abstract has no proteomics; full text not open access, not read. Europe PMC and web searches found no other paper.
- Not checked: the 33 GB combined peak-list mzML.
- No SDRF or provenance record was drafted: every row would need a guessed sample.
