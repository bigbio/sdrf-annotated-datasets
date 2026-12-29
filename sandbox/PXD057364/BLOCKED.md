# PXD057364 - BLOCKED (no run-to-sample map)

PXD057364 ("Identification of RING E3 pseudoligases in the TRIM protein family", Nature Communications, doi:10.1038/s41467-025-58807-1) is a Homo sapiens HEK293T diaPASEF study on a timsTOF Pro 2. It covers FLAG empty vector, FLAG-TRIM6 and FLAG-TRIM22 transfectants, untreated or IFN-beta treated, in biological triplicate, analysed as global proteome and anti-FLAG interactome.

Reason: the runs cannot be assigned to samples. The single deposited run archive (JF.7z, 37 GB) holds 45 .d folders named only by a JD number and Evotip position (35 named S1-..., JD_1 to JD_35; 10 named S6-..., JD_1 to JD_10). The one acquisition sample sheet read from inside the archive (JD_3, S1-C3) gives only "JD_3", with an empty description. The deposited result tables name comparisons by condition numbers or +/- without run names, and the paper's Source Data workbook holds comparison tables and DIA windows but no run identifiers. The described design gives 18 global and 18 interactome samples (36), not 45, so neither order nor run counts can supply condition, fraction type or replicate.

Unblock: a table from the submitter giving, for each of the 45 .d folders, the vector, IFN-beta treatment, biological replicate and whether it is global proteome or FLAG immunoprecipitate (or what else it is, for the runs outside the described design).

Checked: PRIDE record and file list; full text (Europe PMC XML); Source Data workbook (from a partial download of the Europe PMC supplementary archive); trims6.tsv, trim22.tsv, plus_intf_vs_nointf_candidates.xlsx; the JF.7z file listing and one SampleInfo.xml. Not read: the Supplementary Information and peer review PDFs (Europe PMC downloads were truncated or returned HTTP 500, the PMC file links returned a reCAPTCHA page, and the publisher returned HTTP 503), and the metadata inside the other 44 run folders. A linked code or data repository was not searched for separately.

https://www.ebi.ac.uk/pride/archive/projects/PXD057364
