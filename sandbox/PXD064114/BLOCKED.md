# PXD064114 - BLOCKED

## Reason
TMTpro-labelled experiment with no public channel-to-sample map. No SDRF can be written without it.

## What is known
- Human n-TERT keratinocytes, high and low doses of HSV-1 strains dl38 and 8dGFP plus uninfected controls, harvested at 24 hpi (paper; SI Appendix; Dataset S4). Four raw files, `bt04581.raw` to `bt04584.raw`; Orbitrap Eclipse, `Reagant Tag Type = TMTpro` in the raw headers.
- Dataset S4 has eight sample columns: `8gfp_i1_b`, `mock_i1_b`, `dl38_i1_a`, `dl38_i2_a`, `mock_i2_b`, `mock_i2_a`, `mock_i1_a`, `8gfp_i2_b`. These name the samples but give no TMTpro reagent for any of them. Reading the column order as channel order would be a guess.
- The sources do not say what `i1`/`i2` stand for (dose is the likely reading, not stated) or why 8dGFP appears only as `b` and dl38 only as `a`.
- The paper describes 24 fractions; four raw files are deposited.

## What was checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD064114
- Deposited `search.txt` (Comet parameters): no channel or sample information.
- Full text: https://doi.org/10.1073/pnas.2600336123
- SI Appendix and Dataset S4, from the PMC open-access dataset (https://pmc-oa-opendata.s3.amazonaws.com/PMC13715744.1/). Datasets S1-S3 concern the mouse experiments and were not read.
- The first 2 MB of each raw file: method name and fraction-style sample name, no channel assignment.
- `sdrf-tools channel-evidence` collected the paper, record and Dataset S4; none of them states a channel.
- Unavailable: Europe PMC supplementaryFiles (HTTP 500), the PNAS supplement link (HTTP 403, not retried), the GitHub repository listing for the authors' organisation (HTTP 403). The two repositories named in the paper are for image analysis and modelling and were not opened.

## What would unblock it
The submitters' TMTpro channel table for this set (channel to each of the eight Dataset S4 sample names, plus any empty or unused channels), the meaning of `i1`/`i2` and `a`/`b`, and confirmation of which fractions the four raw files are.
