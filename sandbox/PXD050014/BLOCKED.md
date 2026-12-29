# PXD050014: blocked, no run-to-sample map

FOXK1 O-GlcNAcylation: 27 raw files, 24 from March 2019 and 3 from May 2015.

**What is missing.** For 26 of the 27 raw files no source gives the sample. The PRIDE record, the preprint, the journal
paper (doi:10.1038/s41467-025-61022-7), the supplements, the source data, the raw headers and the search output were read.
Unknown are the cell line, the co-expressed OGT, the gel slice and the replicate.

**What the deposit shows.**

- `Service_ElAffar_120515_3.raw` is the exception. Its header says "E1 Flag IP", and two spectra of Supplementary Fig. 7b are in its
  search file. The paper describes that sample as exogenous FOXK1 from OGT-expressing HEK293T cells.
- 2019 runs: the wild type FOXK1 sequence dominates in runs 1, 3, 4, 9, 11, 12, 27, 28, 32, 34 and 36, the FOXK1-7A mutant in runs 5 to 8.
  The other runs hold only traces of FOXK1.
- Raw headers: Q Exactive HF at 28 NCE (run 1) or 29 NCE (the other 23 runs of 2019); Orbitrap Fusion with HCD and HexNAc-triggered
  ETD for the 2015 runs. PRIDE lists LTQ Orbitrap.

**What would unblock it.** A table from the authors with cell line, construct, OGT, gel slice and replicate for each raw file.
