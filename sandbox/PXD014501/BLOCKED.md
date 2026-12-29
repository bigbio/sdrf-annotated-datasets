# PXD014501 annotation report
Status: BLOCKED (one loaded TMT channel has no identified sample). No SDRF built.

- 24 high-pH fractions of one TMT set: whole proteome of non-transgenic mouse ventricular cardiomyocytes, vehicle versus isoproterenol, biological quadruplicate (Liu et al. 2020, Nature; PMID 31969708). Search: 20 ppm / 0.9 Da, TMT 229.163 on K and N-term fixed, carbamidomethyl C fixed, oxidation M variable.
- Reporter signal is present in nine channels, TMT126 to TMT130C (TMT131 is empty apart from leakage). The publication reports eight samples.
- No source states which reporter is which sample (PRIDE, article, supplementary tables 1-6 and guide).
- Data-derived reconstruction (not stated by any source): protein-level reporter values from fractions 1 and 12 compared with Supplementary Table 6 (8 columns "no iso, iso" x4) give best fit for 127N, 127C, 128N, 128C, 129N, 129C, 130N, 130C in table-column order, i.e. pairs (vehicle, iso) = (127N,127C), (128N,128C), (129N,129C), (130N,130C). Column correlations 0.68-0.80; swapping any pair lowers the fit; the Sorbs2 ESFDSQSLINNQSK scans (31497, 31611 of 336197.mzXML, fraction 12) reproduce the table row with r=0.997.
- TMT126 carries signal comparable to the other channels and appears in no table column. Its sample is unknown.
- Unblock: the submitter states the TMT126 sample (and confirms the order above).
