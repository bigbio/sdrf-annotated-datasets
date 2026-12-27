# PXD061151: blocked, no TMTpro channel-to-sample map

Study: Liu et al. 2025, EMBO Mol Med (doi 10.1038/s44321-025-00241-3, PMC12163085). TMTpro whole-proteome
comparison of SNU398 hepatocellular carcinoma cells treated with SH6 (2.5 uM, 24 h) or DMSO.
Deposit: 12 fraction files `JM11528_tc1244.mzXML` to `JM11539_tc1244.mzXML` and one mzIdentML per fraction.
Instrument: Orbitrap Fusion Lumos; Lys-C then trypsin; TMTpro (+304.207 on K and peptide N-term).

## Why blocked
The paper and record describe SH6 and DMSO in triplicate (6 samples). The sample-processing text also says
that "all 18 TMTPro-labelled samples from each group were pooled". No source states which of the 18 channels
holds which sample, or what the other 12 channels contain.

## What was tried
- PRIDE record and file list.
- Paper full text, Appendix PDF, peer review file, Datasets EV1-EV6 (EV6 lists only protein log2 fold changes).
- Source data zips (file listings only; they cover the other figures, not the proteomics).
- mzIdentML of the first fraction: modification masses only, no sample or channel names.
- `sdrf-tools channel-evidence`: bundle built, no channel names in it.

## What would unblock it
The channel annotation table from the labelling facility (Thermo Fisher Center for Multiplexed Proteomics,
run tc1244): channel to sample for all 18 TMTpro channels. The submitters or corresponding author
(Li Chai) could provide it.
