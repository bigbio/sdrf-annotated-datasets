# PXD045179 — blocked (NordicSDRF israel-smallest-20)

**Status:** blocked; no SDRF approved.

Tracker status: evidence review: condition key pending

## Evidence note

# PXD045179: crosslinking series needs condition key

The [PRIDE record](https://www.ebi.ac.uk/pride/archive/projects/PXD045179) deposits six RAW spectra: two acquisition dates for each filename token `10`, `50`, and `100`. The later set also contains `NCE_35`. Its small deposited `analysed_linkers_CRIMP2_search.xlsx` workbook identifies a searched run but has no sample-condition field in its first 34 search-result columns. The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11214410/) describes p97–Ufd1/Npl4 crosslinking but does not state what the `10`/`50`/`100` filename tokens represent or whether the date-paired spectra are technical replicates.

The numeric tokens must not be interpreted as concentration, mutation, or time without an explicit key. A crosslinking SDRF needs that key and a run-to-sample mapping; the date and NCE tokens alone are acquisition metadata.
