# PXD003003 — archive-level draft requires raw-run mapping

The nine-row SDRF in this directory is a **rejected sandbox draft**. Do not promote it to `annotations/`. An independent review found that each `*_RAW.zip` contains acquisitions from four gel fractions, with a second analysis of each fraction. The PRIDE file list exposes only one ZIP and one converted mzML per placenta/fraction class, so the draft collapses those underlying runs and misuses the mzML peak-list export as a scan companion.

To finish the SDRF, obtain the filenames inside all nine ZIP archives and a key connecting each file to gel fraction, first/second analysis, vesicle size and placenta donor. The project methods identify three placenta donors and macro/micro/nanovesicles, but do not supply that run-level key. Human age and sex are also unavailable in the deposit.

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD003003), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD003003/files?page=0&pageSize=1000), and `PXD003003.review.json` in this directory.
