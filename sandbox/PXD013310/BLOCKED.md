# PXD013310 - in sandbox after two failed review rounds

The SDRF (432 rows: 48 raw files x 9 TMT channels) passes `parse_sdrf`, `sdrf-tools rules` and the repository review
script. Neither independent review asked for an SDRF value to change. Both failed on the evidence manifest:

- Round 1: the contradiction on which channel is which culture was not recorded. Recorded afterwards.
- Round 2: it was marked `resolved` although the sources are of equal rank. Now marked `unresolved`; **this last
  manifest change has not been independently reviewed**.

## The open question
The sample preparation protocol, read in listed order, puts FMD1 first and OMD7 third in each monkey's channel triplet
(it also repeats 128C for monkey 1). The data processing protocol says OMD7 was the ratio denominator, while the
deposited ratios use 126, 128N and 129C, which are the first channels. The SDRF follows the labelling order.

## What would unblock it
A channel table from the submitters or the paper's methods/supplement (
doi:10.1002/pmic.201900021; not reachable from the annotating session), then a fresh independent review.
