# PXD017062: BLOCKED

## Reason

1. No mass spectrometry acquisition files. The deposit (submission type PARTIAL) holds RAW.xml (557665 bytes),
   RESULTS.xml (1179837 bytes) and README.txt. README.txt types RAW.xml as RAW, but both XML files are
   Excel 2003 XML workbooks: RAW.xml is a protein summary table and RESULTS.xml a peptide summary table.
   Neither contains spectra. No file can be listed truthfully in `comment[data file]`.
2. Duplicate deposit of the same study. The two XML files are byte-identical (SHA-256) to the contents of
   RAW.zip and RESULTS.zip of PXD017819, which the publication cites (PMID 32292350) and which
   is already in the repository under datasets/PXD017819.
   - RAW.xml 345524bb536350023cba207559ceffd3cffa4e8735a89e6da8ba1a7d5410d780
   - RESULTS.xml 521e95a837bf57983e610873c4e5cb9bb698a19ec7a3c755874b494e5e3826ab

No SDRF, evidence manifest or provenance record was produced, and no validation was run.

## Sources read

- PRIDE record, file list and archive directory of PXD017062
  (https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/01/PXD017062/); README.txt, RAW.xml, RESULTS.xml
- PRIDE record and files of PXD017819 (https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/03/PXD017819/)
- Publication PMC7118906 (https://doi.org/10.3389/fphar.2020.00379), full text and supplementary
  Table_1.docx (differential genes) and Table_2.docx (top 50 differential proteins)
- The community repository lookup by `sdrf-tools curated` failed (truncated GitHub listing); the local
  checkout was read instead.

## What would unblock it

Deposited acquisition files (vendor raw, mzML or peak lists) for this study. Even then they belong to one
dataset: the publication cites PXD017819, not PXD017062.

## Note on the existing PXD017819 annotation

datasets/PXD017819/PXD017819.sdrf.tsv lists RAW.zip as its data file. RAW.zip contains only the RAW.xml
protein table, so it has the same non-acquisition-file problem and needs a maintainer decision.
