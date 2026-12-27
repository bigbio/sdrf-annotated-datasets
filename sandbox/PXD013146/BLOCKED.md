# PXD013146: not ready for datasets/

The text below is the annotating agent's report.

# PXD013146 - BLOCKED (no SDRF built)

Mouse serum, chronic social defeat stress, TMT10 (Hamilton et al. 2020, PMID 33093530, PMC7582177). 84 raw files = 7 multiplexes (MP01-MP07) x 12 fractions.

## Why blocked
No channel-to-sample map was found. 70 reporter channels carry pooled serum samples (sera of two animals per pool, per the paper) from control, susceptible and resilient mice, and the study also has a saline/imipramine experiment. Neither the PRIDE record, the paper, nor the supplementary files (MOESM1-10, checked for TMT/multiplex content) states which pool is in which channel or multiplex, and no per-sample serum protein table is given.

## Sources read
PRIDE record and file list; paper full text; Europe PMC supplementaryFiles (10 supplements: sheet headers of the spreadsheets and the text of the docx were screened).
Not read: the seven deposited .msf files (about 2 GB each). Proteome Discoverer 1.4 result files name reporter channels; they are not expected to hold study sample names, but this was not verified.

## What would unblock
A table of multiplex x TMT channel -> serum pool (group and treatment), including any reference channel.
