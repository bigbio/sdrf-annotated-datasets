# PXD049444 - BLOCKED (failed independent review; per-run acquisition settings)

QC4Life multi-year, multi-laboratory quality-control standard (K-562 extract with spiked isotopologue peptides), 9100 raw files. A 9070-row draft SDRF is kept here.

Reason: two independent reviews failed. The second found, from sampled instrument methods in the raw headers, that the collision energy written as 28 is wrong for many runs (one Lumos site changed to 34 in early 2021; another uses stepped 28/33/38 on about half of its runs; some Q Exactive runs use 23 or 27), and that one row lists dissociation methods its method does not contain. These settings change per run, so they have to be read from every run's header.

Unblock: a curator reads the instrument method of every run (within the first 1.3 MB of each raw file, UTF-16; HTTP range requests suffice), sets collision energy and dissociation per run, and has the file reviewed again.

Checked: PRIDE record and file list, article, the deposited ST2 results table, the QCloud2 pipeline repository, sampled raw headers.

https://www.ebi.ac.uk/pride/archive/projects/PXD049444
