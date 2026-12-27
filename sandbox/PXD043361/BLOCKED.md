# PXD043361: BLOCKED (no SDRF built)

## Reason
Each of the three replicate sets (16 fractions each, 48 raw files) is TMT10plex with reporter signal in all
10 channels, but only 4 channels per set can be assigned to a sample. The samples in TMT127C, TMT129N,
TMT129C, TMT130N, TMT130C and TMT131 are not stated in any source read. They cannot be declared unused
(they carry signal comparable to the assigned channels), and filling them would be invention.

## What would unblock it
The submitters' 10-channel layout for Rep_1, Rep_2 and Rep_3: compound, concentration, treatment time,
sample type (intact cells or cell lysate) and biological replicate for every channel, in particular the six
missing ones.

## Partial result
`PXD043361.partial-channel-map.tsv` holds the four established channels per set.
