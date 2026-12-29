# PXD018731: blocked (no SDRF written)

Reason: iTRAQ 4-plex with all four channels searched and carrying reporter signal, but only channels 114 (ppsr1 mutant) and 115 (wild type) can be tied to samples from public evidence; no public source says what 116 and 117 are. Biological replicate numbering is also not establishable: the two run sets (*_rep1, *_rep2) show near-identical whole-mixture channel ratios, which speaks against the paper's statement that they are two independent biological replicates.

Unblock: The submitter provides the sample (genotype, line, biological replicate) on each of 114, 115, 116 and 117 for the rep1 and rep2 raw-file sets, and states whether rep1 and rep2 are separate labelled mixtures or repeat analyses of one mixture.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD018731 . 12 .wiff runs (6 fractions x rep1/rep2), their .wiff.scan files and two ProteinPilot .group files. No sample or design table.
- Paper: https://doi.org/10.1038/s42003-020-01474-3 (PMC7713427). Methods give iTRAQ 4-plex, two biological replicates, wild type (cv. Ailsa Craig) and ppsr1 pericarp at 38 days post-anthesis. No channel assignment.
- Supplementary files: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7713427/supplementaryFiles . Supplementary Data with 288 ppsr1:WT protein ratios for replicate 1 and 2; no channel names found in the sheets inspected or in the supplementary PDF text searched.
- ProteinPilot results: https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/11/PXD018731/rep1_combine.group and rep2_combine.group (byte-wise nibble-swapped XML; the final ~200 MB of each was read).
  - All 288 replicate 1 ratios equal the bias-corrected 114:115 ratio in the rep1 file, and all 288 replicate 2 ratios equal 114:115 in the rep2 file (median absolute log difference below 1e-6). So 114 is ppsr1 and 115 is wild type in both.
  - 116 and 117 are not reported by the paper. In the protein ratios 116 tracks 114 and 117 tracks 115 (116:117 correlates about 0.95 with the replicate 1 ppsr1:WT ratios of the 288 proteins). This is a data-derived pattern, not a statement of what the samples are: it does not tell a second biological sample, another mutant line or a second label of the same digest apart.
  - Median reporter area ratios over all four-channel spectra read, rep1 / rep2: 114:115 0.6605 / 0.6610; 116:115 0.7490 / 0.7521; 117:115 1.4543 / 1.4564. Two separately prepared and mixed sample sets would not be expected to agree this closely. This is an inference.
- Related deposit PXD018707 (ubiquitinated peptides, SWATH) is a different experiment according to the paper's Data Availability statement, not a duplicate.

## Notes for a later annotation

- Cysteine alkylation: both .group files record Iodoacetamide, agreeing with the paper and sample protocol; the PRIDE data processing text says MMTS.
- Instrument TripleTOF 5600 and digestion Trypsin are recorded in the .group files; the paper says TripleTOF 5600 Plus.
- Search: ProteinPilot 4.5, iTRAQ 4plex (Peptide Labeled), Thorough, ID focus on biological modifications.
