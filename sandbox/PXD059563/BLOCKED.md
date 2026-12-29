# PXD059563 - BLOCKED

Reason: files-missing. The deposit holds only the _FUNC001-003.DAT and _CHRO001-007.DAT members of a Waters .raw acquisition, each in its own RAR, without the header, function table, scan index or other files that make a .raw folder readable. There is no usable data file to name in comment[data file].

Unblock: The submitters deposit the complete Waters .raw folder(s) (including _HEADER.TXT, _FUNCTNS.INF, the _FUNC*.IDX files, _extern.inf and the calibration and lockmass metadata), for example one archive per .raw folder.

## Detail
- File list: 10 RAR archives and two PLGS result tables (peptide and protein CSV).
- The seven CHRO archives were listed in full and each holds one _CHRO00n.DAT. The three FUNC archives were read by range request only: the header names one _FUNC00n.DAT, and its packed size leaves fewer than 200 bytes of the archive for headers, so no other member fits.
- CSV result tables are not acquisition data.
- The study itself is MS proteomics: Naegleria fowleri (ATCC 30808) extracellular vesicles, in-gel trypsin digest, Synapt G2-Si, HDMSE. If complete data are deposited, the design looks like a single EV sample.

## Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD059563
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD059563/
- https://doi.org/10.1186/s13071-025-06786-z (PMC12046931)
