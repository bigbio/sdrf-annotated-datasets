# PXD002692: not ready for datasets/

The text below is the annotating agent's report.

# PXD002692

Status: BLOCKED. No SDRF built.

Reason: 200 of the 230 raw files are the Atlas1-3 TMT 10-plex experiments (protein, phospho, acetyl fractions). The paper says only 8 of 10 channels were used per experiment, for eight organs, but its main text does not say which channel holds which organ, so the channel map cannot be established. The other 30+ files are label-free (organ and nodule fractions) and were not built as a partial annotation.

Sources tried: PRIDE record; NCBI full text of PMC8557956; Europe PMC supplementaryFiles (repeated HTTP 500 / connection refused); nature.com article page (HTTP 503); streaming of the deposited MQ_TMT.tar.gz for design files (connection reset by the PRIDE server, two attempts).

Unblocks: the paper's Supplementary Information (NIHMS1730987-supplement-Supplementary_Information.docx) or a channel table from the authors. This is a retry candidate, as the failures were server errors.
