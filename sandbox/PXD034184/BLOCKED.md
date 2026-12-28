# PXD034184 - BLOCKED (sample groups not assignable)

PXD034184 is a human serum low-molecular-weight proteome study of gastric carcinoma (label-free; trypsin; Orbitrap Fusion), with DDA library runs from pooled sera and DIA runs on individual samples (87 raw files, including C01-C17, G01-G13, S01-S13).

Reason: the study compares controls, pre-operative and post-operative gastric carcinoma patients, but no readable source says which run prefix is which group. The PRIDE record and the abstract name the groups (Ctrl, GC-BS, GC-AS) without linking them to file names. Reading G as before surgery and S as after surgery would be a guess. No patient pairing is given either, and the header of G13.raw records the original name G14.raw.

Unblock: a run-to-group (and patient) table from the submitter, or the article's Methods and supplement (doi:10.1007/s00216-022-04196-z), if they define the prefixes.

Checked: PRIDE record and file list; PubMed/Europe PMC (abstract only, no PMC ID); Springer article, PDF and supplement URLs (HTTP 503); a Europe PMC preprint search and a figshare search (no match seen); OpenAlex locations (publisher and PubMed only); deposited DIA sample report (run names only) and MaxQuant parameters.txt; partial raw headers of G01, G13, S01, S13 and SP-1.

https://www.ebi.ac.uk/pride/archive/projects/PXD034184
