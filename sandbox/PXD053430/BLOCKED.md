# PXD053430: BLOCKED

Competitive activity-based protein profiling (LEI-945 probe, 673A competitor) in Homo sapiens NRAS-q61R + Dox cells,
7 days after senescence induction. 9 Thermo .raw files (label-free, DDA, Q Exactive HF).
Public record: https://www.ebi.ac.uk/pride/archive/projects/PXD053430

## Reason

No public source states whether the four files of each condition are independent biological replicates,
repeated preparations from one lysate or culture, or repeat measurements. Each SDRF `source name` asserts
a distinct biological sample, so neither nine sources nor three sources with four technical replicates
can be written without an assumption. No SDRF was produced.

## What the record does establish (Sample_Overview.xlsx, sheet "overview samples")

| data file | condition as written | 673A | LEI-945 |
|---|---|---|---|
| 210723_JR_01.raw | Neg. Ctrl. | - | - |
| 210723_JR_02.raw to 210723_JR_05.raw | Pos. Ctrl | - | 1 uM |
| 210723_JR_10.raw to 210723_JR_13.raw | 673A/LEI945 competition | 20 uM | 1 uM |

The sheet is headed "Sample list" and keys every row by raw file. It has no replicate, culture or preparation
column. The data processing protocol mentions "positive control replicates" without saying of what kind.
The protocol describes the negative control as vehicle treatment.

## What was checked

- PRIDE project record and file list: no linked publication, no DOI; the only non-raw file is Sample_Overview.xlsx
  (no search parameters or result tables deposited).
- Europe PMC searches (accession, LEI-945, 673A with senescence, submitter and lab head as authors) and web search:
  no publication or preprint for this study found.
- Sibling deposits from the same group, as context only: PXD053538 (14 days, timsTOF) and PXD082140
  (673A-derived probes). Their records and sample sheets likewise do not state the kind of replicate for this study.
- The first 256 kB of eight raw files (all but 210723_JR_11.raw, where the transfer was reset): autosampler
  positions differ between files (RB1-RB5, RC2, RC4, RC5) and the instrument is Q Exactive HF.
  Distinct vials do not show distinct biological samples.

## What would unblock it

A statement from the submitters, or a publication, saying how the samples of each condition were generated
(number of independent cultures or experiments per condition, and which raw file belongs to which).
The name of the parental cell line behind "NRAS-q61R + Dox cells" would also be needed for
characteristics[cell line] and a defensible organism part; the record gives only "cell culture".
Search tolerances and variable modifications would need the MaxQuant parameter file (mqpar.xml).
