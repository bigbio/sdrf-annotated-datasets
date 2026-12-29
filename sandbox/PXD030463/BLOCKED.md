# PXD030463 - BLOCKED

Reason: files-missing. The PRIDE deposit holds no mass spectrometry acquisition data (no Thermo .raw, mzML or peak lists), only two MaxQuant protein-group spreadsheets, a deposited SDRF text file (not opened) and a README listing. No comment[data file] can be filled.

Unblock: the submitters deposit the raw files of all runs (the protocol describes 12 high-pH fractions per sample) together with a list that assigns each file to sample and fraction.

## Detail
- The only file PRIDE categorises as RAW is Schuringa_AML_global_proteomics-proteinGroups_log10_normalized_LFQ_intensities.xlsx, which is a result table, not spectra. The submission type is PARTIAL.
- The LFQ table has 60 intensity columns (patient codes, PBSC1-6, six cell lines, MSCs under normoxia and hypoxia). These name samples but not acquisition files or fractions.
- The linked paper (PMID 30245083) was available as abstract only from Europe PMC; its full text cannot supply missing raw files.
- Possible metadata issue for a later annotation: the record lists the experiment type as top-down proteomics and the instrument as LTQ Orbitrap, while the protocols describe Lys-C and trypsin digestion on an LTQ Orbitrap Velos.

## Public sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD030463
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/03/PXD030463/
- https://doi.org/10.1016/j.ccell.2018.08.014
