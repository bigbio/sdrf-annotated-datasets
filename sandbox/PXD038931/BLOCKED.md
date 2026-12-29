# PXD038931: BLOCKED

Reason: files-missing. All 11 deposited data files (P17065_1_F1.raw to F10.raw and P17065_1_F.msf) are identical 5012-byte text files (SHA-1 3300b7b9821137cdf50ba45e2e845335c2eeb24c) holding the ProteomeXchange submission summary. No mass spectra are public.
Reason: no-channel-map. The article says six samples (virgin and mated male accessory gland, three biological replicates each) were TMT labelled, but its text gives no channel per sample. The supplement could not be read.
Unblock: The submitters replace the placeholder files with the original TMT .raw files (and search result) in PXD038931 and state the TMT channel of each of the six samples.

## Checked

- PRIDE record: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD038931
- File list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD038931/files
- Deposit directory and checksum.txt: https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/03/PXD038931/ (all 11 files downloaded; same size and SHA-1)
- Article: https://europepmc.org/article/PMC/PMC9960318 (doi:10.3390/insects14020132); it cites PXD038931 for the TMT data and PXD039074 for the shotgun data.
- Companion deposit PXD039074 (mated copulatory bursa, shotgun, P17141 files of hundreds of MB) is a different experiment, not a substitute. The repository already has datasets/PXD039074.
- Supplement: Europe PMC supplementaryFiles failed (incomplete, HTTP 500, then 429); the MDPI link returned HTTP 403. Not read.

No SDRF was written.
