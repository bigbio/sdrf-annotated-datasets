# PXD016398 — blocked: no confirmed TMT channel map

The draft SDRF here is not ready for `datasets/`. No source states which sample is in which TMT11plex
channel. The assignment in the draft was inferred from the reporter-ion profile of one of the 24
fractions (L08119.raw), checked against published fold changes; the split of the five IFN-treated
channels into IFN/mock (TMT127N, TMT128C, TMT130C) and IFN/ZIKV (TMT129C, TMT131C) has a small margin.
Do not use these channel labels as ground truth.

**To unblock:** the channel layout from the authors or the article's methods section.
