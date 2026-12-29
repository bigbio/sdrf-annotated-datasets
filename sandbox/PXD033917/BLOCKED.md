# PXD033917 blocked

Reason: no-sample-map. No public source links a raw file to a sample. The paper compares synaptic (tSV) and constitutive EVs from CD4+ and CD8+ T cells of n = 4 donors, but the run names carry only MSQ project codes and running numbers (FL1356 S1,2,7-12,17-20; QE1331 1-20; DA1-6, DB1-5; 1-6), the MaxQuant experiment names are numbers or DA/DB codes, raw headers give only autosampler positions, and the supplementary and source-data files do not name any run. Donor, cell type, vesicle type and fraction of each run cannot be established.

Reason: contradicting-evidence. The paper's Methods describe an Evosep One and Bruker timsTOF Pro (PASEF), eight high-pH fractions per sample and MaxQuant 1.6.10.43 with a 2018 human database. The deposit holds only Thermo raw files (Orbitrap Fusion Lumos and Q Exactive) and MaxQuant 1.6.2.3 and 1.6.17.0 outputs; the MSQ1316 and MSQ1411 searches (2018) include mouse and/or phospho/GlyGly settings and are not described in the paper. Which deposited runs underlie the published comparison is not established.

Reason: files-missing. No timsTOF data are deposited although the paper describes them. The QE1331 runs have no search output, QE1331_1.raw is only 7579 bytes, and the MSQ2048 and MSQ1411 searches list runs that are not deposited (an S12 inclusion-list test run; FL941 DA/DB injections).

Unblock: the submitter provides a per-raw-file table (donor, T-cell subset, vesicle type or control, fraction, replicate), states which runs and instrument underlie the published proteomics and what the MSQ1316, MSQ1411 and QE1331 runs are, and deposits any missing raw data.
