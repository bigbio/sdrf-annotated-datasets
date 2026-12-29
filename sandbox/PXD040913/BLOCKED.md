# PXD040913 - blocked

**Reason:** No source states which participant or group each of the 96 DIA plasma runs (file names ending A1 to H12) holds. The six DDA immunocapture runs are partly unexplained too: the label CAB in three file names is not defined in any source read.

**Unblock:** The submitters provide a table mapping each plate well (A1-H12) to study arm, case/control status (or pool, blank or replicate) and, where shareable, age and sex; and state which antibody the CFHR_CAB runs used.

## What was checked

- PRIDE record and file list: 96 DIA raw files, 6 DDA raw files (CFHR_CAB_1-3, CFHR_Mouse_IgG_1-3), peptide tables, FASTA files, spectral library, mqpar.xml. No sample or design table. https://www.ebi.ac.uk/pride/archive/projects/PXD040913
- DIA peptide table (VEBIOS_MS_label_free_20201123.elib.peptides.txt): columns are named by run file only.
- mqpar.xml: lists 18 immunocapture runs (HPA, Rabbit_IgG, CAB, Mouse_IgG, TANc1, Rab_IgG), of which only the CAB and Mouse_IgG raw files are deposited. It does not say which antibody CAB is.
- Article full text (PMC10247781), https://doi.org/10.1038/s41467-023-38383-y : describes the VEBIOS study and the DIA method, gives no well or run to participant map, and states that participant-level data are not openly shared. It names MAB3845 with a mouse IgG control for immunocapture in triplicate, but does not use the label CAB.
- Peer review file (supplementary file MOESM2): no well or run map, no definition of CAB.
- Figshare 10.17044/scilifelab.22225942: readme and file list describe affinity proteomics MFI values, not mass spectrometry runs. https://figshare.com/articles/dataset/22225942

## Not read

The other supplementary files of the article (supplementary information and supplementary data spreadsheets, source data) could not be retrieved: the Europe PMC supplementaryFiles download stalled with a truncated archive or returned HTTP 500, and the publisher links returned HTTP 503. A later attempt could check them for a well map.

## Possible partial annotation

The Mouse_IgG runs are the stated negative control of the MAB3845 immunocapture of pooled plasma. If a source or the submitters confirm that CAB is MAB3845, the six immunocapture runs can be annotated as a separate SDRF.
