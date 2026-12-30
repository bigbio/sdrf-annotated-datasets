# PXD041756

Reason: no-channel-map and replicates-unknown. No source states what the TMT126-127 runs contain, or how the two file groups relate.
Unblock: the submitter states the strain in each TMT channel, the raw files of each mixture and the biological replicate of each channel.

Checked: PRIDE record and file list (25 raw files, 1 result export); full text of PMID 37448575; supplementary Table 1;
the deposited export MIT155713_TMT130-131_CP2.xlsx; the first 200 kB of one raw file from each group.

- Paper: two strains (EP155 and EP155/CHV1-EP713), no channel assignment, no proteomics replicate design.
- TMT130-131 only: supplementary EP713/EP155 ratios equal the export's 131/130 ratios times a constant, pointing to
  131 = virus-infected and 130 = wild type. Nothing comparable exists for the TMT126-127 files.
- Metadata conflict for a later annotation: PRIDE and the paper say LTQ Orbitrap Velos with ion-trap MS2; the raw headers
  read say Orbitrap Elite with HCD (method "2013.10.23 HCD for TMT.meth"). Follow the raw headers.
