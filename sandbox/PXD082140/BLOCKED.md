# PXD082140: BLOCKED

Competitive activity-based protein profiling (673A competitor; 673A-derived probes JBSE014 and GGSO019) in
Homo sapiens NRAS-q61R + Dox cells, 14 days after senescence induction. 20 Bruker timsTOF HT .d.zip files
(label-free, DIA). Public record: https://www.ebi.ac.uk/pride/archive/projects/PXD082140

Reason: no public source says whether the four files of each condition are independent biological replicates, and the parental cell line behind "NRAS-q61R + Dox cells" is not named, so neither the sample rows nor the organism part can be established.
Unblock: the submitters (or a publication) state how the four samples of each condition were generated, and name the parental cell line and its tissue of origin.

## What the record does establish (Experimental_overview.xlsx, sheet "Index", "Sample list")

The sheet keys each row by raw file name (without extension). Each deposited file is that name plus ".d.zip".

| files (sample numbers) | condition as written | inhibitor | probe |
|---|---|---|---|
| S001-S004 (DMSO) | Neg. Ctrl. | - | - |
| S005-S008 (Pos_Ctrl_JBSE014) | Pos. Ctrl | - | JBSE014 (20 uM) |
| S009-S012 (Pos_Ctrl_GGSO019) | Pos. Ctrl | - | GGSO019 (1 uM) |
| S013-S016 (673A-JBSE014) | 673A/JBSE014 competition | 673A (20 uM) | JBSE014 (20 uM) |
| S017-S020 (673A-GGSO019) | 673A/GGSO019 competition | 673A (20 uM) | GGSO019 (1 uM) |

The sheet has no replicate, culture or preparation column. The data processing protocol mentions "probe
replicate" without saying of what kind.

## Technical values already verified (report.log.txt, search_parameters.png)

DIA-NN 1.8.1; in silico digest at K*,R* (Trypsin/P), 1 missed cleavage; carbamidomethyl (C) fixed; no variable
modifications; N-terminal Met excision; precursor and fragment mass accuracy fixed at 15 ppm; instrument
timsTOF HT (PRIDE record).

## What was checked

- PRIDE record and file list: no publication, no DOI.
- Experimental_overview.xlsx (sheet names, sample list, drawing text, string search for replicate and cell line
  terms), report.log.txt, report.stats.tsv, search_parameters.png.
- Europe PMC searches (accession, 673A with senescence and NRAS, submitter and lab head as authors) and web
  search: no publication or preprint for this study found.
- Sibling deposit PXD053430 (same group, same cell designation): its record gives only "cell culture" as
  organism part and names no parental line.
