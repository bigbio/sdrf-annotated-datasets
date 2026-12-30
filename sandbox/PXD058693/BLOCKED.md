# PXD058693 (HDX-MS of E. coli CLC-ec1, timsTOF Pro)

**Reason:** The HDX-MS runs, which are most of the study, cannot be annotated completely. (1) At each of the five pH values six runs are named 20 s; the authors report that they pool three standard 20 s replicates with three post-labeling controls (protein pre-incubated 63000 s before the 20 s labeling), but no source found states which three runs are the controls. (2) The HDX runs are MS1-only, and the required ms-proteomics column comment[proteomics data acquisition method] allows no reserved word; no PRIDE term for MS1-only acquisition was found.

**Unblock:** The submitters state which 20 s run numbers are post-labeling controls, and the specification accepts a value for MS1-only HDX-MS acquisition.

## What the draft holds
PXD058693.sdrf.tsv is a partial draft: only the four data-dependent peptide identification runs (CLCwt_MSMS_13007, 13009, 13010, 13011). No source states how these four injections relate to each other; the draft treats them as technical replicates 1-4 of one source, which is an assumption to be confirmed. Biological replicate is left out.

## HDX runs in the deposit (not in the draft)
The runs are members of zip archives, named in each archive's central directory:
- HDX-pH3.0/3.5/4.0/4.5/6.5.zip: 17 runs each (20 s x6, 63 s, 200 s, 633 s x3, 2000 s, 6325 s, 20000 s x3, 63000 s)
- HDX-FD.zip: 2 fully deuterated runs (13129, 13130)
- HDX-ND.zip: 3 non-deuterated runs (13012, 13013, 13014)
The 20 s run numbers are, per pH: 3.0: 13019, 13067, 13072, 13077, 13082, 13087; 3.5: 13020, 13068, 13073, 13078, 13083, 13088; 4.0: 13021, 13069, 13074, 13079, 13084, 13089; 4.5: 13022, 13070, 13075, 13080, 13085, 13090; 6.5: 13023, 13071, 13076, 13081, 13086, 13091.

## Checked
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD058693 and its file list
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12873427/fullTextXML (doi 10.1038/s41467-025-68098-1)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12873427/supplementaryFiles: supplementary information, the other supplementary PDFs (text search) and the sheet names and first shared strings of the source data workbook
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/07/PXD058693/ : FASTA, peptide list, HDXresults_CLC.csv, the MS/MS peak lists and search exports, the zip directories
- SampleInfo.xml of the six 20 s runs at pH 4.0: no pre-incubation information seen
