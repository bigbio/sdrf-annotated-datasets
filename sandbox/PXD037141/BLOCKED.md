# PXD037141 - BLOCKED

Reason: no channel map. No source read assigns the TMTpro reporter channels to the pooled hepatopancreas samples (ovary stages I-V, three biological replicates each).
Unblock: the submitter provides the reporter channel (126 to 133C) of each stage and replicate, states what channel 126 (labelled "Control" in the search export) and the unused 134N channel hold, and confirms the fraction number of each raw file.

## Established
- Organism Macrobrachium nipponense, adult females, hepatopancreas (PRIDE record; publication Methods 2.1).
- Design: five ovary stages (HE-I to HE-V), three biological replicates per stage, each a pool of six prawns (publication Methods 2.1). This gives 15 samples.
- TMT labelling, trypsin, about 60 high-pH fractions combined into 12 (publication Methods 2.2-2.3). The deposit has 12 raw files (5594.raw to 5605.raw); no source read states which file is which fraction.
- The deposited search exports (Proteome Discoverer 2.2) use TMTpro. The protein table has quantification columns for 15 channels (126 to 133C). Channels are labelled only "Control" (126) or "Sample" (the others), with no stage or replicate names.
- Instrument disagreement: PRIDE lists Q Exactive HF, the publication says Q Exactive HF-X. Not checked against a raw header (download failed).

## Sources checked for the map
- PRIDE record and file list: no sample sheet or design file.
- Publication full text: no channel assignment. Its supplementary statement lists only Table S1 (PCR primers).
- Deposited protein table (an Excel file despite the .txt name) and peptide group table: generic channel labels only.
- Supplementary archive itself: not read (Europe PMC returned HTTP 500 with a truncated archive, BioStudies file download was reset, the publisher returned access denied).
- The sdrf-tools channel-evidence lookup timed out.

Channel order was not assumed to follow stage order.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD037141
- https://doi.org/10.3390/ani13060977 (PMID 36978518, PMC10044353)
