# PXD017500 - blocked

Reason: files-missing - the deposit holds no mass spectrometry run files (no raw, mgf, mzML or other spectra), so comment[data file] cannot be filled.
Reason: contradicting-evidence - the deposited search output is a MaxQuant label-free analysis, while the PRIDE record and the paper (PMID 32632500) describe iTRAQ 114/115/116 searched with Mascot.
Unblock: the submitter deposits the raw files behind the published results, states whether they are label-free or iTRAQ, and gives the file (and, for iTRAQ, channel) to sample mapping with the pigs that make up each sample.

## What was inspected

The PRIDE project (https://www.ebi.ac.uk/pride/archive/projects/PXD017500) lists two files.

- pig-serum.rar (66681840 bytes, sha256 1d3a6c5472717b4ef11c3d974fdfa9ba0e008468d1a61f3798fa3b9d16a9274a). It was unpacked, including its two nested archives. It holds MaxQuant proteinGroups.txt and a peptides table, a downstream analysis report (tables, figures, a Word report) and a short note. It holds no spectrum files.
- proteinGroups.txt.normalize.rm0.xlsx (40437 bytes): a normalised protein table with columns Intensity S0, Intensity S120 and Intensity S24.

## Contradictions

- The note in pig-serum.rar (file name in Chinese, "explanation") says, translated: serum label-free; three serum groups S0, S24 and S120, each in three fractions; no replicates.
- The deposited MaxQuant tables have experiments S0, S24 and S120 with fractions 1 to 3, with LFQ intensities and no reporter-ion columns. The report title names the project "labelfree" and the report uses MaxQuant Significance A.
- The paper and PRIDE record describe iTRAQ labelling with tags 114, 115 and 116, three independent iTRAQ experiments, three technical replicates, ten SCX fractions and a Mascot 2.3.02 search against IPI. They do not say which tag carries which time point.

## Sample information that is public

Organism Sus scrofa domesticus; Landrace piglets, 5 weeks old; serum; infection with Actinobacillus pleuropneumoniae serovar 5b strain L20; time points 0 h (PBS control), 24 h and 120 h; three pigs per time point. It is not stated whether each analysed sample is a pool of those pigs.
The PRIDE disease term (severe acute respiratory syndrome) does not match the study, which is porcine pleuropneumonia.
