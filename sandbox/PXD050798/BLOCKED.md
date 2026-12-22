# PXD050798 — stage and run design not independently mapped

The [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD050798/files?page=0&pageSize=100) contains 42 `.wiff` acquisitions and matching `.wiff.scan` sidecars. Filenames mix SWATH and IDA runs, animal-like identifiers `203049`, `203168`, and `802113`, and codes `3.8`, `9.11`, and `12.4`. The [publication](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2024.1405355/full) profiles skin in March (telogen), September (anagen), and December (catagen), with three goats sampled per period. It does not define the filename codes, identify the goats by the deposited numeric IDs, or state which IDA acquisitions are pooled libraries versus individual samples.

The codes may represent collection dates, but that is an inference. A reliable SDRF needs a deposited file-to-goat/stage key, including the relationship of repeated SWATH runs and IDA library files to the biological samples.
