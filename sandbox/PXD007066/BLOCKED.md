# PXD007066: blocked

Reason: metadata-missing. No accessible source says which of Sample 1-10 is breast cancer and which is control, or which samples come from the same woman.

Unblock: Table 1 (or the equivalent sample list) of Aslebagh et al., Electrophoresis 2018, doi:10.1002/elps.201700123, or a statement from the submitters giving, for each of Sample1-Sample10 (or each laboratory milk code): cancer or control, breast (left, right, mixed) and donor.

## Established
- All 253 deposited runs (.raw.rar) are assigned to exactly one of Sample1-Sample10 by the Inputs section of the SampleN.mzid files (25-27 runs per sample).
- Raw headers (subset of runs) carry laboratory milk codes only, for example "Milk 9-11" (Sample5) and "Milk 15-17 B" (Sample6); no diagnosis.
- PRIDE: samples 1-4 are single breasts (two within-woman comparisons), samples 5-10 are left and right mixtures (three across-woman comparisons). It does not say which sample is which.

## Checked
- PRIDE record, complete file list, README.
- Publication: not open access (Europe PMC, Unpaywall, Semantic Scholar); the publisher page refused the request (HTTP 403); no supplementary files in Europe PMC.
- Later open-access paper from the same group (PMC9680319): a different 12-sample set with its own codes; not used.
- PMC10522790 and PXD040188 (2D-PAGE, 6 samples) and PXD009860 (2D-PAGE, one within-woman pair): project records and text do not give the Sample1-10 assignment. PXD009860 run files were not opened.
- Web search for the sample table.

## Files
- PXD007066.sdrf.tsv: partial draft (253 rows); disease and its factor value are "not available".
- PXD007066.evidence.json, PXD007066.provenance.json, evidence/.
