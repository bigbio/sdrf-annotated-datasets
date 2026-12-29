# PXD033738: blocked (duplicate deposit)

Reason: duplicate - all 29 raw files of PXD033738 have the same name, size and SHA-1 checksum as the 29 raw files of PXD033765, which is already annotated at datasets/PXD033765/PXD033765.sdrf.tsv.

Unblock: nothing to annotate separately. A maintainer would have to decide that PXD033738 needs its own SDRF despite holding the same data, or the submitters would have to state that it holds different data.

## Established

- PRIDE lists both accessions under the title "De novo mapping of the apicomplexan Ca2+-responsive phosphoproteome" with the same publication (PMID 35976251, doi 10.7554/eLife.80336).
- Apart from the community SDRF that PRIDE lists under PXD033765, the two file lists hold the same 37 file names. The 29 raw files and the 8 mzML/mzid.gz files match in size and SHA-1.
- The existing PXD033765 SDRF names all 29 raw files (464 rows, 16 channel labels per file).
- The paper cites PXD033765, not PXD033738, for the sub-minute phosphoproteomics experiments.
- The PXD033765 SDRF was not audited here.

## Sources tried

- https://www.ebi.ac.uk/pride/archive/projects/PXD033738 (project record and file list)
- https://www.ebi.ac.uk/pride/archive/projects/PXD033765 (project record and file list)
- Europe PMC full text of PMID 35976251
- datasets/PXD033765/PXD033765.sdrf.tsv in bigbio/sdrf-annotated-datasets

Supplementary files were not read: the duplicate check settles the outcome.
