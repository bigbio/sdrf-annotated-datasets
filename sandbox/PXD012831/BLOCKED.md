# PXD012831

Reason: no-channel-map. 36 of 184 raw files (PO1075 K48 TUBE +, PAN TUBE -, WCP +) are SILAC mixtures whose light and heavy samples are not described in any public source.
Unblock: the submitter states the sample (stimulation, inhibitor, enrichment) in each channel of those three PO1075 sets.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD012831
- Paper full text (author manuscript): https://pmc.ncbi.nlm.nih.gov/articles/PMC7007700/
- Supplementary files: not readable (Europe PMC not open access, publisher HTTP 503)
- Authors' code: https://github.com/JosephDybas/TcellReceptorProteomics
- Search output (parameters, summary, sites, MS1 features) and raw-file headers: https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/05/PXD012831/

## Partial files (not reviewed)

- PXD012831-diGly.sdrf.tsv: 40 runs, 80 rows (PO972 super-SILAC, PO1063 SILAC without and with MLN4924)
- PXD012831-proteome.sdrf.tsv: 108 runs, 144 rows (PO972 label-free, PO1063 without and with MLN4924, PO1075 WCP -)

## Findings to keep

- PO1063 and PO1075 runs without GlyGly were searched unlabelled, but their MS1 features show Arg10/Lys8 pairs.
- "H/L +" in PO1063 is the MLN4924 arm (paper, code, cullin/NEDD8 site ratios). The paper says 13C labels, the search and data show Arg10/Lys8.
- Three first-injection headers of the 4 h super-SILAC sample read "1hr".
