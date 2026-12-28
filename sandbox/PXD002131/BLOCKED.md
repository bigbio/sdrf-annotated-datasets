# PXD002131 - BLOCKED

Franco-Swiss C-HPP compendium (chromosomes 2 and 14), Homo sapiens; 79 run files (Thermo .raw files and zipped vendor archives) and 81 Mascot .dat files.

Reason: the sample analysed in each run cannot be established. The deposit has no sample-to-file table. Supplementary Table 2 links a missing protein to the raw file of its best spectrum and Supplementary Table 3 links a protein (not a file) to one or more sample types. Joining them leaves 33 of the 67 non-reference runs with several candidate samples and 3 with sample lists that contradict each other (OEMMA121228_72, OVBFF110825_32, OVMAB130213_05). The remaining 31 have a single candidate, which is still an inference through the protein. Gel band or fraction numbers and replicate structure are not stated per run.

Unblock: a table from the submitter giving, for each of the 79 run files, the sample (cell line or tissue, treatment, enrichment/fraction, gel band), SILAC labelling and replicate; or the source study of each run.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD002131
- Abstract of PMID 26132440: https://europepmc.org/article/MED/26132440 (no open full text in Europe PMC)
- Publisher page https://doi.org/10.1021/pr5010345 returned HTTP 403
- University of Geneva repository copy https://archive-ouverte.unige.ch/unige:76154 returned HTTP 503 (temporary access restriction); HAL https://hal.science/hal-02191518 holds a notice only
- Supplementary files s001-s005: https://doi.org/10.1021/pr5010345.s001 to .s005 (main Table 1, the sample list, is in the article, which was not read)
- Headers (first 16 kB) of the deposited Mascot .dat files; some could not be retrieved. They give search titles and source paths such as "SILAC Triplex" or "SILAC U937 + spikes", not a per-run sample sheet

## Partial file

PXD002131.run-candidates.tsv lists every run with its class, the proteins, their candidate sample types and the deposited search titles. It is not a sample map and must not be turned into SDRF rows as it stands. Search settings differ between runs (instruments, tolerances, SILAC labels, phospho searches), so several analyses would be needed once samples are known. The 12 synthetic-peptide reference runs are those listed in section 2 of the supplementary materials (s004).
