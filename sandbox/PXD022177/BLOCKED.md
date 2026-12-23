# PXD022177 - BLOCKED: TMT channel-to-sample map missing

**Study:** Chronically elevated exogenous glucose, differentiating human pancreatic progenitors (Ghila et al., Int J Mol Sci 2021, PMID 33918250, PMC8038174).

## What the deposit contains
- 24 raw files (m23166.raw to m23190.raw, without m23178). The sample names in the raw headers are `tom_blue_01b` to `tom_blue_12b` and `tom_black_01b` to `tom_black_12b`. No source explains "blue" and "black".
- 24 mzIdentML files, one per raw file. No sample sheet, no quantification table.

## What is documented
- TMT 11-plex, 24 basic pH reversed-phase fractions.
- Fig. 1c: human islets (n = 2) and stage 7 cells at 20 mM (n = 3), 25 mM (n = 3) and 30 mM glucose (n = 3), 11 samples in total. No source gives their channels.
- The paper also compares H2O2- and DMSO-treated cells. It does not say in which plex these were measured or whether they are in this deposit.

## What was checked
| Source | Result |
|---|---|
| Paper full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC8038174/ | conditions and group sizes; no channels |
| Supplement, https://pmc-oa-opendata.s3.amazonaws.com/PMC8038174.1/ijms-22-03698-s001.zip | supplementary figures, and a workbook whose Sheet1 lists differentially expressed genes per comparison; no channels |
| PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD022177 | no design or quantification file |
| mzIdentML, https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/09/PXD022177/414292_m23179_TomHum.mzIdentML (one of 24 read in full) | peptide identifications and search settings; no samples, no channels |
| Raw file headers (first 1.5 MB of all 24) | sample name gives colour and number only |

Zenodo and figshare were not ruled out: Zenodo did not respond, and the figshare search returned only unrelated hits.

## What would unblock it
A table of the eleven channels (126 to 131C) with sample, glucose concentration or treatment and replicate, plus the meaning of the "blue" and "black" series, from the authors.
