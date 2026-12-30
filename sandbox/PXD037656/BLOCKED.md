# PXD037656: blocked (metadata-missing)

HeLa AXL proteome and phosphoproteome with DDA, DIA, HRMS1-DIA and TMT10plex, 111 raw files. The linked article
(PMC9856946) is a review and does not describe the runs.

Known: cell line, acquisition methods, the sample names C20 to C24 and T20 to T24 of the label-free runs, and the sample of
each TMT channel (from the study definitions in the .msf files; listed in the evidence manifest).

Missing:

- what C, T and the numbers mean (treatment, dose, time, replicate); checked in the record, the article, the .msf files,
  the readable parts of the .sne files and all raw file headers
- 41 raw files are cut off at 138 to 146 MB, among them all label-free proteome runs (list in the evidence manifest)

**To unblock:** group definitions from the submitters and a new upload of the cut files.
