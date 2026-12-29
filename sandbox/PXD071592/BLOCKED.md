# PXD071592 — blocked: TMTpro channel map missing

No SDRF. The [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD071592) and the deposited files do not say which sample is in which of the 16 TMTpro channels.

Checked:

- PRIDE record and file list.
- Deposited MaxQuant tables (summary, parameters, proteinGroups): all 16 reporter channels are filled, but they are only named "Reporter intensity corrected 1" to 16.
- Txnrd1 is about 0.6 times lower in channels 3, 4, 7, 8, 11, 12, 15 and 16. This shows the knockdown, but 16 channels also hold a second factor that is not described, so this pattern is no channel map.
- Paper: https://doi.org/10.1016/j.jbc.2026.113784. No copy in PubMed Central, no preprint found; the publisher page could not be read.

Needed: a table with channel, siRNA, second condition and replicate, from the authors or the paper.
