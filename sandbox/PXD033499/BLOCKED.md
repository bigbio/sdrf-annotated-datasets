# PXD033499: BLOCKED (TMT channel-to-sample map not established)

## Reason
All 38 runs are one TMT 10-plex (custom "TMT 10plex" method in Proteome Discoverer 1.3; ratios of all nine
other channels to 126 are reported). No source found states which sample is on which channel, so the
10 rows per run cannot be filled without inventing sample identities.

The published design is also not consistent with ten channels:
- Int J Mol Sci 23:6415 (PMC9223533): planktonic, 3-day and 12-day biofilm, three biological replicates each.
- Int J Mol Sci 23:12238 (PMC9602640): planktonic, 12-day hydrated biofilm and 12-day dry surface biofilm (DSB),
  three biological replicates each; cites PXD033499.
- Hygiene 4(3), doi 10.3390/hygiene4030020: planktonic and 3-day biofilm, three replicates each; cites PXD033499.
  A further paper (PMC10003762) also names PXD033499.
Together the first three describe four growth conditions (planktonic, 3-day, 12-day, DSB). Three replicates of each
would need 12 channels. The methods also say planktonic bacteria were "pooled from three independent growth".
One pooled planktonic channel plus 3 x 3 biofilm channels would fit ten, but that is a hypothesis only:
no source says so, and no source gives the channel order.

## What would unblock it
A statement from the submitters (or the APAF labelling sheet) giving, for each of 126, 127N, 127C, 128N, 128C,
129N, 129C, 130N, 130C and 131: growth condition, biological replicate, and whether the sample is a pool;
and confirmation that the single set of 38 runs covers DSB as well.
