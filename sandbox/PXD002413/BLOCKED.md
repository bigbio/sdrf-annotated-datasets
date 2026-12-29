# PXD002413: blocked (no channel to sample map)

**Project:** Mouse myoblast fusion (TMT10plex, C2 myoblasts).
**Publication:** Gardner et al. 2015, Am J Physiol Cell Physiol, PMID 26246429, doi 10.1152/ajpcell.00184.2015.
**Reason:** The single TMT10plex set (11 raw files) has no public statement of which reporter channel holds which sample. Eight conditions are described, but no source read links any of them to a channel.

**Unblock:** The authors (or the proteomics core) provide the channel to sample table for run set ROT1582, or a readable copy of the paper's Supplemental Table S1 whose column headers name the channel for each condition.

## Established

- Organism Mus musculus; C2 myoblasts; one pooled TMT10plex set separated into online high-pH fractions; Orbitrap Fusion, SPS-MS3 reporter quantification.
- Conditions in the paper: lysates after 48 h in differentiation medium with SB202190 and R3-IGF-I (time 0); 4, 12 and 24 h later with SB202190 kept or removed; and 48 h in differentiation medium with IGF-I.
- The search workflow description in the deposited .msf names eight channels "128N, 129, 128C, 131, 126, 130C, 127N, 129C", with no sample names. The order is not explained and was not used to assign samples.
- Search settings in the .msf: trypsin, 2 missed cleavages, TMT +229.163 (K, peptide N-term) and carbamidomethyl C fixed, oxidation M variable, 1.25 Da precursor, 1.0005 Da fragment tolerance.

## Checked

- PRIDE record, file list and README: https://www.ebi.ac.uk/pride/archive/projects/PXD002413 and https://ftp.pride.ebi.ac.uk/pride/data/archive/2018/10/PXD002413/ (no design or channel file).
- Paper, PMID 26246429, full text read at https://pmc.ncbi.nlm.nih.gov/articles/PMC4593770/ : methods and results give the conditions but no channel.
- Supplemental Table S1 (listed there as 3 MB xlsx), not obtained:
  - https://pmc.ncbi.nlm.nih.gov/articles/instance/4593770/bin/Table_S1.xlsx returned a reCAPTCHA challenge page. It was not bypassed.
  - https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4593770/supplementaryFiles answered that the article is not open access.
  - https://journals.physiology.org/doi/full/10.1152/ajpcell.00184.2015 returned HTTP 403.
  - https://www.ebi.ac.uk/biostudies/files/S-EPMC4593770/Table_S1.xlsx (67 KB) is a table from a different study (L-Fabp knockout mouse substrains).
  - A figshare search found nothing.
- Deposited ROT1582_second-mudpit_20140921.msf: the quantification method lists only the ten tag names; no sample names or study factors found.
- First 2.5 MB of two raw files (inject and 8% fraction): method and path strings only, no sample names seen.
