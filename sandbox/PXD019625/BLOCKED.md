# PXD019625: blocked (no SDRF built)


## Findings
12 Q Exactive Plus runs of IEC-6 (rat) surfaceome: two capture methods x KRAS G12V / empty vector x 3 biological replicates (PMID:32709883). Scaffold export folders name them 5,5a,5b ... 8,8b,8c (four triplets) without saying which is which.

## Tried
PMC7381612 full text, supplementary PDF and Supplementary Data 1-5 and source data (fold changes only, no run names); params.xml; an mzTab; raw headers of two runs (same method, no sample name). Order of conditions and group assignment would be a guess; identification content (KRAS G12V peptide, deglycosylation) was not used to assign groups.

## Note for a later build
Raw method is HCD NCE 25 (TOP20), paper text says CID 27.

## To unblock
The submitters table mapping file numbers 13-24 to capture method, KRAS/control and replicate.
