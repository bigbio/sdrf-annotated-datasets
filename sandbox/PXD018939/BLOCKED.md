# PXD018939 - BLOCKED (no SDRF)

Maize roots, TMT six-plex, low nitrogen and high nitrogen (PMC7456535, PMID 32913681, doi 10.7717/peerj.9819). 30 raw files: three plexes (F1, F2, F3) with 10 files each.

## Why blocked

No source says which sample is in which TMT channel (`no-channel-map`).

- The peptide tables of the deposited search output name the samples of plex Fi as CK-LN-i, Feed-LN-i and REF, but not their channels.
- Reporter ions in the raw files show four labelled channels per plex (126, 127, 128, 129); 130 and 131 carry almost no signal. The fourth sample is not described in the output of the plex. A supplementary table header with "CK-HN-1/REF" suggests CK-HN; this is not proof.
- Comparing the reporter intensities with the peptide tables to find the channel order was tried on the deposited `.msf` files and did not give a usable result, because the large files could not be read completely over the network.

## Other points for an annotator

- `P20181100974_F2_1.raw` is truncated in the archive: 500,825,888 bytes, against about 720,045 KB recorded in the search result. Its run header lies behind the end of the file.
- The raw files name the instrument Q Exactive Plus; PRIDE and the paper say Q Exactive.
- The paper describes 18 fractions; there are 10 files per plex.
- Search settings (`.msf`): 20 ppm, 0.1 Da; carbamidomethyl C and TMT6plex fixed; oxidation M and protein N-terminal acetylation variable. MS2: HCD, NCE 30; MS1 300-1800 m/z.

## What would unblock it

The channel list of the three plexes, from the authors, and a complete copy of `P20181100974_F2_1.raw`.

## Sources read

PRIDE record and file list, full text, both supplementary tables, peptide tables and parts of the `.msf` files of the three plexes, headers of the raw files and reporter ions of selected runs (range reads).
