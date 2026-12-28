# PXD009242 BLOCKED

Reason: the sample-file mapping is not establishable for 42 of 78 raw files (CP_SCT_A/B/X/Y: condition unknown; SCT_0/SCT_5: undescribed); the vanillin dose also conflicts (15mM in file names, 10 mM in the paper).
Unblock: submitter provides the raw file to MaxQuant experiment table, states what SCT_0/SCT_5 are, and confirms the dose.

## Established
- CP_{0M,15mM}_{A,B,C}_1-6.raw (36 files, November 2014): condition, replicate letter and gel fraction follow from the names and match search experiments 0M/15mM-Nov-A/B/C (name-based).
- Table S3 LFQ values match, up to a constant log2 offset: 0mM A-D = 0M-Aug-A, Aug-B, Nov-A, Nov-C; 10mM A-D = 15mM-Aug-A, Aug-B, Nov-A, Nov-B.
- 0M-Nov-B and 15mM-Nov-C are in the search output but not in Table S3.
- Raw headers: Orbitrap Elite MS.

## Checked
PRIDE record and file list, Europe PMC full text, Europe PMC supplementary archive (download truncated; Table S3 recovered complete, items after the first figures and Table S3 not retrieved), deposited proteinGroups.txt, the first 32 KB of all 78 raw files. No experimental design or parameter file is deposited.
