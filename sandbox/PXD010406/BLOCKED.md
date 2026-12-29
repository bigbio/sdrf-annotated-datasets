# PXD010406: BLOCKED (run and TMT channel maps are not establishable)

The partial SDRF (24 rows: 4 deposited runs x 6 TMT channels, HeLa extract, free-compound competition) failed independent agent review. No repair was attempted because no source found establishes the maps.

## Reason
- Supplementary Table S6 gives compounds for samples 1-6 of HeLa experiments X16806 and X16807, but names no raw files. The assignment of the two 3781 runs was inferred by correlating reporter ratios.
- The two 4087 runs are not documented at all (the table predates their acquisition); their compound maps are assumed. For run P84290 the reporter data disagree in part with the assumed order.
- Table S6 names no reporter channels; the sample-to-channel order was carried over from the Trypanosoma brucei tables.
- The biological replicate numbering follows the run prefix and date only.

## What would unblock it
A run sheet from the authors (or Cellzome) giving, for each of the four raw files, the experiment number, the compound in each reporter channel, and whether the 4087 runs used a separate lysate.

Do not treat the values in `PXD010406.sdrf.tsv` for these columns as established.
