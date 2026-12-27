# PXD026887: not ready for datasets/

The text below is the annotating agent's report.

# PXD026887: BLOCKED

No SDRF was built. The reporter-channel to sample map cannot be established.

- Deposit: 6 raw files (Z9116TQ_01-06, fractions by the protocol), peptides.dat, proteinGroups.dat.
- proteinGroups.dat has six reporter columns (Reporter intensity 0-5) without sample names.
- Paper (Fan et al. 2021, Front Mol Neurosci, PMC8600230): WT versus astrocytic Ogt cKO mPFC, "TMT/iTRAQ" labelling; Methods and Figure 2 give no channel assignment, reagent identity or number of animals per channel. The Data Availability statement says the data are not readily available.
- Europe PMC supplementaryFiles returned a server error (retried once); the PMC figure link returned 403 (not worked around; the figure was read from the publisher); no supplementary material was found in the article XML.
- sdrf-tools channel-evidence found only the project record (no map).

Unblock: the authors' channel table (reagent, channel to animal/group).
