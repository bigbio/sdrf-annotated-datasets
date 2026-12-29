# PXD030669: blocked

Reason: no-channel-map. No public source states which sample each iTRAQ channel holds.
Unblock: the submitters (or another public source) state the sample in each iTRAQ channel.

## Checked
- Paper (PMC8941791): Methods state an iTRAQ 4-plex kit only, with no channel assignment.
- Supplementary Table S4: abundances labelled WT and lses1, with no channels.
- Deposited proteins.csv: columns "Intensity iTRAQ2-114" and "Intensity iTRAQ2-115", with no sample names.
- 20200107.rar entry listing: no search configuration seen.

The draft SDRF assigns 114 = WT and 115 = lses1. This rests only on Table S4 values matching proteins.csv
(568 of 568 proteins, none for the swap) and is not a statement by any source. The independent review
failed the draft with a blocker for this reason. Do not promote it without a stated channel map.
