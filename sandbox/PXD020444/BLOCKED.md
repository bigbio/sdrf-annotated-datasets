# PXD020444 - BLOCKED (no file-to-sample map)

PXD020444, "Urinary peptides enable assessment of disease severity in COVID-19": human urine, CE-MS of endogenous peptides on a Bruker micrOTOF, 59 .baf files (Wendt et al., Proteomics 2020, doi:10.1002/pmic.202000202).

Reason: nothing read assigns a file to a participant, COVID-19 status or severity group. The file names are serial numbers. BAF header acquisition paths give years 2005: 1, 2009: 1, 2010: 1, 2011: 1, 2012: 1, 2013: 7, 2014: 6, 2015: 19, 2016: 7, 2020: 15. 44 files predate the pandemic (2005-2016), so COVID-19 cannot be applied to all runs, and what those runs are (controls, reference or training samples, standards) is not stated. The 15 files from May 2020 (analysis_47.baf to analysis_60a.baf) cannot be assigned to individuals or outcomes either. No SDRF was built.

Unblock: a per-file table from the submitter (sample or participant, group, severity and outcome, repeat runs), or a curator with access to the article and its supporting information finding such a table there.

Checked: PRIDE record and file list; deposited .method and submethods XML (acquisition settings, no sample list); Europe PMC record (abstract only) and supplementaryFiles (none); NCBI ID converter (not in PMC); Unpaywall (publisher copy only); publisher PDF (403 bot check, not retried); BAF header of each file. The abstract names the test COVID20 (20 peptides), the PRIDE record COVID31 (31 peptides).

Public record: https://www.ebi.ac.uk/pride/archive/projects/PXD020444
