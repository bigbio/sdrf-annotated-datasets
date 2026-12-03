# PXD023081 — rat treatment to TMT channel map unavailable

The [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD023081/files?page=0&pageSize=100) contains fourteen `k9039TQ_1..14.raw` files, a `mqpar.xml` search configuration, and a result archive. The [publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC8076751/) describes five rat groups: normal diet, chronic renal failure with hyperphosphatemia, and that model treated with lanthanum hydroxide, lanthanum carbonate, or calcium carbonate. The deposited `mqpar.xml` registers the fourteen RAW files and TMT labels, but its experiment names are blank and it gives no treatment-to-reporter-channel assignment.

An SDRF cannot assign the five conditions or biological replicates to the reporter channels without a sample/channel key. The numbered RAW files may be fractions, but the available design metadata does not establish that relationship either.
