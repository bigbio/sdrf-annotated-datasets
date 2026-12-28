# PXD012571

Reason: no-sample-map. The deposit has 28 raw files: 10 'Gut' runs, 12 'test_nicolai' runs (Gli/Oxi, 15 min or overnight digestion) and 6 'HPLC' runs (Glic/Oxi). The publication (PMC4909640) reports mass spectrometry of pooled gut biopsies, pooled plasma and synthetic/recombinant peptides, but no file name, MaxQuant experimental design, summary table or supplement says which of the 18 non-Gut runs are plasma and which are peptide standards.

Unblock: the submitter or corresponding author provides the source material of each 'test_nicolai' and 'HPLC' raw file (plasma, spiked plasma or peptide standard) and the meaning of the _1/_2 gut runs.

## Checked

- PRIDE record and file list (no publication linked): https://www.ebi.ac.uk/pride/archive/projects/PXD012571
- Paper (found by title): https://europepmc.org/article/PMC/PMC4909640 , DOI 10.1016/j.ebiom.2016.03.034
- Supplement text and figures: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4909640/supplementaryFiles . Its figures compare "synthetic peptides" with "patient plasma" but name no files.
- MaxQuant_Output.zip (experimentalDesignTemplate, parameters, summary, peptides, proteinGroups): experiment names repeat the file name tokens.
- Three raw-file headers: no sample description.
- Protein composition of the search results: human plasma proteins and, in some runs, bovine albumin occur in both the 'test_nicolai' and 'HPLC' groups, so it does not separate plasma from standards.

The 10 'Gut' runs can be tied to the pooled small-intestine biopsies (n=4) by their names. No partial SDRF was written.
