# PXD034784: blocked

Reason: the PRIDE deposit holds no raw mass-spectrometry runs (only Peptide_groups.xlsx, Protein_quantitation.xlsx and uniprot-taxonomy_470.fasta), so no `comment[data file]` value can name a run. The source read also does not state which strain or replicate is in which iTRAQ 8-plex channel.

Unblock: the submitter deposits the raw files for every fraction and states the strain and replicate for each channel (113-119, 121) of each iTRAQ set.

## What was checked

- PRIDE project record and file list (API, 3 files). Peptide_groups.xlsx carries the category RAW in PRIDE but is a result table.
- Publication: Liu et al., Int J Mol Sci 2023, 24(10):8652, PMC10218405, doi:10.3390/ijms24108652 (open-access full text).
- Both deposited tables: they report one quantification set (F1) with channels 113-119 and 121; 113 is marked "Control" and the other seven "Sample". No raw file name was found in them.
- Supplement ijms-24-08652-s001.zip: not read. The Europe PMC download was incomplete and later attempts were refused (HTTP 429/500), and the publisher link returned HTTP 403. It could name the channels, but it cannot supply the missing raw files.

## Discrepancies for whoever resumes this

- Instrument: PRIDE says 6520A Q-TOF; the paper says Q Exactive HF with EASY-nLC 1200.
- Experiment type: PRIDE says top-down; the methods describe trypsin digestion, iTRAQ labelling and high-pH fractionation (bottom-up).
- PRIDE says no PTMs; the paper's search lists iTRAQ (N-term, K, Y) and carbamidomethyl (C) as fixed and oxidation (M) and N-terminal acetylation as variable.
- The paper names five strains (17978S, 17978R, A54R, A54S, 17978S hns deletion mutant) against eight channels.
