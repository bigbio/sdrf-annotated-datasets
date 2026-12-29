# PXD011320: blocked

Reason: no-sample-map. No public source that could be read says which treatment gel (un-inseminated seminal fluid, 30 min, 12 h) or biological material each of the 53 deposited spot digests was picked from.
Unblock: the submitter provides a table linking every spot run (e.g. C87, L2031, long227_01) to the silver-stained gel it was picked from, and that gel's treatment and biological replicate or pool.

## What is established
- The project description gives 3 treatments x 4 biological replicates (12 samples) for the DIGE gels. The sample processing protocol says spots were then picked from one silver-stained gel per treatment group and digested for LC-MS/MS.
- The deposit holds 53 mzdata.xml files with matching mgf peak lists. Every mzdata header that was readable names only a spot-like identifier (e.g. sampleName L227, source file long227_01.d). A few range reads returned no header text.
- Neither the file list nor the headers give a treatment or gel. The meaning of the C, L and long prefixes is not documented and must not be read as a treatment.

## Not read
- The article (PMID 30598476, DOI 10.1074/mcp.ra118.000941, PMC6427229) and its supplementary tables. Europe PMC reports it is not open access, NCBI does not allow XML full-text download, and the publisher page returned HTTP 403. A supplementary spot table may contain the link; if so, supplying it would unblock the dataset.
- The mzid/mzTab files were only spot-checked.
