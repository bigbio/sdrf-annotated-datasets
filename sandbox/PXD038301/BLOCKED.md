# BLOCKED: PXD038301 - file names and published results disagree on which compound is in which runs

No SDRF is provided. The deposit holds two compound groups, but the sources contradict each other on which group is ibrutinib.

## What is known

- Eight raw files, Orbitrap Exploris 240, data-dependent acquisition: `Ram_Mino_Ibrutinib_1.raw` to `_4.raw` and `Ram_Mino_1267_1.raw` to `_4.raw`.
- Paper, Fig. 4G: isoDTB-ABPP in Mino cells treated with 1 uM ibrutinib or sulfamate 3c for 2 h, n = 4. The two groups are therefore ibrutinib and 3c.
- Each run mixes two samples: the light tag is the compound-treated sample, the heavy tag is the DMSO sample (PRIDE protocol and Supporting Information). The channel map is not the problem.

## The conflict

"1267" is not explained in any source. By elimination from the file names it would be 3c. The published result table says the opposite.
Dataset S1 (Supporting Information, `ja2c08853_si_002.xlsx`) lists H/L ratios per cysteine under the headers "Ibrutinib" and "3c". They were compared with ratios recalculated from the deposited `peptides.txt` (sum of heavy / sum of light intensities per cysteine site; a match is within 0.01 %):

| Dataset S1 column | best matching runs | exact matches |
|---|---|---|
| Ibrutinib (3133 values) | 1267_2 + 1267_3 + 1267_4 | 2916 |
| 3c (3137 values) | Ib_2 + Ib_3 + Ib_4 | 201 |

- The column "Ibrutinib" was calculated from the runs named 1267, not from those named Ibrutinib. The four Ibrutinib runs together give 1 exact match with it.
- The column "3c" fits the Ibrutinib runs better than the 1267 runs (correlation of log ratios over all four runs 0.74 against 0.35), but most of its values are not reproduced exactly.
- Either the two headers of Dataset S1 or the names of the raw files are exchanged. Nothing in the deposit or the paper decides which. The compound is the only variable of the study, so any choice would be a guess.

## What was checked

| source | result |
|---|---|
| Paper (PMC9936582, doi:10.1021/jacs.2c08853), full text | design as above; "1267" does not occur as a compound name |
| Supporting Information PDF, https://ndownloader.figshare.com/files/39068081 | isoDTB protocol for PATU cells with 5 uM compound; no "1267" as a compound name |
| Datasets S1-S3, https://ndownloader.figshare.com/files/39068084 | see the table above; no "1267" |
| PRIDE record, https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD038301 | describes PATU cells and 5 uM for 2 h, which does not fit the file names or Fig. 4G; no compound is named for a file |
| https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/03/PXD038301/mqpar.xml and `summary.txt` | experiments 1267_1 to 1267_4 and Ib_1 to Ib_4, no compound names |
| Raw file headers (first 1.5 MB of each of the 8 files) | the same file names, no sample text |

`SEARCH.zip` (203 MB) was not opened.

## Unblock

From the submitters: which compound "1267" is, and whether the headers of Dataset S1 or the raw file names are correct.
Also useful: confirmation that all eight runs are Mino cells at 1 uM for 2 h.
