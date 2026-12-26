# PXD006896: BLOCKED

## Reason
The deposit holds the single proximal tubule (S1) PRM assay of Hoehne et al. 2018 (PMID 29530281,
doi:10.1016/j.kint.2017.12.012), but no source that was read maps the run numbers (Sample_1 to
Sample_55) to genotype (Wt1 heterozygous or control) or to mouse.

- Supplemental Table 3 reports n = 20 tubules from 3 WT1het mice and n = 20 tubules from 3 control
  mice (40 tubules), with only group-level statistics and no per-tubule columns.
- The deposit has 55 numbered PRM runs, 7 DDA runs (samples 1, 9, 17, 25, 33, 41, 49) and 1 PRM test
  run (sample 1). Which 40 numbers entered the comparison, and what the other 15 are, is not stated.
- It is therefore also not established that each of the 55 numbers is a distinct tubule.

The study variable cannot be assigned to any run, so no SDRF, evidence manifest or provenance record
was written.

## Checked
- PRIDE record and file list (63 raw files, proximaltubulePRMmouse_submitted.sky and .skyd, txt.zip).
- Skyline document: 56 replicates named 1, 1_PRMtest, 2 to 55; no replicate annotations.
- MaxQuant output: parameters.txt and summary.txt cover the 7 DDA runs; Experiment is the sample number.
- Supplements mmc1 to mmc15 from the publisher's content server. Table 3 matches the Skyline document
  (140 of its 141 peptides).
- Europe PMC: abstract only, no full text and no supplementaryFiles.
- Main article PDF: the publisher refused the download (HTTP 403). Not pursued further.
- bioRxiv preprint (doi:10.1101/194795): HTTP 429 (rate limited) on all attempts. Its methods were
  not read.

## What would unblock it
A table from the authors (or in the article or preprint methods) giving, for each Sample_N, the
genotype, the mouse identifier and whether it is a single tubule, plus the status of the 15 numbers
beyond the 40 analysed tubules.
