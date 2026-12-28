Reason: contradicting-evidence - three deposited runs are named Ce_IvermectinB01-03, but the PRIDE protocol and the paper describe no ivermectin proteomics group; their seventh group is bortezomib (4 uM), for which no file is named.
Unblock: the submitter (Tao D.) states whether Ce_IvermectinB01-03.raw are the bortezomib-treated samples or ivermectin-treated samples (and at what dose); alternatively a curator searches these runs against the DMSO runs and tests for the proteasome-subunit up-regulation the paper reports for bortezomib.

Sources checked
- PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD033552): 21 raw files, 7 names x 3 (DMSO, Untreated, Trametinib, Selumetinib, LY411575, Selinexor, Ivermectin). Sample processing protocol lists untreated, DMSO, bortezomib, trametinib, LY411575, selumetinib, selinexor.
- Paper (PMC10067442, DOI 10.1242/dmm.049863): Methods list the same seven groups in biological triplicate. Fig. 4A shows groups 5, 9, 11, D, B, 10, 13 and Fig. 4B labels group 5 bortezomib; no ivermectin group.
- Raw headers (range requests): sequence rows 2-28 and vials RA1-RD3 cover 21 samples in seven blocks of three; the Ivermectin runs are RC4-RC6 (rows 26-28). This suggests, but does not prove, that they are the group the paper calls bortezomib.
- Deposited mzid (protocol and inputs section only): names one merged mzML, not the raw files.
- Supplement PDF (Europe PMC): lists Tables S6-S8 and S18 as separate downloads that are not in the Europe PMC package; the publisher page refused the request (HTTP 403, bot check).

Not done: a data-based test was started (four whole raw files downloaded for conversion and search) and stopped before any result when the run was told to finish; the raw files were deleted. It supports no conclusion.

The other 18 runs map clearly by file name to treatment and replicate (the paper states biological triplicates), so an SDRF is straightforward once the three runs are identified. Other facts gathered: C. elegans strain PE254, mixed-stage population treated 7 days, whole-worm lysate, trypsin, label free, Orbitrap Fusion Lumos, DDA, HCD 28 NCE, 10 ppm / 0.02 Da, fixed carbamidomethyl C, variable oxidation M and protein N-terminal acetylation.
