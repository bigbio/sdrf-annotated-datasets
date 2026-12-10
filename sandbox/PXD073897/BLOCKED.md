# PXD073897 — treatment code key needed

The accession-bound [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD073897) describes two triple-negative breast cancer cell lines (MDA-MB-468 and BT-549) exposed to two inhibitors alone and together. It contains 62 RAW files with 16 letter-coded filename groups, generally four runs per code. The PRIDE protocol states DDA acquisition.

Two small accession-bound processing result archives, `MDA-468_1_combined.zip` and `MDA-468_2_combined.zip`, identify 32 exact RAW filenames as belonging to MDA-MB-468 processing batches 1 and 2. Their `Testing_raw_files` logs support the rows in `annotations/evidence/PXD073897/verified_cell_line_map.tsv`. The archives do not define treatment codes `G`, `GK`, `H`, `K`, `N`, `O`, `OP`, and `P`. The other 30 RAW files are not individually cell-line-mapped by these two archives.

Needed to annotate safely: the letter-code-to-inhibitor/control key, cell-line and source mapping for the other 30 runs, and evidence whether the four numeric suffixes are independent biological replicates or repeat acquisitions. No SDRF is approved for this accession.
