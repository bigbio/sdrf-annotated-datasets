# PXD010623: not ready for datasets/

The text below is the annotating agent's report.

# PXD010623: BLOCKED

M. smegmatis mc2155, iTRAQ 8-plex, TripleTOF 5600, 3 sets x 20 SCX fractions (1_1..3_20 .wiff) plus three Mascot .dat result files. No SDRF built.

Why: the iTRAQ channel-to-sample map (which of the 8 channels hold wild type, c-di-GMP and c-di-AMP over-expression strains, controls and replicates) is not in the PRIDE record (protocol says only that strains were compared and iTRAQ labelled), nor in the deposited Mascot headers (QUANTITATION=None, no sample names; read by byte range from rep1.dat). The paper (JBC 2019, doi 10.1074/jbc.RA119.008252, PMC6709620) is not open access: Europe PMC full text and supplementary endpoints refused, JBC page returned a bot block (403); only front matter was readable. The set-to-replicate mapping (1_/2_/3_ vs rep1-3) and the culture design are also unsourced.
Sources tried: PRIDE record and file list, Europe PMC (search, fullTextXML, supplementaryFiles), NCBI efetch (front matter only), publisher page, Mascot .dat headers.
Would unblock: the paper's methods/supplement with the channel table, or a design file from the submitter.
Not worked around: the refused downloads were not retried by other routes.
