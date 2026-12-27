# PXD058259: not ready for datasets/

The text below is the annotating agent's report.

# PXD058259 - BLOCKED (no SDRF built)

Deposit: LIC1 (DYNC1LI1) immunoprecipitation versus IgG in NCI-H1975 and HCC827 cells, 8 Thermo raw files (antibody x cell line x two sets, suffix "_2").

Blocker: the replicate design has no source. The PRIDE record does not say whether the "_2" files are independent cultures/immunoprecipitations or re-analyses. Raw headers of four files show different original names and acquisition dates (2024-01-18 for the first set, 2024-03-29 for "_2"), which suggests separate experiments but does not state the design. Biological replicate ids, or a single source with technical replicates, would be a guess.

Sources tried:
- PRIDE record, file list, companion record PXD058272 (pulldown protocol, no design).
- Article (10.1038/s41589-025-02040-w): Europe PMC has the abstract only.
- Publisher supplementary file URLs (static-content.springer.com) answered 503; not worked around.
- The .msf files (530-660 MB each) were not opened.

Other findings for a later annotation: raw headers give Q Exactive Plus (PRIDE lists LCQ Classic); method "top10HCD_27%", 120 min.

Unblock: the article Methods/legends stating the number of independent immunoprecipitations, or confirmation from the submitters.
