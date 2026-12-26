# PXD056392: blocked, no raw files deposited

Dataset: diaPASEF (timsTOF fleX) proteomics of Hep3B and SNU-387 hepatocellular carcinoma cell lines,
mock or VARS1-overexpressing (doi:10.1186/s12943-024-02206-5).

## What was tried
- PRIDE file list and the FTP folder: 20 `*.d.quant` files (DIA-NN intermediate quantification files,
  8-16 MB each) and `SOL2022004_DIANNResults-first-pass.tsv`. There is no `.d` folder or archive, so there is
  no raw file to put in `comment[data file]`.
- Paper and supplement (PMC11731432, `MOESM3_ESM.docx`): design is 20 samples (n=5 each of Hep3B-Mock,
  Hep3B-VARS1, SNU-387-Mock, SNU-387-VARS1), randomized order. The `.d.quant` names carry only an injection
  index and plate position, so the run to group map is not given by the names either.

## Also to resolve before annotation
- The paper reports Spectronaut 18 and a timsTOF fleX; the PRIDE record says DIA-NN and TripleTOF 5600
  (the latter was used for the tissue cohort, PXD056036).
- The supplement says two samples were run in duplicate.

## What would unblock it
The raw `.d` acquisitions deposited to PRIDE, and a sample sheet mapping each run to cell line, transfection
(mock or VARS1) and replicate.
