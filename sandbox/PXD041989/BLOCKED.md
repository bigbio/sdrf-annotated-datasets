# PXD041989: grain proteomes of wheat puroindoline genotypes (TMT)

Reason: no raw files are deposited (only one .msf, one .pdResult and a checksum file), and no source assigns the TMT channels to samples.

Unblock: the submitter deposits HFX1_FFRA22H001849-1A.raw to HFX1_FFRA22H001858-1A.raw and provides a channel-to-variety/replicate table for the 12 TMT channels.

## Checked

- PRIDE record and file list (partial submission), and the FTP directory.
- Full text of the paper (PMC10224366, doi:10.3390/plants12101979); Europe PMC lists no supplementary files.
- .msf input-file table: ten fraction raw files (matches the 10 fractions in the paper), Q Exactive HF-X.
- .pdResult study definition: 12 channels, samples unnamed, no study factors.

## Notes for a later annotation

- Instrument: the PRIDE record says Q Exactive HF; the paper and the .msf input-file table say Q Exactive HF-X.
- Plex: the paper's LC-MS section mentions 10-plex; the .pdResult lists 12 TMT channels.
- Search tolerances: the PRIDE record and paper give 10 ppm and 0.02 Da; the .msf workflow also has a node set to 20 ppm and 0.5 Da. Its role was not established.
