# PXD056380: blocked

Reason: files-missing. The deposit holds 22 Bruker `.baf_idx` index files, `proteinGroups.txt` and `checksum.txt`; it holds no spectra (no `.d` folders, no `analysis.baf`, no mzML or peak lists), so no data file that can be analysed exists to name in `comment[data file]`.
Unblock: the submitter deposits the complete Bruker `.d` folders (or mzML) for every searched run, and a table giving for each run the placenta (subject) it came from, including what the runs beyond the 19 placentas are.

## Further gap: no run-to-sample map

- `proteinGroups.txt` has 25 searched runs (347, 368, 371wh, 379, 400, 403, 408wh, 411, 455, 461, 462, 477, 479, 487, 488wh, 490wh, 505wh, 506wh, 642, 670, 675, 687, UK1, UK2, UK3). The deposit has index files for 22 of them (none for UK1, UK2, UK3).
- The publication (PMID 39268985, DOI 10.1042/bsr20240430) reports proteomics on 19 placentas. It does not say which runs they are or what the other runs are (repeats, controls, pools or excluded samples).
- Clinical traits are published only as group medians (Tables 1 and 2). Supplementary Figure 1 gives counts of samples, not identifiers. The high and low insulin sensitivity groups cannot be assigned to runs.
- Biological replicates and factor values therefore cannot be established. Run name suffixes were not interpreted.

## Sources checked

- PRIDE record, file list, directory listing and `checksum.txt`: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD056380/
- `proteinGroups.txt` column headers.
- Publication full text and supplementary PDF (PMC11461181).
