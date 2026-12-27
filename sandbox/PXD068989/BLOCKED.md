# PXD068989: BLOCKED (duplicate study: reanalysis of already-annotated public datasets)

## Reason
PXD068989 ("Ubiquitination in the human proteome: A meta-analysis of publicly available data sets", submitted by EMBL-EBI) is a reanalysis. It generated no new samples or spectra. Its 15 files in the RAW category are zip archives of mzML files converted (ThermoRawFileParser) from the raw files of 11 earlier ProteomeXchange datasets. All 11 source datasets are already in datasets/. No SDRF was written.

A second obstacle: the deposit's data files are 15 zip archives, each holding many runs from many samples and, for some sources, multiplexed or SILAC designs. An SDRF on those 15 files cannot state a sample-to-file mapping, and a per-run SDRF would name files that are not in the PXD068989 file list and would repeat the source annotations.

Repository precedent: sandbox/PXD009671/BLOCKED.md (redeposit for a reanalysis, not an independent study).

## Source datasets
Zip counts are the file entries read from each zip listing by HTTP range request. "Matched" means the run name, without extension, is in comment[data file] of an SDRF of that accession in this repository.

| source | zip(s) in PXD068989 | runs in zip | matched | datasets/ | sandbox/ |
|---|---|---|---|---|---|
| PXD003936 | PXD003936.mzML.zip | 24 | 24 | yes | no |
| PXD006201 | PXD006201.mzML.zip | 293 | 293 | yes | no |
| PXD019692 | PXD019692.mzML.zip | 15 | 15 | yes | no |
| PXD019854 | PXD019854.mzML.zip | 97 | 97 | yes | no |
| PXD020909 | PXD020909.mzML.zip | 24 | 24 | yes | no |
| PXD022367 | PXD022367.mzML.zip | 36 | 36 | yes | no |
| PXD023218 | PXD023218.mzML.zip | 31 | 30 | yes | yes (dSILAC files) |
| PXD023889 | PXD023889.mzML.zip | 79 | 79 | yes | no |
| PXD025890 | PXD025890.mzML.zip | 12 | 12 | yes | no |
| PXD027328 | PXD027328.mzML.zip | 192 | 192 | yes | no |
| PXD037009 | 5 zips (BTZ, halfLife, MG132.MLN7243.1H, MG132.2Hpre.MLN7243, pcGG) | 320 | 320 | yes | yes |

Total: 1123 runs, 1122 matched. The unmatched entry is 02810_BA8_P021554_S00_Q00_R1 (PXD023218). The repository SDRF and the PXD023218 PRIDE file list have 02810_BA8_P021554_S00_Q00_R2.raw for that position. Matching is by name only; file contents were not compared.

## Evidence checked
- PXD068989 record and full file list (76 files): https://www.ebi.ac.uk/pride/archive/projects/PXD068989 . The sample processing protocol lists the 11 source accessions. No publication is linked.
- The 15 per-source SDRF files deposited in PXD068989 (used only to compare run names, not as evidence for sample values).
- Zip central directories of all 15 mzML archives.
- datasets/ and sandbox/ of this repository; the PXD023218 PRIDE file list.
- Publication, supplement and code repositories were not searched: the verdict does not depend on them.

## What would unblock it
Only a maintainer decision that reanalysis submissions should get their own SDRF, with a convention for zipped, converted data files. The annotation should then be derived from the audited SDRFs of the source accessions.
