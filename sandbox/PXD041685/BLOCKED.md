# PXD041685 - BLOCKED (failed review)

BioE3: targets of the E3 ligases RNF4, MIB1, MARCH5, RNF214 and NEDD4 (HEK293-FT, NeutrAvidin pull-down, timsTOF Pro).
The draft has 78 rows (39 gel lanes with two runs each) and passes `parse_sdrf validate-sdrf`.

## Why it is here
Two independent reviews failed, the limit for this batch. The finding of the first round (construct of the RNF4 NoDOX controls) is fixed. One important finding is open:

- The six MIB1 NoDOX rows have `not available` as transfected construct. The deposited search shows BirA-MIB1 wild type: peptide EQTMCPVCLDR, changed in the catalytically inactive (CA) form, has MS/MS evidence in lanes 1A-1C (NoDOX) and 3A-3C (WT) and none in 2A-2C (CA) (`evidence.txt` in `220221A_MIB1_E3_txt_2.7z`; plasmid maps in the Source Data of the paper).

## What unblocks it
1. Set `characteristics[transfected construct]` and `factor value[transfected construct]` to `BirA-MIB1 wild type` in these six rows and cite the evidence.
2. Get a new independent review, remove `blockers` and move the folder to `datasets/`.

Everything else in the file held up in both reviews. The precursor tolerance is not available, so the file cannot be converted for quantms as it is.
