# PXD014733: blocked

Lysosomal proteomics by affinity purification-mass spectrometry (human HEK293T), PMID 31548609.

**Reason:** No source says which deposited runs are the lysosome pull-downs and which are the mitochondrial controls. The six runs are named 66roberto_A1-A3 and 66roberto_B1-B3; neither the PRIDE record, the mzid and mzTab files nor the paper explains A and B. Supplementary Table 1 labels its columns lyso_1-3 and mito_1-3 but gives no run or file names. The deposit also has no vendor raw files, only MGF peak lists and mzid/mzTab results.

**Unblock:** The submitters state which of A and B is Tmem192-mRFP-3xHA (lysosome) and which is 3xHA-GFP-OMP25 (mitochondria), and how 1-3 correspond to lyso_1-3 and mito_1-3. They should also deposit the vendor raw files and say whether the Orbitrap Elite or the Q Exactive acquired these runs. A maintainer could instead decide that matching the per-run results in the deposited mzid files to the spectral counts in Supplementary Table 1 is an acceptable run-to-sample link; this was not done, because it infers identity from abundance data.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD014733 (30 files: 6 mzid, 6 mzTab, MGF peak lists and their copies; 3 independent samples per group; instruments listed: LTQ Orbitrap Elite and Q Exactive).
- All six mzid files from https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/09/PXD014733/ : sample names are only the file stems under folders "66roberto A" and "66roberto B".
- mzTab files (same location, generated/): the headers read for A1 and B1 name no sample beyond species and cell type.
- Paper full text: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6936960/fullTextXML
- Supplement from the PMC open data bucket, https://pmc-oa-opendata.s3.amazonaws.com/PMC6936960.1/ : Supplementary Table 1 (sheet Lyso_Tmem192-mRFP-3xHA: lyso_1-3, mito_1-3; sheet Lyso_LAMP1-mRFP-2xFLAG: lyso_1-2, mito_1-2, a second experiment), Supplementary Table 3 (antibodies) and the supplementary figure document (keyword search).
- Not read: Supplementary Table 2 (described in the paper as figure source data).

## For a later annotation

The mzid search settings are: Sequest in Proteome Discoverer 1.4.1.14 with Scaffold 4.9.0; trypsin, 3 missed cleavages (the record says 2); 10 ppm precursor, 0.4 Da fragment; carbamidomethyl C fixed, oxidation M variable. The record also names N-acetylation as variable, which the A1 and B1 search parameters do not list.
