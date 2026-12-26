# PXD065775: blocked, run-to-tissue (plex) map not found

Study: iTRAQ 8plex of distant normal tissue, adjacent normal tissue and primary tumour from 8 HCC patients
(4 without and 4 with recurrence). No publication is linked in PRIDE.

## What is established
- PRIDE protocol: channels 113-116 are non-recurrence patients, 117, 118, 119 and 121 recurrence patients.
  TripleTOF 5600+.
- 24 runs `20170330_01.wiff` to `_24.wiff`. The sample name inside each WIFF file is `FX I iTRAQ1` to
  `FX I iTRAQ12`, two consecutive runs per name.
- `20170330_01-24_patients_iTRAQ.xlsx` has protein tables for three tissues (sheets DNTs, ANTs, CISs) with
  columns Non-rec1-4 and Rec1-4.

## What is missing
Nothing read says which of the 24 runs belong to which tissue type (which 8plex experiment). The xlsx names no
runs and the WIFF sample names name no tissue. File order and file sizes were not used to guess it. The order of
patients within each group on the channels is also not stated explicitly.

## Tried
- PRIDE record, file list, the deposited xlsx (all three sheets), the sample metadata of the WIFF files.
- Europe PMC searches by accession and title: no publication found. api.crossref.org and NCBI E-utilities are not
  allowed by the session network settings.

## To unblock
The submitter's run list (run number to tissue and fraction), or the published paper with that information and
Supplementary Table 1.
