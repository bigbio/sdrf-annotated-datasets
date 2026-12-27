# PXD020251: not ready for datasets/

The text below is the annotating agent's report.

# PXD020251 - BLOCKED (no SDRF built)

Study: HDL as a therapeutic target for age-related macular degeneration, J Biol Chem 2020, doi:10.1074/jbc.ra119.012305 (PMC7521644).

Reason: the number of biological samples per group cannot be established.
- 18 Waters raw archives: three dated human sets (2_2_18, 4_3_18, 7_13_18 "hum2"; eyecup HDL and plasma HDL, each in two runs) and three mouse samples (ND sample_1, HFC sample_3, HFC+5A sample_5, each HDMSE_1/_2).
- The PRIDE record says calculations used technical duplicates and that eye and plasma HDL come from the same donors. It does not say whether the three human sets are three donors, pools or repeat preparations, or whether each mouse sample is one animal or a pool.
- The deposited search results also name runs that are not deposited (e.g. 4wk_HFC_sample_2, 5A_peptide_sample_6, a 2_16_18 eyecup/plasma set), and set 3 is dated differently from the raw files.

Access attempts: NCBI efetch returns front matter only; Europe PMC fullTextXML gave HTTP 500, then supplementaryFiles answered "not open access"; the Europe PMC PDF link and the publisher page returned 403 bot checks, which were not worked around.

To unblock: the article's Methods and Supporting Tables (or a submitter statement) giving donor and mouse identity per file and pooling.
