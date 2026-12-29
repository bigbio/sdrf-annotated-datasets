# PXD049185 BLOCKED: 9 of 28 raw files have no sample-to-condition mapping

## Reason
The deposit holds two acquisitions (https://www.ebi.ac.uk/pride/archive/projects/PXD049185).

- 2021 (19 runs, ID61887-ID61902, FAIMS): fully mapped by the StudyInformation table of the deposited ID61887 pdResult.
- 2019 (9 runs, ID49272-ID49278, no FAIMS): the paper methods describe "6 samples (3 replicates each of two conditions)" plus 3 QC pool injections. It is evidently the astrocyte NL2-TurboID against TurboID comparison (the one absent from the 2021 sample groups), but nothing read says which of ID49272-ID49277 is which condition. That ID49278 (3 injections) is the QC pool is also an inference.

## Checked
- PRIDE record and file list; no deposited search result for the 2019 runs.
- ID61887 pdResult (https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/06/PXD049185/ID61887_01_FSN20560_5708_021721.pdResult): study and input-file tables list only the 2021 runs.
- Raw headers of ID49272 and ID49275: sample ID only.
- Paper (PMC13276441, https://doi.org/10.1083/jcb.202512111): no run or ID table.
- Supplemental Data Sets: Europe PMC supplementaryFiles says the article is not open access; the article bin link returned 403. The publisher landing page returned 403.
- Duke Research Data Repository (https://doi.org/10.7924/r4r500): its description lists proteomics datasets as Excel workbooks, but the record page answered with a bot challenge. Not worked around.
- bioRxiv preprint supplement (https://doi.org/10.64898/2025.12.15.694023): rate limited (429).

## What would unblock it
A person downloading the proteomics workbooks from https://doi.org/10.7924/r4r500 (or Supplemental Data Set 1), if they carry per-sample columns, or the authors' table mapping ID49272-ID49278 to conditions.

## Draft
PXD049185.sdrf.tsv (19 rows, 2021 runs only, no invented values) can be held in sandbox with its evidence and provenance files.
