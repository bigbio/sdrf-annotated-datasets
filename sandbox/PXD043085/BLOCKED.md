# PXD043085: sandbox draft, no TMT channel map

Status: BLOCKED. Reconstructed human epidermis from primary keratinocytes, with or without an inflammatory cocktail (poly I:C, TNF-alpha, IL-4, IL-13). TMTpro, 10 raw files. The draft has one row per raw file and channel (120 rows). It has no sample assignment.

## What is unknown and why
- Channel map: the deposited search uses 12 channels (127N to 132C), and all 12 have signal. The paper (doi:10.17305/bb.2023.9439) has two groups, normal control (NC) and cocktail (PC), with three replicates per group. So 12 channels stand against 6 samples.
- The PRIDE record, the paper and the deposited result give no channel names and no factors.
- It is not known if the six other channels are repeated labelling of the same samples or samples that the paper does not describe. So all sample values except the organism are `not available`. The organism is from the PRIDE record.
- The replicate columns are left out.
- Fractions: the text says that the peptides were separated into fractions, but gives no number. The ten raw files have ten different vials (A1 to A8, B1, B2). The draft numbers them 1 to 10 in the order of the file names.

## Conflicts in the sources
- Instrument: the PRIDE record says Q Exactive HF. The paper and the headers of the raw files say Q Exactive HF-X. The draft uses HF-X.

## What would unblock it
The TMT channel map from the authors, with the samples in all 12 channels.

## Check
`parse_sdrf validate-sdrf` reports no error, only warnings. No independent review was done.
