# PXD021913 - blocked

**Reason:** duplicate. PXD021913 is the "Scripts" companion deposit of an already annotated study. Its seven ZIP files hold R scripts, Byonic result workbooks and, in the whole-proteome archive, a MaxQuant proteinGroups table. It holds no mass spectrometry raw or peak files, so there is nothing for `comment[data file]` to name. The raw files are in PXD020442 (FAIMS and unenriched runs, annotated in datasets/PXD020442/) and PXD018587 (HILIC runs, annotated in datasets/PXD018587/).

**Unblock:** None needed: use the SDRFs of PXD020442 and PXD018587. An SDRF for PXD021913 would only be possible if raw files were added to this accession.

## What was checked (2026-12-29)

- PRIDE project record: title ends "- Scripts", submission type PARTIAL.
  https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD021913
- PRIDE file list: seven files, all `.zip` (PRIDE labels them RAW).
  https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD021913/files/all
  IBAQ_analysis_BC_j2315.zip, Static_FAIMS_CV_BC_J2315.zip, Static_FAIMS_CV_Cff.zip, Stepped_FAIMS_CV_BC_J2315.zip, Stepped_FAIMS_CV_BD.zip, Stepped_FAIMS_CV_BU.zip, Stepped_FAIMS_CV_Cff.zip.
- ZIP member names of all seven archives, read from their central directories over HTTPS range requests (the member contents were not read).
  https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/10/PXD021913/
- Run names taken from the Byonic workbook names (102 distinct) against the file lists of the two raw deposits:
  90 match the 90 `.raw` files of PXD020442, all of which are rows of its published SDRF; 6 match `.raw` files of PXD018587 (NS_403 HILIC); the other 6 are `..._HILIC<n>_targetted` searches of B. dolosa and B. ubonensis, whose names without `_targetted` are NS_434 HILIC raw files of PXD018587.
  https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD020442/files/all
  https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD018587/files/all
- Paper: Ahmad Izaham et al., J Proteome Res, PMID 33125241, https://doi.org/10.1021/acs.jproteome.0c00565. The full text was not read (publisher returned 403, bioRxiv was rate limited); the finding above does not depend on it.
