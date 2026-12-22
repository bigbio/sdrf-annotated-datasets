# PXD008465: 68 of 72 raw files not annotated

BLOCKED: files 17111511.raw to 17111578.raw. The other four files (17041103, 17041104, 17100402, 17100403; data-dependent runs of glucagonoma cases 1 and 2) are annotated in `datasets/PXD008465/PXD008465.sdrf.tsv`.

## Blocking issue

The 68 files are MS1-only. The method embedded in every one of them (`171115 10 min Full scan.meth`, Q Exactive Plus) holds a single FULL MS / SIM experiment: 600-1600 m/z, resolution 70,000, 10 min, no dd-MS2 or DIA scan event. The paper calls the analysis "IDA-based" but describes only the full scan and quantifies the peptides from extracted m/z values.

`comment[proteomics data acquisition method]` is required by `ms-proteomics` 2.0.0, must be a descendant of PRIDE:0000659 and allows neither `not available` nor `not applicable`. PRIDE has no term for MS1-only acquisition. Data-dependent acquisition would be false.

## What is documented

`Filelistforhighflowanalysis.txt` (in the PRIDE deposit) maps the last two digits of the file number:

| files | sample |
|---|---|
| 17111511-17111572 | control plasma, 62 samples from 28 healthy adult volunteers; the raw headers of 17111571 and 17111572 say "Blank" |
| 17111573, 17111574 | insulinoma patient (case study 3), extracted in duplicate |
| 17111575, 17111576 | glucagonoma case study 2, extracted in duplicate |
| 17111577 | glucagonoma case study 1, day 0 |
| 17111578 | glucagonoma case study 1, day 4 (after 4 days of octreotide) |

## What is missing

1. A PRIDE term under PRIDE:0000659 for MS1-only acquisition, or a reserved word allowed in that column.
2. For the controls: which files belong to the same volunteer (28 people, 62 samples, some from repeat visits) and which are fasting or 240 min after a 75 g oral glucose tolerance test. This gap alone would not block an annotation; the values would be `not available`.

## Sources checked

- PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD008465
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/06/PXD008465/Filelistforhighflowanalysis.txt
- Header and embedded method of all 72 raw files (first 1.5 MB of each)
- Paper, PMC6099210 (doi:10.1002/rcm.8183), main text. Its supporting information was not opened.
- Descendants of PRIDE:0000659 in OLS (SWATH MS, DIA, MSE, HDMSE, PAcIFIC, AIF, SONAR, PRM, DDA, SRM, diaPASEF)
